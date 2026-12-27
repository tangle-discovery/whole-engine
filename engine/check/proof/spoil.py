"""Faults made on purpose in a folder of parts, in real STEP files, and the same check run on each of them."""
import csv
import os
import shutil
import tempfile

from proof.parts import JOINTS, PARTS, Folder, as_pair, number

DEEP = .3                   # mm: the overlap that the checkers of other teams let pass


class Spoiled:
    """A copy of the folder with one file for each piece, and edits made one after another:

    {"push": [a, b], "deep": mm, "bite": mm}  b goes that deep into a, where the two are nearest. bite: how deep they
                                              may stand in each other as drawn, 0 if it is left out
    {"drop": part}  its file is gone      {"open": part}  one face is missing from its skin
    {"triangles": part}  the same shape cut into flat triangles      {"unsaid": [a, b]}  their row is gone"""

    def __init__(self, look, where):
        from proof import exact
        self.shapes, self.where, self.exact = look.shapes, where, exact
        self.parts = [dict(part=piece, file=f'{k}.step') for k, piece in enumerate(look.shapes)]
        self.joints = [{column: row.get(column, '') for column in (*JOINTS, 'on')} for row in look.joints]
        for row in self.parts:
            exact.save_step(look.shapes[row['part']], os.path.join(where, row['file']))
        self.write()

    def write(self):
        for name, columns, rows in (('parts.csv', PARTS, self.parts), ('joints.csv', (*JOINTS, 'on'), self.joints)):
            with open(os.path.join(self.where, name), 'w', newline='') as file:
                table = csv.DictWriter(file, columns)
                table.writeheader()
                table.writerows(rows)

    def with_edits(self, edits, where):
        """The same folder somewhere else, spoiled."""
        shutil.copytree(self.where, where)
        copy = object.__new__(Spoiled)
        copy.__dict__.update(self.__dict__, where=where, joints=list(self.joints))
        for edit in edits:
            word = next((word for word in ('push', 'drop', 'open', 'triangles', 'unsaid') if word in edit), None)
            if word is None:
                raise SystemExit(f'an edit this tool does not know: {edit}')
            getattr(copy, '_' + word)(edit)
        copy.write()

    def _file(self, part):
        found = [os.path.join(self.where, row['file']) for row in self.parts if row['part'] == part]
        if not found:
            raise SystemExit(f'a fault names the part "{part}", and the folder has none')
        return found[0]

    def _push(self, edit):
        a, b = edit['push']
        gap, way = self.exact.way_into(self.shapes[a], self.shapes[b], edit.get('bite', 0.))
        shift = way * (gap + edit.get('deep', DEEP))
        self.exact.save_step(self.exact.shifted(self.shapes[b], shift), self._file(b))

    def _drop(self, edit):
        os.remove(self._file(edit['drop']))

    def _open(self, edit):
        self.exact.save_step(self.exact.without_a_face(self.shapes[edit['open']]), self._file(edit['open']))

    def _triangles(self, edit):
        self.exact.save_step(self.exact.in_triangles(self.shapes[edit['triangles']]), self._file(edit['triangles']))

    def _unsaid(self, edit):
        self.joints = [row for row in self.joints if as_pair(row)[:2] != tuple(sorted(edit['unsaid']))]


def own_faults(look):
    """Every joint pushed too deep, at the first two pieces it joins, and each way in which a file can lie once."""
    faults = []
    for row in look.joints:
        pair = next(((a, b) for a in look._match(row['a']) for b in look._match(row['b'], a)
                     if (look.gaps.get(look._pair(a, b)) or (None,))[0] is not None), None)
        if pair and number(row, 'least') is not None:
            bite = max(0., -number(row, 'least'))                         # what the row itself allows
            deep = DEEP + bite
            faults.append((f'{pair[1]} {deep:g} deep in {pair[0]} ({row["kind"]})',
                           [dict(push=pair, deep=deep, bite=bite)]))
    first, last = look.names[0], look.names[-1]
    spoken = look.joints[0]
    return faults + [(f'no file for {last}', [dict(drop=last)]), (f'{first} with a face missing', [dict(open=first)]),
                     (f'{last} in triangles', [dict(triangles=last)]),
                     (f'no row for {spoken["a"]} and {spoken["b"]}', [dict(unsaid=[spoken['a'], spoken['b']])])]


def plant(folder, faults, jobs):
    """Every fault must be refused for something the folder as given is not refused for. A part that was pushed has to
    be named with the one it was pushed into: that some other joint noticed is not enough."""
    given, missed, unmade, seen = Folder(folder, None, jobs).run(), 0, 0, {}
    print('the folder as given:', given.verdict())
    listed = [(fault['name'], fault['edits']) for fault in faults] if faults else own_faults(given)
    with tempfile.TemporaryDirectory() as room:
        base = Spoiled(given, tempfile.mkdtemp(dir=room))
        first = Folder(base.where, base.where, jobs, seen).run()
        known = set(first.refused)
        for k, (name, edits) in enumerate(listed):
            where = os.path.join(room, f'fault{k}')
            try:
                base.with_edits(edits, where)
            except ValueError as error:
                print(f'NOT MADE  {name}: {error}')
                unmade += 1
                continue
            look = Folder(where, base.where, jobs, seen).run()
            pushed = [f' {" and ".join(look._pair(*edit["push"]))} ' for edit in edits if 'push' in edit]
            new = [line for line in look.refused if line not in known
                   and (not pushed or any(pair in line for pair in pushed))]
            missed += not new
            more = f' (and {len(new) - 1} more)' if len(new) > 1 else ''
            print(f'{"refused" if new else "MISSED "}  {name}: {new[0] if new else "nothing new was refused"}{more}')
            shutil.rmtree(where)
    print(f'every planted fault was refused, {len(listed)} in all' if not missed + unmade else
          f'{missed} of {len(listed)} planted faults were missed, and {unmade} could not be made')
    return 1 if missed + unmade else 0
