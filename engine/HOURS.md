# How one play builds the whole engine in a day

For play 1: every kind of part as a solid, every piece in its place, a first real solve of every problem. Later plays use sections 1, 3, 4 and 5. The order that started the play wins over this file.

One computer: 2 cores, 8 GB of memory, 20 GB of disk. Four agents at once, the lead among them, twelve in all. Clock and shares are a plan made before anyone tried it; write in `ROUNDS.md` what really happened, so that the next plan is better.

## 1. Workshop

`(setsid nohup bash engine/workshop.sh >~/workshop.log 2>&1 </dev/null &)` once, and `tail -5 ~/workshop.log` until it says "the workshop stands"; then `. ~/shop/env.sh` in every shell. Started plainly, a shell may cut it off in the middle. When a line fails: [`FAILURES.md`](FAILURES.md), sixteen places and their cures. Whoever runs it first writes the real minutes, disk and memory there. **Never run the `setup.sh` that comes with the skill `machine-making`,** though the skill says to start it first: it overwrites `env.sh` and `slot` and fills the disk. (Both files are read-only, so it stops there.) `look PAGE.html FOLDER` photographs a page on a phone and a large screen and prints its errors: `slot page look page.html out`. There is no compiler: no `codeStream`, no `coded` boundary, no `#calc` in OpenFOAM. It brings CAD, meshing, CalculiX, NGSolve, Cantera, CoolProp, OpenFOAM 1912, the page tools and the judge's own Python, and tries each once. Mend a failing line in the script itself.

When their rows come: SU2 8.6.0 (the `linux64-omp` file of its GitHub release), MULTALL with conda-forge `gfortran` (fetched by script, never reposted), ROSS 3.0.0 for ROTOR-01. Never conda-forge's OpenFOAM: its wall friction is wrong.

**No program counts before it has met a known case** (`solvers.csv`, column `known_case`). The first hour of each solving agent goes there. `known/<PROGRAM>/` keeps the case and what came out.

## 2. Seats and clock

| Hour | Lead | Seat 2 | Seat 3 | Seat 4 |
|---|---|---|---|---|
| 0 | workshop, `depth.py`, `stale.py`, rulings; wave 1 from MAT-01 to BEAR-01 | the kit, then OTP FTP OPB FPB INJ MCC NOZ: 345 kinds | DCT VLV IGN GIM INS TPS: 334 kinds | `place.py` and the judge on the ten kinds of hour 1, then on every fifty finished; the rest of wave 1; SYS-06, 12, 15, 16, 26; then waves 3 and 4, whose meshes wait for no solid: FLOW-04, 09, 13, EXH-01 first |
| 5 | rulings; opens solids; the four loops | the exact forms; repairs of every solid the judge refuses, in all thirteen sections | a new agent, who drew nothing: the judge, wave 2; FLOW-17, 18, SYS-02, 11 | rest of waves 3 and 4; then what a new pressure cannot move: BOND-01, SYS-07, 17, 27 and the elastic runs of BODY-01, BOLT-01, FIT-01, ACT-01, BUCKLE-01, MODE-01 on unit loads (1 bar, 1,000 rpm, 100 K) |
| 7 | FLOW-01 and the table for the last time; the first cold reader sits in seat 3 before the page agent is hired | waves 5 and 7: unit loads scaled and added, only what yields or slips runs again | **the page and nothing else**: a new agent | waves 6, 8, 9; the judge after each change |
| 10 | freeze, post | repairs | the page | sceptic, then the second cold reader |

**Second ways cross over at hour 7**, each written from `solvers.csv` alone before the other's folder is opened: seat 2 those of FLOW-06, FLOW-09, COLD-01 and ROTOR-01, seat 4 those of OX-01 and DISC-01.

**Files the team writes itself, and who:** `cad/kinds.csv` and `known/` whoever needs them first. Lead: `depth.py`, `stale.py`, by hour 9 `finish.py` and `waiting.csv`. Seat 2: `build.py`, `join.py`. Seat 4: by hour 7 `motion.json`, a result file or "not solved" for each moving kind, and `margins.csv`. Whoever compares with photographs: `photo.csv`.

- **1** Ten kinds of ten families through the whole chain: shaft, bladed wheel, scroll, stud, ring, bent line, bellows, sheet, clamp, loom. Two planted faults refused, one row solved.
- **3** 400 solids, bolts, rings and tubes first. Wave 1 solved. Table ruled.
- **5** `w1`: 679 solids, 8,788 places, one file, turning in a plain viewer. Lists frozen as `ruled/`.
- **7** `w2`: every joint row measured, the exact forms done, waves 2 to 4 solved. FLOW-01 has run again with their efficiencies, losses and heat, the table is ruled for good, changes are rebuilt. Only then the strength runs that need real pressures.
- **10** `w3`: all 89 rows are the aim; fewer than 60 honest ones is a failed day. None is thinned to reach a number. ROTOR-01 and SYS-24 again with solved gaps. A size they would still change waits in `requests/`, tried in the table. `stale.py` is empty.
- **11** The act. **11.5** Post and `NEXT.md`: the computer goes at 12.

Before hour 3 the lead alone may change a table; after it, only by a row in `requests/` with its sum.

**Exact forms**, because most rows rest on them: OTP-R02 to R04, N01, S01, S11, H03; FTP-R02 to R06, N01, N02, S16, H04; OPB-H03, FPB-H03, INJ-H01 with its posts, MCC-H01, NOZ-H01, VLV-A02, DCT-O02, GIM-G01. Then the thirty kinds that fill most of the picture.

**Known clashes to rule:** the oxygen shaft's way in (J-A09, A53, A69), J-A48, J-A49, J-A30; pockets of the balance pistons deeper than their row of forces allows (J-A26, J-F32); 273 arrivals without a direction, 68 pairs without a gap.

The long runs of FLOW-19, 20 and 24 wait until every row has its first solve; their own sums stand in.

**Late?** Give up in this order: second ways beyond the six above, finer grids, forms of hidden kinds that no row rests on. Never a kind, a piece, a row, a known case or the look.

## 3. Solids

- `cad/kinds.csv`: one row a kind: family, sizes as formulas over `numbers.csv` and joint rows. A part is its family's function called with that row. A place is a pattern function. A size that no table holds gets a row in `cad/sizes.csv`, marked assumed, with its reason. No typed size anywhere else.
- Channels, blades and posts: build one sector, copy it, sew it. Threads: a helix in the part's own file, a plain cylinder in the placed one.
- STEP files carry neither depth nor time: the same table gives the same bytes.
- `build.py` rebuilds what a change touches. A new solid replaces the old one only once it reads back as one closed body.
- Heavy jobs go through `slot cad`; it takes solves too whenever it stands empty.

## 4. The judge

An agent who drew no part starts it after every fifty finished kinds, seat 4 from hour 1, seat 3 from hour 5, seat 4 again from hour 7, and tells the drawer while the drawer still works: `slot cad ~/check-python/bin/python engine/check/bench.py parts engine/proof/X engine/ruled/X`. Its own proof is `bench.py selftest`.

- X is each of the thirteen sections; `BETWEEN`, every pair that crosses from one section into another; `CUT`, the 18 kinds that are cut from another part's body (one piece of each, set apart; only OPB-J02 stands inside its OPB-J04, for joint J-B04).
- `place.py`, yours to write by hour 1, whole by hour 3, fills `proof/X/placed/`: of every kind of pair one real pair of neighbours, in the engine's frame. It sets `count` in `parts.csv` to what it placed and writes `files.json`, `{id: sha256 of its file in solids/}`, which `state.py` reads. Only then freeze the lists as `ruled/`: a smaller count or a wider limit is refused later. `lists.py` writes the full counts back, so run `place.py` again after it. At hour 7, after the last ruling, the lead freezes `ruled/` once more; each row that became wider has its line in `requests/`.
- The other pieces are held against each other by boxes, and the result says so.
- A ring of more than a hundred channels is measured on one sector: one measurement ends after 300 seconds.

## 5. Solves

```
. ~/shop/env.sh; setsid nohup slot solve timeout 5400 python run.py >log 2>&1 </dev/null &
```

- One core, 3 GB, 250,000 unknowns or 100,000 cells. Time a small case first. Write the next program while it runs.
- Flow meshes come from the same surface functions as the solids, so no flow waits for a boolean. Where the wetted face differs from the finished solid by 0.05 mm, or by 1 percent of a gap, throat or channel, run again.
- One model serves many rows (`SOLVERS.md`, "Shared models").
- `solve/<ROW>/`: `run.py`; `field.npz` if there is a field; `result.json`: value, unit, limit, band, residual, balance, cells, minutes, hashes of solids and table, which known case the program met, who wrote, who read.
- A row whose first solve names no solid stands on the table; `depth.csv` says so. It also says which rows are solved fields and which are sums.
- `stale.py` is row SYS-28: hashes from each result back to solid, table, mesh and program, and the list of what must run again.
