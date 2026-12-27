"""Folders of real STEP files with known answers. They need the CAD kernel, so selftest.py runs them where it is."""
import csv
import os
import tempfile

from proof.parts import CODE, JOINTS, PARTS, Folder

SCREW = [('plate', 'pin', 'moving', .08, .12, 'round'), ('plate', 'pin', 'moving', 0, .01, 'flat'),
         ('nut', 'pin', 'fixed', 0, .01)]


def solids():
    """A pin with a head, through a plate with .1 mm of play, and a nut on its end that touches it all round."""
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
    from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
    foot = lambda z: gp_Ax2(gp_Pnt(0, 0, z), gp_Dir(0, 0, 1))
    disc = lambda r, low, high: BRepPrimAPI_MakeCylinder(foot(low), r, high - low).Shape()
    block = BRepPrimAPI_MakeBox(gp_Pnt(-30, -30, 0), gp_Pnt(30, 30, 20)).Shape()
    ring = lambda r: BRepAlgoAPI_Cut(disc(40, 0, 30), disc(r, -5, 35)).Shape()
    lid = BRepAlgoAPI_Fuse(disc(40, 30, 40), disc(24.9, 10, 30)).Shape()
    cup = BRepAlgoAPI_Cut(disc(40, 0, 30), disc(25, 5, 35)).Shape()
    return dict(lid=lid, cup=cup, core=disc(20, -10, 40), close=ring(20.003), tight=ring(19.995), block=block,
                plate=BRepAlgoAPI_Cut(block, disc(10.1, -5, 25)).Shape(),
                pin=BRepAlgoAPI_Fuse(disc(10, -20, 25), disc(15, 20, 25)).Shape(),
                nut=BRepAlgoAPI_Cut(disc(16, -15, -5), disc(10, -20, 0)).Shape(),
                drilled=BRepAlgoAPI_Cut(disc(16, -15, -5), disc(9, -20, 0)).Shape())


def cases():
    from proof import exact
    good = solids()
    pin, plate, nut = good['pin'], good['plate'], good['nut']
    screw = dict(plate=plate, pin=pin, nut=nut)
    change = lambda row, **new: [tuple(new.get(column, value) for column, value in zip((*JOINTS, 'on'), one))
                                 if one is row else one for one in SCREW]
    round_row, flat_row, nut_row = SCREW
    yield 'a pin with play in its hole, resting on its head', screw, SCREW, []
    yield 'the pin .3 to one side', dict(screw, pin=exact.shifted(pin, (.4, 0, 0))), SCREW, ['OVERLAP']
    yield 'its head .3 deep in the plate', dict(screw, pin=exact.shifted(pin, (0, 0, -.3))), SCREW, ['OVERLAP']
    yield 'a plate with no hole', dict(screw, plate=good['block']), SCREW, ['OVERLAP']
    yield 'more play than its row allows', screw, change(round_row, most=.09), ['TOO LOOSE']
    yield 'less play than its row asks', screw, change(round_row, least=.11), ['TOO TIGHT']
    yield 'a moving joint that is allowed to bite', screw, change(nut_row, kind='moving', least=-.1), ['BAD ROW']
    yield 'a nut that nobody lists a joint for', screw, SCREW[:2], ['NO ROW']
    yield ('the same, held against a first list', screw, SCREW[:2], ['NO ROW', 'SHORTER'], SCREW)
    yield ('a range made wider than on the first list', screw, change(round_row, most=.5), ['LOOSER'], SCREW)
    thread, drilled = change(nut_row, least=-1.05, most=0), good['drilled']
    yield 'a thread drawn as a bite, and its row allows it', dict(screw, nut=drilled), thread, []
    yield 'the same nut .3 to one side', dict(screw, nut=exact.shifted(drilled, (.3, 0, 0))), thread, ['OVERLAP']
    fit = [('ring', 'core', 'fixed', 0, .01)]
    seat = [('lid', 'cup', 'fixed', 0, .01, 'flat'), ('lid', 'cup', 'fixed', .08, .12, 'round')]
    yield 'a lid as wide as its cup, with a spigot in it', dict(lid=good['lid'], cup=good['cup']), seat, []
    yield 'a fit of .003, finer than the mesh', dict(ring=good['close'], core=good['core']), fit, []
    yield 'a bite of .005, finer than the mesh', dict(ring=good['tight'], core=good['core']), fit, ['OVERLAP']
    yield 'a file that is gone', dict(screw, nut=None), SCREW, ['NO FILE', 'UNSEEN']
    yield 'a file that is no STEP file', dict(screw, nut='ISO-10303-21; nothing follows'), SCREW, ['UNSEEN']
    yield 'a pin whose skin lacks a face', dict(screw, pin=exact.without_a_face(pin)), SCREW, ['NOT SOLID']
    yield 'a pin of triangles', dict(screw, pin=exact.in_triangles(pin, .01)), SCREW, ['TRIANGLES']


def check(name, shapes, joints, refused, first=None):
    """(is it as expected, what to print)"""
    from proof import exact
    with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as before:
        for part, shape in shapes.items():
            path = os.path.join(folder, part + '.step')
            if isinstance(shape, str):
                open(path, 'w').write(shape)
            elif shape is not None:
                exact.save_step(shape, path)
        for where, rows in ((folder, joints), (before, first or joints)):
            _write(os.path.join(where, 'parts.csv'), PARTS, [(part, part + '.step') for part in shapes])
            _write(os.path.join(where, 'joints.csv'), (*JOINTS, 'on'), rows)
        look = Folder(folder, before).run()
    got = sorted({line[:CODE].strip() for line in look.refused})
    good = set(refused) <= set(got) and bool(got) == bool(refused)
    text = f'{"ok " if good else "BAD"} {name} -> {", ".join(got) or "nothing refused"}'
    return good, text if good else '\n'.join([text, f'    wanted {refused}', *(f'    {line}' for line in look.lines)])


def _write(path, columns, rows):
    with open(path, 'w', newline='') as file:
        csv.writer(file).writerows([columns, *rows])
