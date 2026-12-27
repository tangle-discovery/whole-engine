"""Faults made on purpose. A proof that refuses nothing when the order is spoiled proves nothing."""
import fnmatch
import json

import numpy as np

from proof.files import join
from proof.order import natural
from proof.prove import Proof
from proof.rays import Solids, axes_across

BOX_FACES = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1],
                      [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]])


def block(low, high):
    corners = [[x, y, z] for x in (low[0], high[0]) for y in (low[1], high[1]) for z in (low[2], high[2])]
    return np.array(corners, float), BOX_FACES


class Spoiled:
    """A copy of the machine and its order, with edits made one after another:

    {"move": step, "before": step}  {"swap": [step, step]}  {"reverse": true}  {"drop": piece}  {"twice": piece}
    {"way": step, "is": [x, y, z]}: the only way it may come
    {"shift": piece, "by": [x, y, z]}  {"grow": piece, "by": factor}
    {"plug": [x, y, z], "size": s, "near": piece}: a block nobody drew, such as a hole never drilled
    {"row": kind, "set": {field: value}}: a row that says something else"""

    def __init__(self, meshes, record, edits):
        self.meshes, self.record, self.changed = dict(meshes), json.loads(json.dumps(record)), set()
        self.steps = self.record['steps']
        for k, step in enumerate(self.steps):
            step['id'] = str(step.get('id', k + 1))
        for edit in edits:
            word = next((word for word in ('move', 'swap', 'reverse', 'drop', 'twice', 'way', 'shift', 'grow', 'plug',
                                      'row') if word in edit), None)
            if word is None:
                raise SystemExit(f'an edit this tool does not know: {edit}')
            getattr(self, '_' + word)(edit)

    def _place(self, step):
        places = [k for k, one in enumerate(self.steps) if one['id'] == str(step)]
        if not places:
            raise SystemExit(f'a fault names step "{step}", and the order has none. Its steps: '
                             + ', '.join(one['id'] for one in self.steps))
        return places[0]

    def _mesh(self, name):
        if name not in self.meshes:
            raise SystemExit(f'a fault names the piece "{name}", and the model has none')
        return self.meshes[name]

    def _move(self, edit):
        step = self.steps.pop(self._place(edit['move']))
        self.steps.insert(self._place(edit['before']), step)

    def _swap(self, edit):
        a, b = map(self._place, edit['swap'])
        self.steps[a], self.steps[b] = self.steps[b], self.steps[a]

    def _reverse(self, edit):
        self.steps.reverse()

    def _drop(self, edit):
        self._mesh(edit['drop'])
        for step in self.steps:
            names = [name for pattern in step.get('add', []) for name in self._names(pattern)]
            step['add'] = [name for name in names if name != edit['drop']]

    def _names(self, pattern):
        return sorted(fnmatch.filter(self.meshes, pattern), key=natural) or [pattern]

    def _twice(self, edit):
        self.steps[-1].setdefault('add', []).append(edit['twice'])

    def _way(self, edit):
        self.steps[self._place(edit['way'])]['way'] = edit['is']

    def _set_mesh(self, name, corners, faces):
        self.meshes[name] = corners, faces
        self.changed.add(name)

    def _shift(self, edit):
        corners, faces = self._mesh(edit['shift'])
        self._set_mesh(edit['shift'], corners + np.asarray(edit['by'], float), faces)

    def _grow(self, edit):
        corners, faces = self._mesh(edit['grow'])
        middle = (corners.min(0) + corners.max(0)) / 2
        self._set_mesh(edit['grow'], middle + (corners - middle) * edit['by'], faces)

    def _plug(self, edit):
        middle, half = np.asarray(edit['plug'], float), edit['size'] / 2
        self._set_mesh(edit['near'], *join([self._mesh(edit['near']), block(middle - half, middle + half)]))

    def _row(self, edit):
        rows = [row for row in self.record.get('rows', []) if row.get('kind') == edit['row']]
        if not rows:
            raise SystemExit(f'a fault names the row "{edit["row"]}", and the order has none')
        for row in rows:
            row.update(edit['set'])


# ---------------------------------------------------------------- faults the tool thinks of itself
def own_faults(proof):
    """They prove the book-keeping, and that the tool looks at the solids. Judgement needs a list of faults written by
    somebody who did not write the order."""
    order, arrivals = proof.order, proof.order.arrivals
    single = [(a, m) for a, m in zip(arrivals, proof.moves)
              if len(a.pieces) == 1 and a.there and not order.field(a.pieces[0], 'soft')]
    faults = [('the whole order backwards', [dict(reverse=True)])]
    if not single:
        return faults
    first, last = single[0][0].body, single[-1][0].body
    faults += [(f'{last} forgotten', [dict(drop=last)]), (f'{first} brought twice', [dict(twice=first)])]
    alone = [a.id for a in arrivals]
    clear = [(a, m) for a, m in single if m['state'] == 'clear' and np.ndim(m['way'][0]) == 0 and 'turning' not in m
             and alone.count(a.id) == 1]
    for find in (_shut_out, _block_in_the_way, _drawn_to_one_side):
        fault = find(proof, clear)
        if fault:
            faults.append(fault)
    return faults


def _shut_out(proof, clear):
    """A later piece that would close the way of an earlier one, brought before it."""
    order, seen = proof.order, proof.order.arrivals
    for arrival, move in clear:
        out = tuple(-np.asarray(move['way']))
        for later in seen[seen.index(arrival) + 1:]:
            if later.bench != arrival.bench or len(later.pieces) > 1 or later.id == arrival.id:
                continue
            if order.solids.blockers(arrival.pieces, later.pieces, out, bites=order.bites(arrival.pieces)):
                return (f'step {later.id} ({later.body}) before step {arrival.id} ({arrival.body})',
                        [_only_way(arrival, move), dict(move=later.id, before=arrival.id)])
    return None


def _block_in_the_way(proof, clear):
    if not clear:
        return None
    arrival, move = clear[-1]
    out = -np.asarray(move['way'], float)
    box = proof.solids.box(out)[arrival.pieces[0]]
    width = float(min(box[3] - box[0], box[4] - box[1]))
    middle = np.array([(box[0] + box[3]) / 2, (box[1] + box[4]) / 2, box[5] + width])
    place = (axes_across(proof.solids.key(out)).T @ middle).tolist()
    return (f'a block left in the way of {arrival.body}',
            [_only_way(arrival, move), dict(plug=place, size=width * .8, near=proof.name(arrival.there[0]))])


def _only_way(arrival, move):
    """Hold the piece to the way it came, or the tool goes round the fault."""
    return {'way': arrival.id, 'is': [float(x) for x in move['way']]}


def _drawn_to_one_side(proof, clear):
    """The smallest piece that is not lost among the rays."""
    solids = proof.solids
    large = [a for a, _ in clear if solids.volumes[a.pieces[0]] > solids.fit ** 3 * 200]
    if not large:
        return None
    body = min(large, key=lambda a: solids.volumes[a.pieces[0]]).body
    return f'{body} drawn {solids.fit * 8:.2f} to one side', [dict(shift=body, by=[solids.fit * 8, 0, 0])]


def plant(meshes, solids, record, faults, jobs):
    """Every fault must be refused for something the order as given is not refused for."""
    first = Proof(solids, record, jobs).run()
    known, missed = set(first.report.refused), 0
    print('the order as given:', first.verdict())
    listed = [(fault['name'], fault['edits']) for fault in faults] if faults else own_faults(first)
    for name, edits in listed:
        spoiled = Spoiled(meshes, record, edits)
        proof = Proof(_solids_after(solids, spoiled), spoiled.record, jobs).run()
        new = [line for line in proof.report.refused if line not in known]
        missed += not new
        more = f' (and {len(new) - 1} more)' if len(new) > 1 else ''
        print(f'{"refused" if new else "MISSED "}  {name}: {new[0] if new else "nothing new was refused"}{more}')
    print(f'{missed} planted faults were missed' if missed else 'every planted fault was refused')
    return 1 if missed else 0


def _solids_after(solids, spoiled):
    """What was already looked at still holds for the pieces that did not change."""
    if not spoiled.changed:
        return solids
    after = Solids(spoiled.meshes, solids.touch, solids.fit, solids.play)
    changed = {solids.index[name] for name in spoiled.changed}
    for tag, row in solids.known.items():
        if not changed & set(tag[0]):
            after.known[tag] = {j: blocked for j, blocked in row.items() if j not in changed}
    return after
