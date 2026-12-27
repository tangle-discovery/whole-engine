# The check: is every part one solid, and has every joint its gap?

For this engine, from the root of the folder:

```
python3 engine/lists.py                                                     the lists, from the tables
python3 engine/check/jail.py provision here ~/check-python                  a Python that only the judge uses
~/check-python/bin/python engine/check/bench.py parts engine/proof/OTP      one section
python3 engine/state.py OTP                                                 what is still open there
```

`bench.py` alone prints the other commands: `prove` tries whether every part comes in and goes out, `plant` spoils a machine on purpose. Whoever draws a part does not judge it.

`bench.py parts` opens a folder of STEP files and holds it against two lists that you keep. It measures on the exact surfaces, never on triangles. Each measurement runs in a process of its own, so a crash costs one row, and that row is refused.

## The folder

STEP files in mm, every part where it sits in the finished machine, and:

`parts.csv`: one row for each part, with its STEP file.

```
part,file
plate,plate.step
pin,pin.step
```

`joints.csv`: one row for every two parts that touch or stand within 0.3 mm of each other. `kind` is `fixed` or `moving`. `least` and `most` are the smallest and largest gap you allow, in mm.

```
a,b,kind,least,most,on
plate,pin,moving,0.08,0.12,round
plate,pin,moving,0,0.01,flat
nut,pin,fixed,-1.6,0,
```

- `on` may be left out. `flat` compares only the flat faces of the two. `round` compares only the holes of one with the round outside of the other. A pin that rests on its shoulder touches the plate there, so without `on` its row says nothing about the hole.
- A fixed joint may allow a bite, written as a gap below 0: a press, or a thread whose stud is drawn at full size in a hole drawn at drill size.
- Names may be patterns: `nut_*`. Every piece is then held to its nearest partner.
- Other columns are ignored.

## Run it

It needs 64-bit Linux with curl, tar and any Python 3, and about 550 MB. No root, no screen. The first command takes about 15 seconds.

```
python3 jail.py provision here ~/check-python
~/check-python/bin/python bench.py parts machine first --jobs 4
~/check-python/bin/python bench.py plant machine --jobs 4
```

`first` is a folder with the first `parts.csv` and `joints.csv` you wrote. It may be left out. If you give it, a row that is gone since, or that allows more than it did, is refused.

`plant` spoils a copy of your own machine: 0.3 mm too deep at every joint, a file gone, a face missing, a part turned into triangles, a row left out. Every one must be refused. If one is missed, your lists do not guard that joint.

## What it cannot see

- **Motion.** It measures the machine as it stands in the files. Turn the crank, save the parts again and check again.
- **More than the nearest place.** A row speaks of the one place where its two parts are nearest. A bar that lies on the floor of a slot has a gap of 0, whatever room it has at its sides. Two rows, `flat` and `round`, help where the faces differ. For two flat fits in one pair, read the sizes yourself.
- **A bite beside an allowed one.** If a row allows a thread to bite 1.6 mm, then those two parts may also stand 1.6 mm in each other elsewhere. Allow no more than the thread or the press needs. The last line says how many rows allow a bite, and how deep.
- **Less than a hundredth.** A gap is exact to 0.001 mm. The depth of a bite is searched for, and is good to about 0.01 mm. Leave that much in the row.
- **A row you wrote too wide.** It cannot know what the gap should be.

## What it says

The last line has the counts. Exit 0 means nothing was refused. `machine/parts.checked.json` holds every row and every gap.

| Word | Meaning |
|---|---|
| `NOT SOLID` | open, several bodies, invalid, or inside out |
| `TRIANGLES` | a triangle model saved as STEP, or a curve cut into flats |
| `CHANGES` | its volume is different after saving and reading it again |
| `NO FILE`, `NO SOLID` | the list names something the folder does not hold |
| `OVERLAP` | two parts stand in each other, deeper than the row allows |
| `TOO TIGHT`, `TOO LOOSE` | the gap is outside the row |
| `NO ROW` | a part or a touching pair that no list speaks of |
| `UNSEEN` | it could not be measured. That is a refusal |
| `SHORTER`, `LOOSER` | a row is gone, or allows more than on the first list |
| `BAD ROW`, `TWICE` | the row itself makes no sense |

## The proof

On 72 real parts of a locomotive's running gear, with 63 joints:

| | Hidden | Refused |
|---|---|---|
| Overlaps hidden by a second program that was written apart from the check | 23 moving, 38 fixed | all 61, each as `OVERLAP` |
| Overlaps of 0.3 mm hidden by `bench.py plant`, one in every joint | 23 moving, 40 fixed | all 63 |
| A file gone, a face missing, a part in triangles, a row left out | 4 | all 4 |

In two smaller machines, whose threads and press fits bite as drawn, `plant` hid 35 more faults, and all 35 were refused.

On the clean set all 63 joints passed, in 46 seconds. One part was refused, and rightly: the curved slot of `link_R_steel` is cut into 24 flats in the drawing program. So there was no false alarm.
