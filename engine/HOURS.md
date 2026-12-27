# How one play builds the whole engine in a day

For play 1: every kind of part as a solid, every piece in its place, a first real solve of every problem. Later plays use sections 1, 3, 4 and 5. The order that started the play wins over this file.

One computer: 2 cores, 8 GB of memory, 20 GB of disk. Four agents at once, the lead among them, twelve in all. Clock and shares are a plan made before anyone tried it; write in `ROUNDS.md` what really happened, so that the next plan is better.

## 1. Workshop

`bash engine/workshop.sh`, then `. ~/shop/env.sh` in every shell. It brings CAD, meshing, CalculiX, NGSolve, Cantera, CoolProp, OpenFOAM 1912, the page tools and the judge's own Python, and tries each once. Mend a failing line in the script itself.

When their rows come: SU2 8.6.0 (the `linux64-omp` file of its GitHub release), MULTALL with conda-forge `gfortran` (fetched by script, never reposted), ROSS 3.0.0 for ROTOR-01. Never conda-forge's OpenFOAM: its wall friction is wrong.

**No program counts before it has met a known case** (`solvers.csv`, column `known_case`). The first hour of each solving agent goes there. `known/<PROGRAM>/` keeps the case and what came out.

## 2. Seats and clock

| Hour | Lead | Seat 2 | Seat 3 | Seat 4 |
|---|---|---|---|---|
| 0 | workshop, `depth.py`, `stale.py`, rulings; wave 1 from MAT-01 to BEAR-01 | the kit, then OTP FTP OPB FPB INJ MCC NOZ: 345 kinds | DCT VLV IGN GIM INS TPS: 334 kinds | the rest of wave 1; SYS-06, 12, 15, 16, 26; then wave 3: FLOW-04, 09, 13, EXH-01 first |
| 5 | rulings; opens solids; the four loops | the exact forms | a new agent, who drew nothing: `place.py`, the judge, wave 2, wave 4; FLOW-17, 18, SYS-02, 11 | rest of wave 3; WHOLE-01, DISC-01, VALVE-01 |
| 7 | FLOW-01 and the table for the last time; the first cold reader | rest of waves 5 and 7 | **the page and nothing else**: a new agent | waves 6, 8, 9; the judge again after each change |
| 10 | freeze, post | repairs | the page | sceptic, then the second cold reader |

- **1** Ten kinds of ten families through the whole chain: shaft, bladed wheel, scroll, stud, ring, bent line, bellows, sheet, clamp, loom. Two planted faults refused, one row solved.
- **3** 400 solids, bolts, rings and tubes first. Wave 1 solved. Table ruled.
- **5** `w1`: 679 solids, 8,788 places, one file, turning in a plain viewer. Lists frozen as `ruled/`.
- **7** `w2`: every joint row measured, the exact forms done, waves 2 to 4 solved. FLOW-01 has run again with their efficiencies, losses and heat, the table is ruled for good, changes are rebuilt. Only then the big strength runs.
- **10** `w3`: 80 rows solved or more. ROTOR-01 and SYS-24 again with solved gaps. A size they would still change waits in `requests/`, tried in the table. `stale.py` is empty.
- **11** The act. **11.5** Post and `NEXT.md`: the computer goes at 12.

Before hour 3 the lead alone may change a table; after it, only by a row in `requests/` with its sum.

**Exact forms**, because most rows rest on them: OTP-R02 to R04, N01, S01, S11, H03; FTP-R02 to R06, N01, N02, S16, H04; OPB-H03, FPB-H03, INJ-H01 with its posts, MCC-H01, NOZ-H01, VLV-A02, DCT-O02, GIM-G01. Then the thirty kinds that fill most of the picture.

**Known clashes to rule:** the oxygen shaft's way in (J-A09, A53, A69), J-A48, J-A49, J-A30; pockets of the balance pistons deeper than their row of forces allows (J-A26, J-F32); 273 arrivals without a direction, 68 pairs without a gap.

**Late?** Give up in this order: the long runs of FLOW-19, 20 and 24 (their own sums stay), second ways beyond the ten rows, finer grids, forms of hidden kinds that no row rests on. Never a kind, a piece, a row, a known case or the look.

## 3. Solids

- `cad/kinds.csv`: one row a kind: family, sizes as formulas over `numbers.csv` and joint rows. A part is its family's function called with that row. A place is a pattern function. A size that no table holds gets a row in `cad/sizes.csv`, marked assumed, with its reason. No typed size anywhere else.
- Channels, blades and posts: build one sector, copy it, sew it. Threads: a helix in the part's own file, a plain cylinder in the placed one.
- STEP files carry neither depth nor time: the same table gives the same bytes.
- `build.py` rebuilds what a change touches. A new solid replaces the old one only once it reads back as one closed body.
- Heavy jobs go through `slot cad`; from hour 5 it takes solves too when it stands empty.

## 4. The judge

An agent who drew no part starts it: `~/check-python/bin/python engine/check/bench.py parts engine/proof/X engine/ruled/X`.

- X is each of the thirteen sections; `BETWEEN`, every pair that crosses from one section into another; `CUT`, the 18 kinds that are cut from another part's body (one piece of each, set apart).
- `place.py`, yours to write, fills `proof/X/placed/`: of every kind of pair one real pair of neighbours, in the engine's frame. It sets `count` in `parts.csv` to what it placed and writes `files.json`, `{id: sha256 of its file in solids/}`, which `state.py` reads. Only then freeze the lists as `ruled/`: a count or a limit that shrinks later is refused.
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
