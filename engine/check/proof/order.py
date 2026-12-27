"""The crew's record: rows for kinds, steps for arrivals. This file reads it and counts; it looks at no solid."""
import collections
import dataclasses
import fnmatch
import re
import sys

import numpy as np

KINDS_AT_ONCE = 5                       # more kinds than this in one step need a named process
SMALLEST = dict(touch=.02, fit=.06, play=.3)
JOINTS = (('thread', 'into'), ('held', 'to'), ('snap', 'over'))

Joint = collections.namedtuple('Joint', 'kind piece into depth about')
Leg = collections.namedtuple('Leg', 'direction length offset')


def natural(name):
    return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', name)]


def settings(record):
    """touch, fit and play. A row that declares a clearance needs a run that can see it."""
    declared = [float(row['clearance']) for row in record.get('rows', []) if row.get('clearance')]
    least = min(declared, default=None)
    if least is not None and record.get('fit', 0) > least:
        sys.exit(f'"fit" is {record["fit"]}, and a row declares a clearance of {least}: this run could not see that '
                 f'piece in the wrong place. Set "fit" to {least} or less, or leave it out')
    fit = record.get('fit', min(SMALLEST['fit'], least or SMALLEST['fit']))
    return dict(touch=record.get('touch', min(SMALLEST['touch'], fit / 3)), fit=fit,
                play=record.get('play', SMALLEST['play']))


def legs(way):
    """The way in, turned round: legs from the seat outward. The outermost has no end, the others have a length."""
    way = [way] if np.ndim(way[0]) == 0 else way
    out, place = [], np.zeros(3)
    for k, leg in enumerate(reversed(way)):
        direction = -np.asarray(leg[:3], float)
        direction = direction / np.linalg.norm(direction)
        outermost = k == len(way) - 1
        if not outermost and len(leg) < 4:
            sys.exit(f'way {way}: every leg but the first needs its length')
        out.append(Leg(direction, None if outermost else float(leg[3]), place.copy()))
        if not outermost:
            place = place + direction * leg[3]
    return out


@dataclasses.dataclass
class Arrival:
    """One body coming to a bench."""
    step: dict
    bench: str
    body: str
    pieces: list
    there: list                         # pieces already on the bench
    down: tuple                         # where things fall there and then
    unit: bool = False                  # a finished unit from another bench
    last: bool = True                   # the last body of its step

    @property
    def id(self):
        return self.step['id']

    @property
    def grouped(self):
        return bool(self.step.get('together')) and not self.unit and len(self.pieces) > 1


class Order:
    def __init__(self, record, solids):
        self.record, self.solids = record, solids
        self.refused, self.row_of, self.rows = [], {}, record.get('rows', [])
        self._read_rows()
        self.joints = collections.defaultdict(dict)
        self.shares = {}                    # {piece: {other: how deep}}, drawn into each other in the seat (prove.py)
        for joint in self._read_joints():
            self.joints[joint.piece][joint.into] = self.joints[joint.into][joint.piece] = joint
        self.benches, self.brought = collections.OrderedDict(), collections.OrderedDict()
        self.arrivals = self._read_steps()

    # ------------------------------------------------------------ rows
    def match(self, patterns):
        """The pieces that names or globs stand for, in a natural order, each once."""
        index, found = self.solids.index, {}
        for pattern in patterns:
            names = [pattern] if pattern in index else sorted(fnmatch.filter(index, pattern), key=natural)
            found.update({index[name]: None for name in names})
        return list(found)

    def _read_rows(self):
        names = self.solids.names
        for k, row in enumerate(self.rows):
            pieces = self.match(row.get('pieces', []))
            if not pieces:
                self.refused.append(f'NO SOLID  row "{row.get("kind", k)}" names {row.get("pieces")}, '
                                    'and the model has none')
            for i in pieces:
                if i in self.row_of and self.row_of[i] is not row:
                    self.refused.append(f'TWO ROWS  {names[i]} is in "{self.row_of[i].get("kind")}" '
                                        f'and in "{row.get("kind")}"')
                self.row_of[i] = row
        if self.rows:
            self.refused += [f'NO ROW    {name} is a solid that no row describes'
                             for i, name in enumerate(names) if i not in self.row_of]

    def _read_joints(self):
        for i, row in self.row_of.items():
            for kind, where in JOINTS:
                about = row.get(kind)
                if about:
                    for j in self.match(about.get(where, [])):
                        if j != i:
                            yield Joint(kind, i, j, float(about.get('depth', about.get('press', 0))), about)

    def field(self, piece, name):
        return self.row_of.get(piece, {}).get(name)

    def name(self, piece):
        return self.solids.names[piece]

    def bites(self, pieces):
        """How wide a thread, a press or a snap may bite on its way, for each piece it bites into. Whether that is what
        the row says is measured by itself (joints.py)."""
        found = {}
        for i in pieces:
            for j, joint in self.joints.get(i, {}).items():
                found[j] = max(found.get(j, 0), joint.depth + self.solids.fit)
        return found

    def sunk(self, pieces, out):
        """The pieces these are drawn into sideways, seen along the way out: a wall drawn too thick, a hole not drawn.
        {piece: may the shared metal reach out past these}. That is a fault of the drawing, refused by name in
        joints.py, and none of the order. Deeper than the play, metal in front of the piece bars the way all the same.
        A piece drawn into what lies ahead of it is not sunk in sideways."""
        return {j: deep <= self.solids.play for i in pieces for j, deep in self.shares.get(i, {}).items()
                if self.solids.shared_width(i, j, out)[0] <= deep + self.solids.fit}

    def bought(self, piece):
        """Maker and number of a bought unit, or None."""
        about = self.field(piece, 'bought')
        return f'{about.get("maker")} {about.get("number")}' if isinstance(about, dict) else about

    # ------------------------------------------------------------ steps
    def way_of(self, arrival):
        for pattern, way in arrival.step.get('ways', {}).items():
            if fnmatch.fnmatch(arrival.body, pattern):
                return way
        return arrival.step.get('way')

    def _read_steps(self):
        arrivals, taken_away, down = [], {}, {}
        for k, step in enumerate(self.record['steps']):
            step = dict(step, id=str(step.get('id', k + 1)))
            bench = step.get('bench', 'machine')
            here = self.benches.setdefault(bench, [])
            if bench in taken_away:
                self.refused.append(f'TOO LATE  step {step["id"]} adds to "{bench}", which step {taken_away[bench]} '
                                    'already carried away')
            down[bench] = tuple(step.get('down', down.get(bench, (0, 0, -1))))
            bodies = self._bodies(step, taken_away)
            self._check_bundle(step, bodies)
            if step.get('together') and bodies:
                bodies = [self._as_one(bodies)]
            for body, pieces, unit in bodies:
                arrivals.append(Arrival(step, bench, body, pieces, list(here), down[bench],
                                        unit or step.get('unit', False), last=False))
                here += pieces
            if bodies:
                arrivals[-1].last = True
        self._count(taken_away)
        return arrivals

    def _bodies(self, step, taken_away):
        """What a step brings: (name, pieces, is it a finished unit)."""
        bodies = []
        for name in step.get('add', []):
            if name.startswith('@'):
                bodies += self._unit(step, name[1:], taken_away)
                continue
            pieces = self.match([name])
            if not pieces:
                self.refused.append(f'NO SOLID  step {step["id"]} brings "{name}", and the model has none')
            for i in pieces:
                if i not in self.brought:
                    self.brought[i] = step['id']
                    bodies.append((self.name(i), [i], False))
                elif not (self.brought[i] == step['id'] and any(c in name for c in '*?[')):
                    self.refused.append(f'TWICE     step {step["id"]} brings {self.name(i)}, '
                                        f'which step {self.brought[i]} already brought')
        return bodies

    def _unit(self, step, unit, taken_away):
        if unit in taken_away:
            self.refused.append(f'TWICE     step {step["id"]} brings the unit "{unit}", '
                                f'which step {taken_away[unit]} already brought')
            return []
        if not self.benches.get(unit):
            self.refused.append(f'NO UNIT   step {step["id"]} brings "{unit}", and no earlier step built it')
            return []
        taken_away[unit] = step['id']
        return [(unit, list(self.benches[unit]), True)]

    @staticmethod
    def _as_one(bodies):
        names = [name for name, _, _ in bodies]
        name = ' + '.join(names[:3]) + (f' and {len(names) - 3} more' if len(names) > 3 else '')
        return name, [i for _, pieces, _ in bodies for i in pieces], len(bodies) == 1 and bodies[0][2]

    def _check_bundle(self, step, bodies):
        kinds = {self.row_of[pieces[0]].get('kind') for _, pieces, _ in bodies if pieces[0] in self.row_of}
        if len(kinds) > KINDS_AT_ONCE and not (step.get('process') or step.get('together')):
            self.refused.append(f'BUNDLED   step {step["id"]} brings {len(kinds)} kinds at once '
                                'and names no process that does')

    def _count(self, taken_away):
        self.refused += [f'NEVER     {name} is a solid that no step brings'
                         for i, name in enumerate(self.solids.names) if i not in self.brought]
        for bench, pieces in self.benches.items():
            if bench != 'machine' and bench not in taken_away and pieces:
                self.refused.append(f'LEFT      the unit "{bench}" ({len(pieces)} pieces) is built '
                                    'and never brought to the machine')

    @property
    def finished(self):
        return self.benches.get('machine', [])


# ---------------------------------------------------------------- one bench of a large machine
def one_bench(meshes, record, bench, solids):
    """The pieces and steps of one bench. A unit it receives arrives as one body, taken as built."""
    order = Order(record, solids)
    if bench not in order.benches:
        sys.exit(f'no step has the bench "{bench}"; there are {", ".join(order.benches)}')
    keep = [order.name(i) for i in order.benches[bench]]
    steps = []
    for k, step in enumerate(record['steps']):
        if step.get('bench', 'machine') != bench:
            continue
        step = dict(step, bench='machine', id=str(step.get('id', k + 1)))
        units = [name[1:] for name in step.get('add', []) if name.startswith('@') and name[1:] in order.benches]
        loose = [name for name in step.get('add', []) if not name.startswith('@')]
        steps += [dict(step, id=f'{step["id"]} ({unit})', add=[order.name(i) for i in order.benches[unit]],
                       together=f'the finished unit "{unit}"', unit=True) for unit in units]
        if loose:
            steps.append(dict(step, add=loose))
    return ({name: meshes[name] for name in keep},
            dict(record, steps=steps, rows=_rows_for(order, keep), unfinished=bench != 'machine'))


def _rows_for(order, keep):
    """Rows cut down to these pieces. A joint with nothing on this bench is left out."""
    rows, kept = [], set(keep)
    for row in order.rows:
        pieces = [name for name in keep if order.row_of.get(order.solids.index[name]) is row]
        if not pieces:
            continue
        row = dict(row, pieces=pieces)
        for kind, where in JOINTS:
            if row.get(kind) and not kept & {order.name(i) for i in order.match(row[kind].get(where, []))}:
                del row[kind]
        rows.append(row)
    return rows
