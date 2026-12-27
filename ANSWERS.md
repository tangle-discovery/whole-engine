# Answers to the two critics

26 and 27 December 2026. **Both critics were AI agents. No engineer has read or reviewed this work.** Before the first solid, two agents that had made none of it went through the folder. The first took the parts of ten kinds of engineer and of one from the year 2126; in none of the eleven parts did it accept the design. The second took the part of the leader who has to work from the folder and said: not ready to start. Forty-nine points. Each was checked by a sum or a run of our own before anything changed.

**Result.** 47 points were real as written and are mended. One was half right (first reader, 8). One cannot be mended in this folder: the prover that decides is a program outside of it (second reader, 8). One cure was refused and replaced by the critic's own second choice (first reader, 1). Nothing was mended by making the job smaller: the engine still has all its sections, one more play and five more points in the list of what finished means.

**One thing stays red on purpose:** the copper wall misses its life at the low edge of the band. `engine/red.csv` names the play that owes the wall.

Where the tables were before: `engine/history/numbers-before-second-review.csv`. What moved and why: `engine/RULINGS.md`, second part.

## First reader: an agent in the part of ten engineers

| # | Point | How we checked | What was done |
|---|---|---|---|
| 1 | The nut on the post tip that holds the face plate cannot exist | An M15 thread leaves 0.1 mm of a fuel gap that needs 0.94. True, and there is no way in either | Struck. **His first cure, a hooked sleeve, was refused:** a sleeve fixed to one plate cannot be turned home on 216 posts at once. Taken instead: 60 tie bolts M6 in the lands between the flames, blind into bosses under the plate, 183 MPa each, first tone 3,805 Hz. All 60 places calculated: at least 13.29 mm from every flame axis, no point of the plate more than 34 mm from a bolt. `places.py`, COMBUSTION-AND-HEAT 5.6, play 2 |
| 2 | The lid of the oxygen dome seals inside the hole it should close | Outer posts and distributor plate need 341 mm, the seal stood on 330 | Opening 346, seal 358, 28 studs M20 on 404 mm, pull 2,547 kN, factor 1.80. **Found beside it:** the new studs would have ended in the gas of the oxygen inlet; the seat was raised 30 mm. `d_dome`, `cl_dome`, `floor_cap` watch it |
| 3 | The taper of the post undoes the mixing sum | Annulus 42 mm2 opens to 70 at the lip | The plate bore narrows with the post, 15.20 to 13.99 mm; gap 1.03 mm at the lip; recess 3 mm instead of 6, so seven of the ten cooled millimetres work. Face temperature given as a range |
| 4 | Copper life mixes three stations; the honest figure fails point 14 | At the throat alone 1.04 percent of strain: 114 cycles, 48 at a concentration of 3 | Both rows stand in the table, one of them red. **We did not choose a cure on paper to turn it green.** His lever, a warmer closeout, would lengthen life and has no drawing yet. Two walls of 0.6 mm pass by the sum, and nobody has shown that web in print. The chamber play must solve the wall, find the concentration and change what fails. A second published heat law, added now, puts the methane side 90 K hotter: life 38 if that one is right |
| 5 | "About 170 kelvin" in public is wrong | 99.4 MW/m2 through 0.7 mm: 221 K | Corrected in SERIES, play 3 and the commission, with a symbol |
| 6 | The studs that hang the chamber end in the gas | 24 mm of metal for a hole that needs 32 | Floor of the manifold raised to 42 mm outside radius 205. `floor_mcc` watches it |
| 7 | The oxygen pump cover fails its hard sum while the table is green | 1.34 where 1.4 is asked | 22 studs M27 and 20 M27; rows `sf90_pO` 1.43 and `sf90_pF` 1.52 at the pressure nine of ten engines stay under. Our own check then integrated the true pull: the rule is 2.5 times harsher than the gas. It stays harsh |
| 8 | The front damper rings touch under side load | **Oxygen: true,** 129 um in 120. **Methane: not true.** The program had used 44 mm for a first ring that is 55 long; with the right length it moves 69 um of 100 | Oxygen ring 65 mm long: 90 um of 120. Bearing stops at 80. Program corrected. Four rows watch both shafts |
| 9 | The turbine blade rings at the beat of a ring of flames | 6,623 Hz is 18.06 beats a turn | Flames in rings of 6, 8, 22 and 24. A rule in `build_tables.py` now reads every blade tone against every count |
| 10 | The methane tie bolt holds 1.03 times the parting force | True | M20 in a bore of 22: 1.62. Oxygen M28: 1.71 at the wheel, 1.52 at the impeller |
| 11 | Results are typed into the table and cannot turn red | True for twelve | Role `verdict`; `verdicts.py` runs the slow programs and compares |
| 12 | Half of the second routes repeat the first | True | Each line of `check.py` is marked ROUTE, BOOKS or BOUND: 16, 6 and 2. Four new routes. One of them found the 90 K between two heat laws, another a ring coefficient that had gone stale |
| 13 | One aluminium block joins the oxygen side and the methane side | True | Two blocks, Monel 400 and 316L, each with filter, regulator and relief valve; two check valves in each line |
| 14 | Play 1 names the wrong wheel | 194 against 226.4 mm | Root 201, tip 251. Sizes in play fields now carry symbols, and a program compares them with the table; so it does with kinds and pieces |
| 15 | The edge of the cycle is told in two ways | It closes at 279 and not at 280 | One figure everywhere. The 350 bar play opens with what can be done now |
| 16 | Drawing rows carry sizes of the first draft | True in five places | Corrected, 531 numbers in the texts carry a symbol. The blade table and the turbine triangles were stale as well and are new |
| 17 | Steering push and ball pressure too low | 231 MPa on the ring that touches | Both are formulas now |
| 18 | From 2126: the engine should ask its own questions | The best idea of the two reviews | **Built and commissioned.** `engine/ask.py` takes any change and returns every row that moves, the first limit to break and where, the joints, parts and steps it touches, and by name what it could not answer. Play 6, "Change any number of this rocket engine and watch it answer everywhere". Points 22 to 25 of the commission count what it owes. It has already earned its place: 152 of 209 chosen sizes turned out to be tied to no part yet, and it says so each time |

## Second reader: an agent in the part of the leader

| # | Point | How we checked | What was done |
|---|---|---|---|
| 1 | The master check turns green over empty files | We did it: green | `state.py` accepts a solid only when the prover has opened it and the file has not changed since. Five kinds of false file planted, all refused |
| 2 | The start command overwrites the frozen tables | True | `build_tables.py` writes nothing without `--write`, refuses `--write` on a sister table, ends with 1 while anything is red |
| 3 | The same program rewrites the log of rounds | True | It touches a named list of texts |
| 4 | Point 3 rewards the pump that seizes | 25 running gaps stood where a solid is measured at rest | Columns for the limits at rest and for the growth to running, with its sum. Nine rows still say OPEN and stand in the list of open points |
| 5 | 106 joint rows have no limits, 185 can be misread by two | True | `lists.py` makes 1,058 real pairs for the prover, each with one gap at the nearest place. 68 pairs are open, by name |
| 6 | The 105 steps cannot pass our own prover | True | 679 arrivals, one kind at a time, in 105 chapters. 406 have a first direction, 273 ask for one |
| 7 | The brief hands the lead its exit | True | The sentence is gone from every play. A hand-in with an open point is a save; `state.py` prints what is open |
| 8 | No play carries a check that decides | True | Plays 1 to 4 name one and hand over the folder it reads: it opens the solids and measures parts and gaps. It must refuse one planted fault before the first play starts (SERIES 7) |
| 9 | Four teams will write four kits | True | Plays 2, 3, 4 and 6 start from `kit-1` and not before. We did not write the kit beforehand: an untried kit is worse than a late one |
| 10 | The page rule is weaker in the plays | True | One rule everywhere: no page, film, picture or long solution until all kinds of the section stand in one STEP file with their gaps measured |
| 11 | Nobody can place the parts of another play | True | One frame, the engine's. `engine/places/<section>.csv`, one row a piece; 677 of 8,788 are there |
| 12 | A second kernel will be claimed and not used | True | CAD-AND-PICTURE 3.5 names the two candidates, truck and SolidCraft's own reader; one is pinned after it has read the hard shapes. Where it cannot read a file, the point says "not read" and not "agrees" |
| 13 | Play 1 opens with an act that cannot happen | True: the bush sits in the housing | The visitor empties the gap instead. Calculated: decrement +4.1 with liquid, -0.29 with nothing, a tenth of a second to the touch, shown a hundred times slower. Open: hot gas would fill the gap, and a first sum says it may hold the wheel (+1.35 to -0.12) |
| 14 | "Take it home" is promised and nobody told how | True | An archive beside the post, a table of parts in its first line, an address on the touched part. Measured: at most ten presses from the post to an open file |
| 15 | Ten signatures and 2126 are not part of finished | True | Points 21 to 25 |
| 16 | Four points can be met without an engine | True | Points 7, 9, 10 and 13 ask for the solids. Point 7 begins with an engine at 250 bar |
| 17 | A section play gets no list of its points | True | The list stands in section 6 |
| 18 | Sheets are counted, not read | True | A schema for `verdict.json`, sums repeated by program, all twenty deciding parts read by two readers from outside the team |
| 19 | Six sections get a sentence | True | A brief for nerves and coat with its own sums, and what torches, frame, methane preburner and valves owe: `engine/NERVES-AND-COAT.md`. Those sums overturned four sentences of ours |
| 20 | The forecaster is given the sealed addresses | True | It gets one sheet, `engine/forecaster.md`, and nothing else. A program searches its conversation after the lock |
| 21 | Copied rules that play 5 cannot obey | True | Plays 5, 6 and the 350 bar play have rules of their own |
| 22 | The low edge of the copper is quoted too kindly | True | See 4 above |
| 23 | Flat claims an expert will refuse | True, all four | The RD-270 ran before the demonstrator; one order is proved, others may exist; a ninth to a quarter of our pressure; what we searched for and did not find, with the date |
| 24 | Plays overwrite each other | True | One folder a play, a list of allowed paths, and the join refuses the rest |
| 25 | Most of the team is invisible, and one computer is not enough | True | Each brief says how many heavy builds may run at once; each agent leaves its decisions in a file; the hardest solids get a computer of their own |
| 26 | The picture test lets the maker choose | True | A program cuts from fixed cameras; the outsider holds the photographs; crops of the parent engine are mixed in |
| 27 | Play 4 asks for shop data | True | Struck. Centre line, radii, least wall, ovality and the verdict stay |
| 28 | Play 3 is not told which measurement | True | TM-105679, with the four roles. A column "Reserved by" in the register |
| 29 | Posts can lose their parents at launch | True | Full addresses in each task. The dead link of branch H is right now; all eleven post links answer |
| 30 | "Start today" is not true yet | True | SERIES 7 begins with what has to be there first |
| 31 | Two titles are middling | True, and the first one was false | Titles 1, 6, 7, 10, 13 and 14 are new |

## What we found while mending

- **250 bar did not hold when we first said so.** Thirteen changed sizes satisfied every row of the table. Then the slow programs ran on that engine too: with shorter blades the oxygen wheel rang under its 37 vanes and the methane wheel under 18 flames. Fifteen sizes hold it. The ladder now runs rotors, blades and the rules between rows on every step.
- **More pressure hardly adds thrust at the same flow.** 1,538 kN at sea level at 250 bar against 1,537. It makes the engine smaller, or at the same throat 9 percent stronger. No text of ours had said so.
- **The asker found a fault in its own foundation.** Asked for a mixture ratio of 3.3, it said that nine limits break 81 percent of the way there and one at the end. That cannot be. The search for the flame temperature swung to and fro at some mixture ratios, never settled, and handed on a wrong state in silence: a characteristic speed of 1,370 m/s at 3.356 where 1,866 is right. Mended in `thermo.py`; it now stops with an error when it does not settle. All 704 numbers at 230 bar and every rung of the pressure ladder were solved again and did not move. At 3.3 two limits break, both by a hair.
- 48 outer sleeves were counted twice: 8,788 pieces and not 8,831.
- The controller cannot lose its heat through its mounts; it would stand 212 K over its bracket. It cools through its painted faces.
- 20 mm of foam leaves frost on the oxygen duct, and the loom that crosses to the vehicle must give 34 mm and not 10.

## Refused

- The hooked sleeve (first reader, 1): cannot be assembled.
- The methane ring as a fault (first reader, 8): the ring was right, the program was wrong.
- Turning the copper row green by choosing a wall on paper (first reader, 4): that is the work, not a mend.
- 240 bar as the engine to draw now (first reader, 15): his figure of "all rows in range" came before the harder stud sum. At 240 the oxygen pump cover stands at 1.32 where 1.4 is asked, and both turbine wheels ring with a ring of flames.
