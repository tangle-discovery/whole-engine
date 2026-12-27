# What must be solved, in which order, with which programs

Of 90 listed problems, seven were a second copy of another and are joined; six were missing and are added: **89 rows** in `solvers.csv`. The engine is calculated, never built. **As listed they do not fit play 1:** the first solves added up to 1,890 minutes. Cut to what decides, they take **1,129 core-minutes** with solids and page, against 1,440 in 12 hours on 2 cores. The rest is for second routes and one rebuild. Agent time is tighter: 4 agents x 12 hours / 89 rows = 32 minutes a row. If time runs short, the long runs of FLOW-19, 20 and 24 move to play 2; an own sum still answers each in play 1. Hours and seats: [HOURS.md](HOURS.md).

## The waves

| Wave | Rows, in order (**new**) | Core-min | It changes |
|---|---|---|---|
| 1 Table, no solids | MAT-01, FLOW-02, SYS-28, FLOW-01, 06, 08, 07, ROTOR-01, BEAR-01, **COLD-01**, **OVER-01**, FLOW-14, 22, 23 | 104 | all sizes; then freeze the table |
| 2 Solids in place | SOLID-01, GAP-01, ORDER-01, MAKE-01 | 230 | 8,111 pieces have no place yet |
| 3 Flow | FLOW-12, 09, 04, **EXH-01**, FLOW-11, 13, 26, 03, 05, 15, 19, 27, 28, 24, 21 | 183 | efficiencies, losses, streaks, wall heat |
| 4 Temperature | FLOW-20, 10, 16, **TORCH-01**, FLOW-30, 25, **CHEM-01** | 71 | dams, face, copper wall |
| 5 Strength | **BOND-01**, HEAT-01, BODY-01, DISC-01, FIT-01, CLEAR-01, LINER-01, BOLT-01, SEAL-01, WHOLE-01, VALVE-01, ACT-01, BUCKLE-01, SYS-07 | 194 | walls, studs, running gaps |
| 6 Shaking | MODE-01, FORCE-01, FIV-01, FLOW-17, 18, ROTOR-02, WHOLE-02, SYS-02, 11, 08, 14 | 83 | blade and vane counts, clamps |
| 7 Life | CREEP-01, CRACK-01, WEAR-01, OX-01, SYS-21 | 34 | metals, fillets, coatings |
| 8 Nerves | SYS-12, 06, 15, 05, 03, 04, 16, 17, 13 | 68 | sensors, motors, valve windows |
| 9 Judgement | SYS-18, 19, 20, 22, 26, 27, 23, 24, 29, 30 | 162 | the next table, the page |

**Four loops run backwards**: (a) FLOW-04, 09 and EXH-01 to FLOW-01 and every size; (b) CLEAR-01 to FLOW-07, 08, ROTOR-01 and FLOW-01; (c) FLOW-19 and 20 to LINER-01, the wall and FLOW-22; (d) MODE-01 and FORCE-01 to blade counts. Repeat FLOW-01 and ROTOR-01 after waves 3 and 5: one pass is never the end. SYS-06, 12, 15, 16 and 26 wait for nobody and fill idle cores.

**Shared models.** Turned pump sections: FLOW-10, HEAT, CLEAR, FIT. One-blade sector: DISC, MODE, FORCE, CRACK. Half-channel strip: FLOW-20, LINER, CREEP. Injector cell: FLOW-12, 15, 16. Fluid bodies of GAP-01: FLOW-11, 17, 18, SYS-02. Condensed bodies with beams: WHOLE-01, 02, SYS-08, 11. One pipe network: FLOW-01, 08, 22, 27. One set of 500 drawn engines: SYS-18, 19, 20, 22, 23.

**Largest single solve: 250,000 unknowns, one at a time.** CalculiX took 124 s and 2.2 GB at that size, and 8.0 GB at 659,302 ([published timing](https://www.seamplex.com/feenox/tests/nafems/le10/report-tet.pdf)). Flow cases stay near 100,000 cells: 2,000 iterations take 13 to 17 core-minutes.

**A mark judges the solve, never the engine.** The first list asked some solves to return our own assumptions (0.78 for a pump, 1,639 kN for the bell): a right solve would have failed and a poor one passed. Now a mark asks how near two ways come; where it gives no number for that, it is 5 percent of the deciding value and the same side of its limit. The distance to an assumption is a verdict on the engine, and a broken limit is red and costs no depth.

**What it all costs once.** The full solves need about 987,000 core-hours, most of it flow and fire; one play on two cores has 24. The three that move every size are small beside that: FLOW-04 for the oxygen pump, FLOW-09 for its turbine and FLOW-20 at the hottest place of the wall need about 12,900 together.

## The programs: 5.1 GB, so about 15 GB stay free

| Program | MB on disk | Where the size comes from |
|---|---|---|
| Python 3.12, CalculiX 2.24, Node 22 | 810 | conda-forge index, 33 packages summed |
| 102 Python packages, among them build123d 0.13.0 with kernel 8.0.1.2 (423), OpenTURNS (301), CasADi (281), NGSolve with mesher (261), numba (195), Playwright (171), gmsh 4.15.2 (108), Cantera (62), CoolProp (41) | 2,463 | files inside each wheel on PyPI, summed |
| OpenFOAM 1912 | 500 | Debian index: 419 for its two packages, 746 with every library it names; 500 is my guess of what it needs |
| SU2 8.6.0; headless Chromium | 386 | files inside each download |
| MULTALL 20.9 and gfortran; ROSS 3.0.0 with plotly, pandas, pint | 372 | Debian index; wheels |
| The judge's own Python for `bench.py`; three.js, meshoptimizer, fflate | 575 | engine/check/README.md; 25 is an estimate |

Delete the download caches, about 1 GB. Left out, rows covered: the full workshop script (5.3 GB, plus FEniCSx 3.2), OpenModelica (2.4), code_aster (1.5), Blender and a dozen small ones. Second ways are NGSolve against CalculiX, or a program by another agent who has not seen the first.

## Ten rows most likely to change the engine

1. **FLOW-04, pump efficiency.** 0.78 and 0.75 are assumed. Five points less in all machines lifts the pumps to 705 and 808 bar; walls are drawn for 660 and 770.
2. **FLOW-09, turbine efficiency.** The same 0.78, never flowed.
3. **OX-01, hot oxygen on K-500.** Tips run 287 m/s at 451 bar and 600 K, 13 times the tested speed. A no changes the metal of up to 131 kinds.
4. **LINER-01 with MAT-01.** Red today: 48 to 114 cycles, 80 needed. Fatigue data for printed GRCop-42 does exist ([NASA, Table 6](https://ntrs.nasa.gov/citations/20220008606)). My fit: about 210 cycles at a strain concentration of 2, 75 to 91 at 3, before scatter and creep.
5. **FLOW-19 and 20, wall heat.** Two formulas give 559 and 649 K on the methane side. Channels and pump pressures follow.
6. **COLD-01, new.** Methane freezes at 103 to 105 K at preburner pressure; the oxygen arrives at 108.4 K. The table allows tank oxygen down to 66 K; below about 87 K it leaves the pump colder than that, and only a warm wall prevents ice.
7. **FLOW-06, axial push.** 863 kN against 352 kN rests on an assumed swirl of 0.5.
8. **ROTOR-01 with FLOW-07.** Both shafts whirl without the hot bush and are calm with it, by formula only. What happens if the bush of the oxygen shaft loses its liquid and fills with exhaust gas is not solved.
9. **FLOW-13, flame and streaks.** The oxygen-rich preburner was chosen because its flame should stay on 60 posts; nobody has shown it. A half-blocked hole gives 2,310 K at the face; what reaches the vanes is unknown.
10. **DISC-01 with OVER-01, new.** Methane wheels reach 625 and 675 MPa at 115 % speed, about 630 allowed. If a pump loses its load, the turbine passes 115 % in 5 to 10 ms and heads for about twice its speed; methane wheels burst at 1.9 times.

## What nobody can solve today, and why

- **Whether K-500 catches fire** when rubbed or struck at 400 bar and 600 K. No public test; it needs a rig.
- **Whether the flame stays calm** at 230 bar. We found no measured flame response; about 5,000 card-hours would still be unproven. FLOW-18 gives a range.
- **Soot and slow chemistry** at 460 bar: we know no reaction set measured there.
- **Printed metals:** K-500 hot and cold, K-500 and 718 in hot hydrogen, GRCop-42 held in hot gas. Test pieces, not computing.
- **Friction in the real printed channels; density of oxygen with 5 % water above 300 bar.** We found no measurement.
- **Proof of whole-shaft whirl.** We can calculate it; no public blind test exists.
- **Inducer surge and side load:** a rule from 1971, or about 60,000 core-hours. **Bell side load and base heat** need a vehicle; none is given.
- **Starting, stopping and all between** are left out by our own rule. In real engines they set some sizes.

**Not checked.** Nothing was installed; only the folder's own Python ran, on a copy. Iteration counts are judgement; the short install is untried. Four long briefs were read in part. I opened only the copper data and the solver timings; other known cases stand as the specialists gave them.
