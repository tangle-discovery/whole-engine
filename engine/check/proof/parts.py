"""A folder of STEP files, held against the two lists its team keeps: is every part one closed solid with real surfaces,
and does every joint have the gap the list gives it?

parts.csv   part, file            one row for each part: its name, and the STEP file in which it stands in its place. A
                                  file with several solids is told apart by their names. A name with * needs "count"
joints.csv  a, b, kind,           one row for each two parts that touch or nearly do. "fixed" or "moving", and the
            least, most           smallest and largest gap in mm. A fixed joint may allow a bite, as a gap below 0:
                                  a press, or a thread drawn full. Names or globs; other columns are ignored
            on                    may be left out. "flat": only the flat faces of the two are compared. "round": only
                                  the holes of one with the round outside of the other. So a pin that rests on its
                                  shoulder can have a row for its bore and one for the shoulder

A gap is measured on the exact surfaces, at the one place where the two are nearest, as they stand in the files. What
could not be measured is refused, and so is a pair nearer than the play that no row speaks of."""
import collections
import csv
import fnmatch
import hashlib
import itertools
import json
import math
import multiprocessing
import os
import time
from multiprocessing.connection import wait

import numpy as np

from proof.files import free_name
from proof.order import SMALLEST, natural
from proof.rays import AXES, Solids, axes_across

PARTS, JOINTS = ('part', 'file'), ('a', 'b', 'kind', 'least', 'most')
KINDS, FACES = ('fixed', 'moving'), ('round', 'flat')
PATIENCE = 300              # seconds for one measurement; then it counts as not measured
RAYS = 100                  # so many of the rays that see shared room are sent through the real surfaces
EXACT = .001                # mm by which a measured gap may miss its range: numbers written to three places
CODE = 10                   # a refusal begins with its code, this wide

_work = {}                  # what the measuring processes were forked with


# ---------------------------------------------------------------- every measurement in a process of its own
def alone(work, items, jobs):
    """{item: (what was found, None) or (None, why not)}. A kernel that crashes or never ends costs one row, not the
    run."""
    fork, waiting, running, done = multiprocessing.get_context('fork'), list(items)[::-1], {}, {}
    while waiting or running:
        while waiting and len(running) < max(jobs, 1):
            item = waiting.pop()
            ours, theirs = fork.Pipe(False)
            process = fork.Process(target=_answer, args=(theirs, work, item))
            process.start()
            theirs.close()
            running[ours] = item, process, time.time()
        for pipe in wait(list(running), timeout=1):
            item, process, _ = running.pop(pipe)
            try:
                done[item] = pipe.recv()
            except EOFError:
                done[item] = None, 'the CAD kernel crashed'
            process.join()
        for pipe, (item, process, began) in list(running.items()):
            if time.time() - began > PATIENCE:
                process.kill()
                process.join()
                del running[pipe]
                done[item] = None, f'no answer in {PATIENCE} s'
    return done


def _answer(pipe, work, item):
    try:
        pipe.send((work(item), None))
    except (Exception, SystemExit) as error:                    # whatever went wrong, the row says so and is refused
        pipe.send((None, str(error) or type(error).__name__))


def _look_at_file(path):
    from proof import exact, step
    return {name: exact.solid_faults(shape) for name, shape in step.step_shapes(path, free_name).items()}


def _look_at_pair(asked):
    """The gap between two parts; below 0, how deep they stand in each other. The surfaces decide, and rays through the
    meshes are asked too. Where those see shared room and the surfaces show none, the same rays go through the surfaces:
    a mesh can be wrong by more than a small gap. If they see it as well, nothing is known."""
    from proof import exact
    (i, a), (j, b) = ((_work['number'][name], _work['shapes'][name]) for name in asked[:2])
    if asked[2:]:
        return exact.between_faces(a, b, *asked[2:])
    solids, gap = _work['solids'], exact.nearest(a, b).Value()
    deep = exact.shared_depth(a, b) if gap <= solids.touch else 0.
    if deep > solids.touch / 2:
        return -deep
    seen = any(solids.shares_room([i], [j], axis) and _seen_on_the_surfaces(i, j, a, b, axis) for axis in AXES[::2])
    if seen and deep:
        return -deep
    faces = solids.gap(i, j)
    if seen or (faces is not None and faces < gap - 2 * solids.touch):
        what = 'fill the same room' if seen else f'stand {faces:.3f} apart'
        raise ValueError(f'on the exact surfaces they are {gap:.3f} apart, and by rays they {what}')
    return gap


def _seen_on_the_surfaces(i, j, a, b, axis):
    from proof import exact
    solids, turn = _work['solids'], axes_across(axis)
    places = solids.shared_width(i, j, axis)[1]
    places = places[np.linspace(0, len(places) - 1, min(RAYS, len(places))).astype(int)]
    return not len(places) or exact.share_a_line(a, b, places @ turn[:2], turn[2], solids.touch)


# ---------------------------------------------------------------- the lists
def read_list(folder, name, columns):
    path = os.path.join(folder, name)
    if not os.path.isfile(path):
        raise SystemExit(f'{path} is missing. Its columns are {", ".join(columns)}')
    with open(path, newline='', encoding='utf-8-sig') as file:
        rows = [{str(key).strip(): (value or '').strip() for key, value in row.items() if isinstance(value, str)}
                for row in csv.DictReader(file)]
    absent = [column for column in columns if rows and column not in rows[0]]
    if absent or not rows:
        raise SystemExit(f'{path} has no {"column " + ", ".join(absent) if absent else "rows"}')
    return rows


def number(row, column):
    try:
        value = float(row.get(column) or '')
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def as_pair(row):
    """What a row speaks of, whichever of the two it names first."""
    return (*sorted((row['a'], row['b'])), *filter(None, [row.get('on')]))


class Folder:
    """One look at one folder. `seen` keeps what was measured, by the bytes of the files, for the next look."""

    def __init__(self, path, first=None, jobs=1, seen=None):
        self.path, self.first, self.jobs, self.seen = path, first, jobs, {} if seen is None else seen
        self.refused, self.lines, self.began = [], [], time.time()
        self.parts, self.joints = read_list(path, 'parts.csv', PARTS), read_list(path, 'joints.csv', JOINTS)
        self.count = collections.Counter()
        self.files = {}                             # {digest: path}
        self.source, self.gaps = {}, {}             # {piece: (digest of its file, its name in there)}, and
                                                    # {(a, b): (gap, why none)}, {(a, b, "round"): the same}

    def run(self):
        self._judge_lists()
        self._judge_parts()
        self._measure()
        self._judge_joints()
        self._judge_strangers()
        return self

    def _row(self, kind, name, faults, said):
        """One row, one line, and one refusal for each fault in it."""
        self.count[kind, not faults] += 1
        for fault in faults:
            self.refused.append(f'{fault[:CODE]}{kind} {name}: {fault[CODE:]}')
            self.count['unseen'] += fault.startswith('UNSEEN')
        self.lines += [f'{"ok":{CODE}}{kind} {name}: {said}'] if not faults else self.refused[-len(faults):]

    # ------------------------------------------------------------ against the first list
    def _judge_lists(self):
        if self.first is None:
            self.lines.append('no first list was given, so nobody can see whether a row is gone')
            return
        parts, joints = {row['part']: row for row in self.parts}, collections.defaultdict(list)
        for row in self.joints:
            joints[as_pair(row)].append(row)
        gone = []
        for was in read_list(self.first, 'parts.csv', PARTS):
            now = parts.get(was['part'])
            if now is None:
                gone.append(f'SHORTER   part {was["part"]} was on the first list and is gone')
            elif (number(now, 'count') or 1) < (number(was, 'count') or 1):
                gone.append(f'SHORTER   part {was["part"]}: {now.get("count") or 1} now, {was["count"]} at first')
        for was in read_list(self.first, 'joints.csv', JOINTS):
            rows, name = joints.get(as_pair(was), []), f'joint {was["a"]} and {was["b"]}'
            if not rows:
                gone.append(f'SHORTER   {name} was on the first list and is gone')
            for now in rows:
                if now['kind'] != was['kind']:
                    gone.append(f'LOOSER    {name} is {now["kind"]} now and was {was["kind"]} on the first list')
                if number(now, 'least') is not None and number(now, 'most') is not None and (
                        number(now, 'least') < number(was, 'least') or number(now, 'most') > number(was, 'most')):
                    gone.append(f'LOOSER    {name} allows {now["least"]} to {now["most"]} now, and {was["least"]} to '
                                f'{was["most"]} on the first list')
        self.count['gone'] = len(gone)
        self.refused += gone
        self.lines += gone

    # ------------------------------------------------------------ parts
    def _judge_parts(self):
        digests = {file: self._digest(file) for file in {row['file'] for row in self.parts}}
        self.files = {digest: os.path.join(self.path, file) for file, digest in digests.items() if digest}
        self._look_once()
        wanted, twice = collections.Counter(row['file'] for row in self.parts), set()
        taken = collections.defaultdict(set)
        for row in self.parts:
            name, digest, faults, said = row['part'], digests[row['file']], [], ''
            inside, why = self.seen.get(('file', digest), (None, None)) if digest else (None, None)
            if name in twice:
                faults.append('TWICE     the list names it twice')
            twice.add(name)
            if digest is None:
                faults.append(f'NO FILE   {row["file"] or "no file"} is not in the folder')
            elif inside is None:
                faults.append(f'UNSEEN    could not be measured: {why}')
            else:
                found = self._pieces_of(row, inside, wanted[row['file']])
                asked = number(row, 'count') or 1
                if len(found) != asked or ('*' in name and not row.get('count')):
                    named = ', '.join(list(inside)[:6]) or 'nothing'
                    faults.append(f'NO SOLID  {row["file"]} has {len(found)} pieces for it and the list asks for '
                                  f'{row.get("count") or "one"}. In the file: {named}')
                for piece in found:
                    taken[row['file']].add(piece)
                    more = '' if len(found) == 1 else f'{piece}: '
                    faults += [f'{fault[:CODE]}{more}{fault[CODE:]}' for fault in inside[piece][0]]
                    self.source[piece if len(found) > 1 or '*' in name else name] = digest, piece
                said = f'{len(found)} pieces, each ' * (len(found) > 1) + (inside[found[0]][1] if found else '')
            self._row('part', name, faults, said)
        self._judge_unlisted(digests, taken)

    def _judge_unlisted(self, digests, taken):
        for file, digest in digests.items():
            inside = self.seen.get(('file', digest), (None, None))[0] if digest else None
            rest = [piece for piece in inside or {} if piece not in taken[file]]
            if rest:
                self._stranger('part', f'{file}: {", ".join(rest[:6])}', 'NO ROW    parts.csv does not name it')
        listed = {os.path.normpath(row['file']) for row in self.parts}
        for folder, _, files in os.walk(self.path):
            for file in sorted(files):
                path = os.path.normpath(os.path.relpath(os.path.join(folder, file), self.path))
                if path.lower().endswith(('.step', '.stp')) and path not in listed:
                    self._stranger('part', path, 'NO ROW    parts.csv does not name this STEP file')

    @staticmethod
    def _pieces_of(row, inside, sharing):
        """The solids in the file a row speaks of. A file with one solid for one row needs no name in it."""
        if row['part'] in inside:
            return [row['part']]
        if len(inside) == 1 and sharing == 1 and '*' not in row['part']:
            return list(inside)
        return sorted(fnmatch.filter(inside, row['part']), key=natural)

    def _digest(self, file):
        path = os.path.join(self.path, file)
        if not file or not os.path.isfile(path):
            return None
        with open(path, 'rb') as data:
            return hashlib.sha256(data.read()).hexdigest()

    def _look_once(self):
        """A file that was already looked at, by its bytes, is not looked at again."""
        new = {digest: path for digest, path in self.files.items() if ('file', digest) not in self.seen}
        found = alone(_look_at_file, list(new.values()), self.jobs)
        self.seen.update({('file', digest): found[path] for digest, path in new.items()})

    def _once(self, key, make):
        if key not in self.seen:
            self.seen[key] = make()
        return self.seen[key]

    # ------------------------------------------------------------ gaps
    def _measure(self):
        """Every two pieces whose boxes come within the play, and the nearest partner of any piece a row joins."""
        from proof import step
        from proof.files import join
        opened = {digest: self._once(('open', digest), lambda: step.step_shapes(self.files[digest], free_name))
                  for digest in {digest for digest, _ in self.source.values()}}
        shapes = {piece: opened[digest][name] for piece, (digest, name) in self.source.items()}
        meshes = {piece: self._once(('mesh', *self.source[piece]), lambda: step.shape_mesh(shape, .01, join))
                  for piece, shape in shapes.items()}
        self.shapes = shapes
        self.solids = Solids({piece: mesh for piece, mesh in meshes.items() if len(mesh[1])}, SMALLEST['touch'],
                             SMALLEST['fit'], SMALLEST['play'])
        self.names = sorted(self.solids.index, key=natural)
        pairs = {pair for pair in itertools.combinations(self.names, 2) if self._apart(*pair) <= self.solids.play}
        self.count['boxes'] = len(pairs)
        for row in self.joints:
            for one, other in ((row['a'], row['b']), (row['b'], row['a'])):
                for piece, others in ((piece, self._match(other, piece)) for piece in self._match(one)):
                    if others and not any(self._pair(piece, mate) in pairs for mate in others):
                        pairs.add(self._pair(piece, min(others, key=lambda mate: self._apart(piece, mate))))
        pairs |= {(*pair, row['on']) for row in self.joints if row.get('on') for pair in self._pairs(row) & pairs}
        _work.update(shapes=shapes, solids=self.solids, number=self.solids.index)
        keys = {pair: ('pair', self.source[pair[0]], self.source[pair[1]], *pair[2:]) for pair in pairs}
        found = alone(_look_at_pair, [pair for pair in sorted(pairs) if keys[pair] not in self.seen], self.jobs)
        self.seen.update({keys[pair]: answer for pair, answer in found.items()})
        self.gaps = {pair: self.seen[key] for pair, key in keys.items()}

    def _pairs(self, row):
        return {self._pair(a, b) for a in self._match(row['a']) for b in self._match(row['b'], a)}

    def _pair(self, a, b):
        return tuple(sorted((a, b), key=natural))

    def _apart(self, a, b):
        """How far their boxes are apart."""
        boxes = self.solids.box(AXES[0])
        a, b = boxes[self.solids.index[a]], boxes[self.solids.index[b]]
        return float(np.linalg.norm(np.maximum(0, np.maximum(a[:3] - b[3:], b[:3] - a[3:]))))

    def _match(self, name, but=None):
        found = [name] if name in self.solids.index else sorted(fnmatch.filter(self.solids.index, name), key=natural)
        return [piece for piece in found if piece != but]

    # ------------------------------------------------------------ joints
    def _judge_joints(self):
        self.spoken, rows = set(), collections.Counter(map(as_pair, self.joints))
        for row in self.joints:
            on = f'{row["on"]} faces, ' if row.get('on') else ''
            name = f'{row["a"]} and {row["b"]} ({row["kind"]}, {on}{row["least"]} to {row["most"]})'
            faults, pairs = [*self._row_faults(row, rows)], self._pairs(row)
            self.spoken |= pairs
            lost = [side for side in (row['a'], row['b']) if not self._match(side)]
            faults += [f'UNSEEN    could not be measured: there is no solid for {side}' for side in lost]
            said = ''
            if not lost and number(row, 'least') is not None and number(row, 'most') is not None:
                met = {pair: self._met(pair, row.get('on')) for pair in pairs & {*self.gaps}}
                more, said = self._gap_faults(row, met)
                faults += more
            self._row('joint', name, faults, said)

    def _met(self, pair, on):
        """What was measured for a pair. A row for round or flat faces is refused for a bite anywhere all the same."""
        gap, why = self.gaps[pair]
        return self.gaps[(*pair, on)] if on and gap is not None and gap >= 0 else (gap, why)

    @staticmethod
    def _row_faults(row, rows):
        least, most = number(row, 'least'), number(row, 'most')
        if least is None or most is None or least > most:
            yield 'BAD ROW   "least" and "most" are not a range'
        elif row['kind'] == 'moving' and least < 0:
            yield 'BAD ROW   two parts that move on each other cannot be allowed a bite'
        if row['kind'] not in KINDS:
            yield f'BAD ROW   its kind is neither {" nor ".join(KINDS)}'
        if row.get('on') and row['on'] not in FACES:
            yield f'BAD ROW   "on" is neither {" nor ".join(FACES)}'
        if rows[as_pair(row)] > 1:
            yield 'TWICE     two rows speak of these two'

    def _gap_faults(self, row, met):
        """Every piece on either side is held to its nearest partner on the other."""
        least, most, nearest, faults = number(row, 'least'), number(row, 'most'), {}, []
        for pair, (gap, why) in sorted(met.items()):
            if gap is None:
                faults.append(f'UNSEEN    {" and ".join(pair)} could not be measured: {why}')
                continue
            for piece in pair:
                nearest[piece] = min(nearest.get(piece, (math.inf, None)), (gap, pair))
        for gap, pair in sorted(set(nearest.values())):
            who = ' and '.join(pair)
            if gap < min(least, 0) - EXACT:
                faults.append(f'OVERLAP   {who} stand {-gap:.3f} deep in each other')
            elif gap < least - EXACT:
                faults.append(f'TOO TIGHT {who} are {gap:.3f} apart')
            elif gap > most + EXACT:
                faults.append(f'TOO LOOSE {who} are {gap:.3f} apart')
        gaps = sorted(gap for gap, _ in nearest.values())
        if not gaps:
            return faults or ['UNSEEN    could not be measured'], ''
        return faults, f'{gaps[0]:.3f}' + (f' to {gaps[-1]:.3f}' if gaps[-1] - gaps[0] > EXACT else '') + ' apart'

    def _judge_strangers(self):
        """Two parts that touch, bite or stand nearer than the play, and no row speaks of them."""
        for pair, (gap, why) in sorted(self.gaps.items()):
            if pair[:2] in self.spoken or (gap is not None and gap > self.solids.play):
                continue
            how = (f'could not be measured: {why}' if gap is None else f'stand {-gap:.3f} deep in each other' if gap < 0
                   else f'are {gap:.3f} apart' if gap > self.solids.touch else 'touch')
            code = 'UNSEEN    ' if gap is None else 'OVERLAP   ' if gap < 0 else 'NO ROW    '
            self._stranger('pair', ' and '.join(pair), f'{code}they {how}, and joints.csv has no row for them')

    def _stranger(self, kind, name, fault):
        self.count['no row'] += 1
        self._row(kind, name, [fault], '')

    # ------------------------------------------------------------ what is printed
    def verdict(self):
        count, refused = self.count, len(self.refused)
        of = lambda kind: f'{count[kind, True]} of {count[kind, True] + count[kind, False]}'
        bites = [-number(row, 'least') for row in self.joints if (number(row, 'least') or 0) < 0]
        allowed = f'{len(bites)} rows allow a bite, up to {max(bites):g} mm deep' if bites else 'no row allows a bite'
        return (f'{"REFUSED" if refused else "EVERY ROW IS GOOD"}: {refused} refusals. {of("part")} parts are one '
                f'closed solid with real surfaces, {of("joint")} joints are in their range, {count["unseen"]} could '
                f'not be measured, {count["no row"]} have no row, {count["gone"]} rows gone or looser than on the '
                f'first list; {allowed}. {len(self.gaps)} pairs measured, {time.time() - self.began:.0f} s')

    def as_json(self):
        return dict(verdict=self.verdict(), refused=self.refused, rows=self.lines,
                    gaps=[dict(zip(('a', 'b', 'on'), pair), gap=gap, **({'why': why} if why else {}))
                          for pair, (gap, why) in sorted(self.gaps.items())])


def check(folder, first, jobs):
    look = Folder(folder, first, jobs).run()
    print('\n'.join([*look.lines, look.verdict()]))
    json.dump(look.as_json(), open(os.path.join(folder, 'parts.checked.json'), 'w'), indent=1)
    return 1 if look.refused else 0
