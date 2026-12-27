#!/usr/bin/env python3
"""Does this order build this machine?

  bench.py prove    MODEL ORDER.json [--jobs N]     every arrival, joint, tool and load; writes ORDER.checked.json
    --bench NAME                                    one bench alone, its units taken as built. For a large machine
  bench.py parts    FOLDER [FIRST]                  can a shop open and make every part, and has every joint its gap?
                                                    FIRST is a folder with the first lists: no row may be gone since
  bench.py plant    MODEL ORDER.json [FAULTS.json]  spoils the order on purpose; every fault must be refused
  bench.py plant    FOLDER [FAULTS.json]            the same for a folder of parts: 0.3 mm too deep at every joint, a
                                                    file gone, a face missing, triangles, a row left out
  bench.py build    MODEL ORDER.json OUT.glb        the machine the steps make, and OUT.csv with a line for each kind.
                                                    A refused order makes nothing
  bench.py answers  MODEL ORDER.json OUT.json       for a page: who stands in each piece's way, each direction
  bench.py measure  MODEL ORDER.json [AFTER]        sizes and weights beside the published ones, worst first. AFTER is
                                                    the model with one master size changed: who did not follow?
  bench.py clash    MODEL MODEL [MODEL ...]         sections that were drawn apart: which pieces share room?
  bench.py read     MODEL OUT.npz                   STEP to meshes, once, so that the rest needs only numpy
  bench.py selftest                                 cases with known answers

MODEL is a .glb, an .npz, a .step, or a folder of them. Every piece stands where it sits in the finished machine and
has its own name. proof/files.py lists the three ways an .npz may be laid out.

ORDER.json. Names are pieces or globs. Other fields are ignored, so this can be the crew's one record.
  {"scale": 1,     model units to these units (1000 for a model in metres and an order in mm; 25.4 for inches)
   "fit": 0.06,    the smallest error that can be seen. A bite narrower than this is a running fit, or mesh error
   "touch": 0.02,  closer than this along the travel is touching, not blocked
   "play": 0.3,    how far a held piece may rattle; more than the widest clearance
   "rows": [       one for each kind of part
     {"kind": "bridge screw", "pieces": ["bridge_screw*"], "density": 7.85, "clearance": 0.02,
      "published": {"mass_g": 0.01, "size": [2.5, 2.5, 3]},
      "thread": {"into": ["mainplate"], "depth": 0.16},     bites that deep on every side; the hole has to be drawn
      "tool": {"name": "1.2 mm screwdriver", "r": 0.7, "length": 40, "handle_r": 5, "handle_length": 80}},
     {"kind": "nut", "pieces": ["nut*"], "thread": {"into": ["stud*"], "depth": 0.5},
      "tool": {"name": "7 mm spanner", "spanner": 90, "width": 14, "thick": 4, "swing": 60},
      "passes": {"torque": 2.4, "to": ["stud*"], "holds": 1.8, "source": "..."}},           refused: it slips
     {"kind": "jewel", "pieces": ["jewel*"], "held": {"to": ["mainplate"], "by": "pressed", "press": 0.01},
      "undo": false, "tool": "a jewelling press: its room was not looked at"},
     {"kind": "clip", "pieces": ["clip"], "material": "spring steel",
      "snap": {"over": ["shaft"], "depth": 0.4, "strain": 0.008}, "tool": "circlip pliers"},
     {"kind": "spring", "pieces": ["spring"], "soft": "steel coil", "force": 600, "pressed_by": "a spring press"},
     {"kind": "bearing", "pieces": ["race", "ball*"], "bought": {"maker": "...", "number": "6004"}},
     {"kind": "crown", "pieces": ["crown"], "moves": "pulls out to set the hands"},         free on purpose
     {"kind": "washer", "pieces": ["washer*"], "turns": "nothing stops it and nothing needs to"}],
   "steps": [      in order. A bench builds a unit; the bench "machine" builds the machine
     {"id": "1", "bench": "barrel", "add": ["drum", "spring", "cover"], "way": [0, 0, -1]},
     {"id": "2", "add": ["mainplate"]},
     {"id": "3", "add": ["@barrel"], "way": [[0, 1, 0], [0, 0, -1, 3]], "down": [0, 0, -1]},
     {"id": "4", "add": ["wheel_a", "wheel_b"], "together": "each bars the other's way"},
     {"id": "5", "add": ["shim"], "by_hand": "a finger until step 6"},
     {"id": "6", "add": ["pinion"], "way": [0, 0, -1], "aside": {"stem": [4, 0, 0]}},        the stem half out
     {"id": "7", "add": ["bar"], "poses": [{"at": [0, 0, 40], "turn": [0, 1, 0, 60]}]}]}     tilted in

"way" is the direction a piece travels as it arrives, or legs of it; the last leg ends at the seat, and every leg but
the first gives its length. Without a way the tool looks for a straight one. "down" is where things fall on that bench
from then on, so turning a machine over is a step with a new "down". "held_with" names a fixture or a second spanner.

FOLDER holds parts.csv, joints.csv and the STEP files, in mm, every part where it sits in the finished machine. The
lists are described in proof/parts.py. Every row must be good: what could not be measured is refused, and so are two
parts nearer than the play that no row speaks of. The last line counts. It looks at the machine standing as drawn: turn
it and look again. A row speaks of the one place where its two parts are nearest, so a shaft that rests on a shoulder
says nothing about its bore, unless the row says "round". Two parts that bite in two places count as deep as the
deepest, so a row that allows a thread also allows that depth elsewhere. FOLDER/parts.checked.json has it all.

A straight way is judged whole, by rays along it, and in and out are one question. A way with "poses" is only tried at
places along it, and the report says how far apart. A row that says "yields" (bends on its way in) is listed and not
judged.

`prove` writes all it found to ORDER.checked.json. Exit 0: nothing refused and nothing left unjudged. 1: refused.
3: nothing refused, and something named could not be judged. Never judged: friction, bending, vibration, wear, fingers,
how a tool is brought to the screw, and every figure the crew wrote into a row itself. The parts of the tool are in
proof/, a file for each question."""
import argparse
import json
import os
import re
import sys

import numpy as np

from proof import faults, files, parts, selftest, tables
from proof.order import one_bench, settings
from proof.prove import EXIT, Proof
from proof.rays import Solids

COMMANDS = ('prove', 'parts', 'plant', 'build', 'answers', 'measure', 'clash', 'read', 'selftest')


def arguments():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('do', choices=COMMANDS)
    parser.add_argument('files', nargs='*')
    parser.add_argument('--jobs', type=int, default=1, help='processes; 1 keeps memory low')
    parser.add_argument('--bench', help='only this bench')
    parser.add_argument('--tol', type=float, default=.01, help='how far a STEP mesh may leave the true surface')
    asked = parser.parse_args()
    if of_parts(asked) and not asked.files:
        parser.error('parts needs a folder')
    if asked.do != 'selftest' and not of_parts(asked) and len(asked.files) < 2:
        parser.error(f'{asked.do} needs two files')
    return asked


def of_parts(asked):
    """Is a folder of parts with its lists asked about, and not a model with an order?"""
    listed = asked.files and os.path.isfile(os.path.join(asked.files[0], 'parts.csv'))
    return asked.do == 'parts' or (asked.do == 'plant' and bool(listed))


def with_parts(asked):
    folder, more = asked.files[0], asked.files[1] if len(asked.files) > 1 else None
    if asked.do == 'plant':
        from proof import spoil
        return spoil.plant(folder, json.load(open(more)) if more else None, asked.jobs)
    return parts.check(folder, more, asked.jobs)


def read(asked):
    pieces = files.load(asked.files[0], 1., asked.tol)
    files.save_npz(asked.files[1], pieces)
    print(f'{len(pieces)} pieces, {sum(len(faces) for _, faces in pieces.values())} triangles; {asked.files[1]}')
    return 0


def clash(asked):
    pieces, sections = {}, {}
    for path in asked.files:
        found = files.load(path, 1., asked.tol)
        start = len(pieces)
        pieces.update({f'{path}/{name}': mesh for name, mesh in found.items()})
        sections[path] = range(start, len(pieces))
    solids = Solids(pieces, **settings({}))
    solids.names = [name.rpartition('/')[2] for name in solids.names]
    return tables.clash(solids, sections, asked.jobs)


def with_order(asked):
    """The commands that need a model and an order."""
    model, order_file, *more = asked.files
    record = json.load(open(order_file))
    load = lambda path: files.select(files.load(path, record.get('scale', 1.), asked.tol), record.get('ignore', []))
    pieces = load(model)
    if asked.bench:
        pieces, record = one_bench(pieces, record, asked.bench, Solids(pieces, **settings(record)))
        print(f'ONLY the bench "{asked.bench}": {len(pieces)} pieces')
    solids, jobs = Solids(pieces, **settings(record)), asked.jobs
    if asked.do == 'plant':
        return faults.plant(pieces, solids, record, json.load(open(more[0])) if more else None, jobs)
    if asked.do == 'build':
        return tables.build(solids, record, more[0] if more else 'machine.glb', jobs)
    if asked.do == 'answers':
        return tables.answers(solids, record, more[0] if more else 'answers.json', jobs)
    if asked.do == 'measure':
        return tables.measure(solids, record, load(more[0]) if more else None, jobs)
    return prove(solids, record, asked)


def prove(solids, record, asked):
    proof = Proof(solids, record, asked.jobs).run()
    print('\n'.join(proof.lines()))
    name = re.sub(r'\.json$', '', asked.files[1]) + (f'.{asked.bench}' if asked.bench else '') + '.checked.json'
    json.dump(proof.as_json(), open(name, 'w'), indent=1, default=as_plain)
    return EXIT[proof.report.outcome]


def as_plain(value):
    return value.tolist() if isinstance(value, (np.ndarray, np.generic)) else str(value)


def main():
    asked = arguments()
    if asked.do == 'selftest':
        return selftest.run(asked.jobs)
    if of_parts(asked):
        return with_parts(asked)
    return {'read': read, 'clash': clash}.get(asked.do, with_order)(asked)


if __name__ == '__main__':
    sys.exit(main())
