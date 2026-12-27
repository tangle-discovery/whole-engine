# Commission: the whole engine

To whoever leads the work, a person or an AI agent. Read this first and to the end. Then read [engine/THE-BAR.md](engine/THE-BAR.md), [engine/ARCHITECTURE.md](engine/ARCHITECTURE.md), and the brief of the section you lead.

Calculated, never built. Open literature only. No maker has seen or approved any of it.

## 1. What you build

**One complete full-flow staged-combustion rocket engine, liquid oxygen and liquid methane, as one parametric machine.** Not a stage, not a cooled wall, not a page about an engine. All of it: two turbopumps, two preburners, main injector, chamber, bell, valves, ducts, gimbal, sensors, looms, blankets, every stud and lock wire. 679 kinds of part, 8,788 pieces, 397 joints. 1,537 kN (`F_sl`) at sea level, 1,639 kN (`F_vac`) in vacuum, 230 bar (`pc`) in the chamber, 485 kg/s (`mdot`). And each part's program draws it a second time from the 250 bar table, where every limit of the table still holds.

- **Every kind is its own exact STEP solid**, one file, named with its number and its metal. It is drawn in its own frame; `engine/places/<section>.csv` puts every piece into the one frame of the engine. A stranger can take any one away, with its drawing, datums, fits, tolerances, mass, load calculation and a plain verdict on whether it can be made as drawn.
- **Every piece fits.** Each of the 397 joints has a row with fit, gap at rest, gap running and the sum that leads from one to the other, seal, fastener, heat, fluid on both sides. The solids are cold and at rest: the gap is measured on them and stands inside its limits at rest.
- **It comes apart and goes together.** 679 arrivals in 105 chapters on 17 benches and one stand. Each kind comes alone, along a way proved free on the solids in both directions, held by a named thing, located by a named joint, with room for the tool and the hand.
- **It carries its loads.** Cycle, flow, heat, stress, life and shaft dynamics are calculated on those same solids, by methods that were first tested on published measurements they had not seen.
- **One table drives it.** 352 master numbers, 340 that follow from them, 12 verdicts of slower programs. Change the chamber pressure and solids, sums, drawings, margins and picture change together, and what breaks turns red.

### What will make it astonishing

We found no open solid model of a running engine of this cycle with part files, fits, building order and sums on the same solids (searched on 26 December 2026). So each of these would be new:

1. **Reach into it and pull.** A visitor touches the turbine wheel in the standing engine. The parts in its way leave in true order, the wheel comes to the hand, and it can be turned, cut, measured and kept. Let go and the engine closes again.
2. **Fly through the fire.** The cursor steers a small observer from the tank flange through the inducer, the impeller, 60 burning swirl elements, between 29 blades and down one of 216 posts to the throat. What moves past is the solved flow, at its solved speed.
3. **Break it on purpose.** Take the liquid out of the silver bush behind the oxygen wheel. With its film the wheel stands still, log decrement +4.1. With nothing in the gap it is -0.29, and the wheel spirals out until it touches, in about a tenth of a second, shown a hundred times slower. That sum leaves the gap empty. Hot exhaust gas would fill it, and a first sum with the same program says that gas may hold the wheel too: +1.35 at the film's pressure drops, -0.12 at 5 and 2 bar. The first play has to settle which it is, and the machine says so. Widen a gap, starve an orifice, leave two nuts off. The answer is calculated and appears on the metal.
4. **Ask why not more.** Pull the chamber pressure up. Near 233 bar the studs of the oxygen pump cover leave their limit and light up. Let the engine change fifteen sizes, and it holds at 250; nineteen, and it holds at 260. Past 279 bar the oxygen turbine cannot drive its own pump, and no stud helps. The edge can be seen, and what would move it.
5. **Ask for the part.** "Can I make this?" brings the file, the drawing, the thinnest wall, the smallest radius, the face no probe can reach, and yes, no, or not until.
6. **Watch it grow from an empty stand** to 8,788 pieces, each by a way that is really free.
7. **Touch a size and follow it.** The visitor changes one number on one part and watches the consequence travel: which parts answer, which joint tightens, which limit breaks first and at what value, how likely that is, and what nobody has calculated yet. `python3 engine/ask.py pc=250` does this today in words, for the whole table.
8. **For the expert:** a rotor-dynamics engineer opens the shaft and finds station, stiffness, damping, tip force and log decrement, new and worn, by two programs. An injector engineer finds the post, its tone and both neighbours in the acoustic spectrum. A metallurgist finds the last pressure at which anybody burned that alloy. Each finds what we do not know, on the part, with the test that would settle it.

If a decision ever lies between a smaller thing done quietly and this, choose this.

## 2. The state you receive

The folder `engine/` is the machine as numbers. It passes its checks except for what `red.csv` and `check.py` name as owed, and it holds no solid. That is your job.

| File | What it settles |
|---|---|
| numbers.csv, red.csv | 704 numbers with range, kind, source, reader. `python3 build_numbers.py pc=250` says what moves. A row that fails today stands in red.csv with the play that owes the cure |
| parts.csv, joints.csv, order.csv, envelopes.csv, sections.csv | the register, the fits at rest and running, the chapters of the building order, the room and owner of each section |
| arrivals.csv, places/, proof/, written by lists.py and places.py | one arrival for each kind; where every piece stands; the lists that the prover reads. Open cells are yours to fill |
| state.py | counts what is really there, from the files: solids opened and measured, places, packs, and every open point by name |
| ask.py | one change or one part, and everything that follows from it |
| RULINGS.md, history/ | every contradiction between the section briefs, how it was settled, and the first draft for comparison |
| TURBOPUMPS, COMBUSTION-AND-HEAT, DUCTS-VALVES-STRUCTURE-METALS, NERVES-AND-COAT, CAD-AND-PICTURE, SIMULATION-AND-PROOF, each `.md` | the six briefs: decisions, sums, drawings, tests, traps |
| forecaster.md | the only sheet a blind forecaster sees |
| open.md | 23 unknowns, ranked by how far each could move the engine |
| check.py, verdicts.py, sweep.py, step_up.py, sister.py and the section programs | sixteen headlines by a second route, the twelve slow verdicts, the spread, the ladder of chamber pressures, a smaller sister, the sums of each brief |

Four checks are the pulse of the project. Run them after every return: `build_numbers.py --check`, `check.py`, `build_tables.py`, `state.py <section>`. None of them writes. The last two stay red until all solids stand in `engine/solids/`, have been opened by the prover, and have not changed since. Only the keeper runs `build_tables.py --write`.

**The cycle in one paragraph.** 381 kg/s of oxygen leave their pump at 561 bar (`p_O2`), burn with 4.57 kg/s (`m_x`) of methane and arrive at the turbine as 600 K (`T_opb`) oxygen-rich gas at 451 bar (`p_O5`). 106 kg/s of methane leave theirs at 689 bar (`p_F2`), run up the bell and the chamber, lose 138 bar (`dp_jacket`) there, burn with 22.6 kg/s (`m_y`) of oxygen and arrive at their turbine at 875 K (`T_fpb`) and 460 bar (`p_F7`). Both gases leave at 260 bar and meet for the first time at the face of the main injector. Shafts: 24.6 MW (`P_O`) at 22,000 rpm (`N_O`), 24.3 MW (`P_F`) at 32,000 rpm (`N_F`). Size walls and studs for the pressures that nine of ten engines stay under: 660 bar (`p_O2_90`) and 770 bar (`p_F2_90`).

## 3. The machine, section by section

Frame: origin at the centre of the injector face, +Z to the vehicle, +X to the oxygen turbopump, millimetres. The plane y = 0 holds all three axes and is the great cut.

**OTP, oxygen turbopump. The part that decides whether there is an engine.** Three-bladed inducer at suction specific speed 11.7 (`Omss_O`), limit 12. One shrouded impeller, 6 + 6 blades, 259 mm (`D2_O`), 298 m/s (`u2_O`), 15 diffuser vanes in one piece with the casing, because eleven would push a 12-bladed wheel sideways once a turn. The shaft grows one way, 71, 72, 73, 84 mm, flange 104, or its bearings cannot be put on. Face teeth at 30 degrees centre impeller, runner and wheel while bores grow by 70 um. The front ring is a bearing: 65 mm (`L_ring_O`) of hole pattern at 0.15 mm (`c_ring_O`) running and 0.30 mm (`c0_ring_O`) cold. A drawing that shows 0.15 at rest shows a pump that seizes. The hot wheel overhangs by 115 mm and whirls at a log decrement of -0.29 without the silver-lined bush behind it, 4.1 (`ld_O`) with it. The balance piston carries what is left of 863 kN (`Fax_p_O`) and rests at 0.36 (`x_bp_O`) of its range; the pocket behind its rim land stays under 2.5 mm deep. Wheel: 29 blades, leaned 1.5 mm so that the pull of rotation unbends the gas load, 426 MPa at the root against 641 MPa (`Sy_K500_hot`). Everything the hot gas touches is aged Monel K-500, nickel, silver or copper. Nothing that repeats 15.4 to 20.8 times a turn may stand near that wheel: its blades ring there. First solid: shaft with both bearing cartridges, bush and ring at true limits.

**FTP, methane turbopump. The part that decides the building order.** Two impellers of 226 mm (`D2_F`) at 378 m/s (`u2_F`) in titanium, always the inner member of a pilot, since cold and speed open them. The crossover carries the pump-end bearing between the two impellers and arrives as one unit over the bare shaft, so the casing needs no split. Two turbine stages, 43 vanes with 31 blades, 37 with 29. Its worn log decrement of 0.44 (`ld2_F`) is the smallest of the engine: if the bush damps less than theory says, shorten the overhang first. The thermal dam holds 680 K over 60 mm and starts its slope without a groove.

**OPB, oxygen-rich preburner.** 60 swirl elements in rings of 6, 8, 22 and 24 at a core mixture ratio of 31, and 24 plain dilution posts. A ring of 18 would strike the turbine blades in step. The overall ratio is 78 (`MR_opb`). Oxygen in excess burns whatever it meets, so mixing is the whole task: one blocked orifice is a streak that lights a vane. The dangerous fault is a half-blocked oxygen hole, so every orifice stands in the strainer's shadow. Studs M22; at M20 the cap opened at the 90 percent mark.

**FPB, methane-rich preburner.** 96 elements. The gas leaves about 80 K (`dT_fpb`) short of equilibrium, by NASA's tests at a ninth to a quarter of our pressure. Composition sets turbine work, soot and the hydrogen that every metal downstream breathes: 23 bar of it.

**INJ, main injector. The most difficult solid.** One body: fuel manifold, both hot inlets, dome walls, interpropellant plate and 216 posts, with no seal and no braze between two gases that burn on contact. Plate 34 mm (`t_ipp`), drawn for 90 bar (`dp_ipp_max`) between its sides, 540 K above and 821 K below. Posts bore 10.3 mm (`d_post_i`), outside 13.3 mm (`d_post_o`), sleeves ending 32 mm above the face so that gas reaches the middle of the field. Post tone at 3,904 Hz (`f_post`), too near the first radial of 4,352 Hz (`f_1R`) until the pads move 14 mm above the lip. Copper face plate, cooled in its own outlet bores and not on its back, held by 60 tie bolts (`n_tie`) in the lands between the flames; a nut on the post tip would not fit. The lips of the posts stand 3 mm (`L_recess`) behind the face. Twenty-four damper pockets at the rim. Every post root must be seen by an eye or a probe before the lid hides it.

**MCC, chamber.** GRCop-42 liner, 336 channels (`N_ch`), so that seven of them stand behind each outer element and one 7.5 degree sector describes the whole wall. At the throat, 221 mm (`D_t`): 99 MW/m2 (`q_t`) through 0.7 mm (`t_hw`) of copper into methane at 120 m/s (`v_ch`). Through that web the temperature falls 221 K (`dT_web`), from 780 K (`T_wg_t`) to 559 K (`T_wc_t`). A second published law of heat transfer puts the whole web 90 K higher. The wall yields on every flight. Life by the table 114 cycles (`N_liner`), 48 (`N_liner_3`) with a sharper strain peak, 38 if the second law is right as well; the need is 80. **As drawn, this wall does not pass. The chamber play owes the wall that does.** Quote the band, never the best figure. The worst web is not at the throat but 30 mm below it, where the channel has opened and the wall is still thin.

**NOZ, bell.** Area ratio 26 (`eps`), 480 channels, alloy 625 below the copper joint at area ratio 7. Channel 2.2 mm (`w_bell_max`) at its widest, wall 0.7 mm at the joint and 1.1 mm (`t_bell_lip`) at the lip: the first draft would have dished between its ribs at the first pressure. Contour by characteristics, thrust from integrated wall pressure within 1 percent of the balance.

**IGN, three torches. Hardware only:** body, plugs, leads, tubes, flanges, seals, fits. No operating value is given anywhere. The long tube of the main torch crosses the oxygen-rich dome and the methane-rich manifold; its two slip rings must keep their gap when both have grown.

**VLV, valves.** Two ball valves of 100 and 75 mm, two regulating sleeves. The shut oxygen ball is pushed with 502 kN: trunnions and bushes are the design, not the drive. No metal rubs on metal in oxygen. K-500 or silver at every contact.

**DCT, ducts. The part that made the parent engine jam.** Two inlet legs, turned inward, standing at (160, -460) and (-230, -460). Three gimbal joints each, 11.0 degrees (`ang_duct_O`) at worst against 14 drawn, with the engine at any corner of its 5 degree square. Two hot spools 140 mm long, from which the turbopumps hang. High-pressure lines wrapped 155 and 120 degrees round the preburners: the straight way would pull with 1,100 kN when the engine grows. Every line has clamps, bosses, drains, and a neighbour it does not touch at full tilt.

**GIM, thrust frame.** 1,639 kN through a ball of 124 mm. The cone sits on a lid that the gas pushes up with 2,547 kN (`Fs_cap`), so cone and lid are solved together. Two actuators, a lock that holds the side load, two sway struts, one shim that takes the tilt out of the thrust line.

**INS, nerves.** 94 sensors, each with boss, lead, clip and plug, and the list of 94 bosses goes to their owners before a casting is closed. Two looms that never share a clamp, a loop that gives 34 mm where they cross to the vehicle, 150 standoffs with screw, washer, nut and cushion. The controller's 60 W leave through its painted faces. A tooth of the harness is as real as a tooth of the shaft.

**TPS, coat.** Base shield of twelve petals that follows a lip swinging 302 mm, one hinge of each petal in a slot because it grows 2.7 mm; throat shield; blankets that open by their lacing, Monel foil and nothing that burns on the oxygen side; foam that keeps hands safe and still frosts. Every sheet has a foot, every blanket a seam.

**Between the sections.** Each cold-to-hot joint, each pair of metals, each way of growth is a row in joints.csv. The oxygen side moves out by 2.1 mm (`grow_O`), the methane side by 4.4 mm (`grow_F`). Nobody designs to a neighbour's solid. Everybody designs to the row.

## 4. How a part is drawn

- **A part is a function that reads the table.** `numbers.csv` in, one closed solid out. No literal for a shared size. Both sides of a joint call the same row. A size that belongs to one part alone gets a name, a mark and a reason.
- **Kernel:** build123d on OpenCascade, one Python file per section, one kit for frames, fillets, patterns, threads, beads, export. Sectors are built once and patterned. Fillets come last. The hard surfaces, blades, scrolls, crossover, channel wall, crossed manifolds, each have a recipe in CAD-AND-PICTURE 4.
- **One frame.** The engine's, as section 3 has it. A part is drawn along its own axis and placed by a row in `places/`. No section has a frame of its own.
- **A part is complete when it has:** its STEP file, read back by a second kernel with the same volume; its drawing with datums, limits, surface, holes, edge breaks, clamp faces, gap at rest and running; its calculation as `packs/<ID>/verdict.json` with the hash of the solid, load case, worst place, method, the symbols and values used, result, limit with source, margin, and the command that repeats it; its verdict. `state.py` refuses a pack whose solid has changed, whose numbers are not those of the table, whose reader is its writer, or whose words are another part's words. "No" is not the end of a part. Change it until it is yes, or show the sum that says it cannot be.
- **Bought parts are parts:** standard or maker's class, size, grade, a true solid, and the load they carry here.
- **A row may be one solid with another** (`one_solid_with`). Its file is cut out on a stated plane, its mass counted once.
- **It must look made.** Edge breaks, weld beads, tool marks, wire, washers, stud ends two threads proud, pen marks, scuffs, run colours placed by the calculated temperature. CAD-AND-PICTURE 9 lists what betrays a drawn engine, in the order in which the eye finds it.

## 5. What is calculated on those solids

Eight solutions carry the engine. The rest are hand sums that anyone can repeat.

1. **Pump passages, inducer to volute,** steady, three grids, five flows. Settles the two efficiencies that move the pump pressures by a hundred bar.
2. **Side rooms and rings,** six gaps. Settles axial balance, leak, stiffness, damping.
3. **Both turbines,** mixing plane, five points, with tip gaps, holes and the 100 K streak.
4. **One wall sector of 7.5 degrees,** gas, copper, methane, rough channels, all in one, from face to joint, then the strain loop over 30 cycles.
5. **One injector element and the fuel manifold,** real geometry; the spread between 216 posts within 3 percent.
6. **Oxygen-rich preburner with one fault planted,** temperature at every vane.
7. **Stress and life of the twenty deciding parts:** wheels, impellers, shafts, plate with posts, liner, scrolls, cap, cone, ball, bellows, main flanges with their studs.
8. **Both rotors** with mass and stiffness from the solids, coefficients from 2, new and worn, by two programs.

Every method first meets a published measurement it has not seen. SIMULATION-AND-PROOF 7 lists seventeen, unopened, each with the play that may open it. Four separate agents: a keeper who opens reports, a forecaster who never does and gets nothing but `forecaster.md` filled in, one who posts the forecast before the opening, one who scores. Misses are printed first, the largest at the top. A method that failed its gate may still be used, with its miss as its error band.

## 6. How the work is cut

**One keeper of sizes and joints.** Holds the tables, answers every request the same quarter hour, runs the four checks after each return, publishes the red list. Nobody else edits a table. This is the most important seat. In the first draft five agents worked at once on copies, and the result contradicted itself in the seventeen places that RULINGS.md lists; a second review found forty-nine more points.

**If your play builds the whole engine,** the brief that sent you here and [engine/HOURS.md](engine/HOURS.md) set seats and clock, and they win over this section. **If it holds one section,** the brief names it, and [SERIES.md](SERIES.md) says how the rest is built. Run each part's program with both tables, 230 and 250 bar, and hand in both solids. Then these points of section 7 are yours, for your own parts: 1, 2, 3, 5, 6, 8, 9, 14, 15, 17, 19, 20; 13 as well for a pump; 11 for the solutions your brief names. Points 4, 7, 10, 12, 16 and 18 and 21 to 25 belong to the whole engine, and you leave nothing that would block them. The tables in the folder are frozen while the sections grow side by side. Your keeper holds a local copy, passes it to the programs with `TABLE=`, and writes each wanted change of a master as one row in `engine/requests/`: symbol, from, to, sum, what turns red without it. Write only your own files: `engine/cad/<section>.py`, `engine/solids/<ID>.step`, `engine/packs/<ID>/`, `engine/places/<SEC>.csv`, `engine/proof/<SEC>/`, `engine/sections/<SEC>/` for reports, results, `ROUNDS.md`, `NEXT.md` and `handoff.json`, your rows of `engine/arrivals.csv`, `engine/requests/<section>.csv`; play 1 also `engine/cad/kit.py`, play 4 also `engine/cad/route.csv`. The join refuses any other changed file. A neighbour is a joint row and a room in envelopes.csv, never a picture of his part. Since every solid is a function of the table, the play that joins the sections can rule on all requests and rebuild. Leave `handoff.json`: start state, hashes, exit codes of the checks, requests, open points as `state.py` prints them.

**Section owners, all at once, each with one module and one row of sections.csv:** oxygen turbopump; methane turbopump; the two preburners with igniters; main injector; chamber; bell; ducts; valves; thrust frame; nerves and coat. An owner makes the solids, rows, sheets, sums and steps of the section, and owns its faults until they are closed.

**Beside the owners, from the first hour:**

| Seat | Duty |
|---|---|
| Integrator | joins every return, runs `clash` and the nine fluid bodies, walks the engine with a spanner. Draws nothing |
| Fitter | designs no part; fills way, length, tool and holding for each arrival, proves each with `bench.py` both ways, plants faults |
| Metallurgist | the metals table; every face in hot oxygen, hydrogen, rubbing contact; one veto |
| Physicist | the eight solutions, their grids, their bands; nothing leaves without a second route |
| Keeper of the sealed reports, forecaster, poster, scorer | four agents, never one |
| Picture-maker | photographs of real engines beside every render, from the first joined section on |
| Sceptic | designed nothing; tries to break one claim an hour; writes faults with part, sum and size |
| Outsider | knows nothing; says in three sentences what looks false; new one each time |

**Order inside any play.** First ten touching parts through every check, before anything else is widened. Then all kinds of the section as true-size bodies with true fits. Then features, sheets, sums. **No page, film, picture or long solution until all kinds of the section stand in one STEP file with their gaps measured.** Until then look at the solids in a plain viewer. Whatever starts earlier is made twice.

**The first good result is a start.** Open every returned solid yourself. Name the largest gap: what was not tested, not measured, not shown, what a visitor would still ask. Send it back while the agent still works, because a finished agent takes its memory along. Agents hand in versions and stay until they are released. Log each round in `ROUNDS.md`: asked, changed, could an outsider tell. While money and time remain, a green section goes to its next gap.

**When a play ends.** A hand-in with an open point is a save, not an end. For each open point name the part id, the last two attempts with their files, and the next one, and start it now. A play stops when every point is green, or when 90 percent of what it was given is spent. `python3 state.py <SEC> --hours <used> --usd <used>` prints the open points; its last page goes into every hand-in.

**Share the computer.** Heavy solids first, at most two CAD builds at once on one computer, one render and one page build. Every agent writes its decisions, failures and open points into its section's folder before it ends. The hardest solids and the longest solution get a computer of their own where there is one.

**Every agent of the team gets, in its first message:** where the folder and the prover `bench.py` lie, its section brief, its rows, its module, the check it must turn green, and who holds the tables. An agent without its files works blind.

## 7. Finished

Each point is decided by a program, or by a reader who made none of it. An open point is written "not yet", never talked round.

| # | Finished means | Decided by |
|---|---|---|
| 1 | 679 of 679 kinds have a solid that the prover opened and that has not changed since; `build_tables.py` and `state.py` return 0 | program |
| 2 | Every solid is one closed valid body; read back by a second kernel, the one pinned in CAD-AND-PICTURE 3.5 and not another program on OpenCascade, its volume agrees within 0.1 percent; where that kernel cannot read a file, the point says "not read"; name, number and metal survive | program |
| 3 | For every real pair of all 397 rows, 1,058 pairs today, the measured gap lies inside its limits at rest; the sum from rest to running stands beside it; no other two parts come nearer than 0.3 mm | program |
| 4 | The empty spaces form nine fluid bodies, and no leak path joins oxygen and methane | program |
| 5 | `bench.py prove` accepts each of the 679 arrivals, in and out, with tools; nothing listed as unjudged without a name beside it; kinds that come together are bought units or one welded body | program |
| 6 | 60 of 60 planted faults are refused; they were planted by someone who wrote no check | program, sceptic |
| 7 | On a clean computer one command rebuilds solids, sheets, sums and page from another table: first `sisters/250bar/`, which every section has already built part by part, then two masters that a stranger chooses, one of which must change the size of a casting. Points 1 to 5 hold on the rebuilt engine, or the program names what breaks and an owner cures it | outsider, program |
| 8 | 393 made kinds have sheet, calculation and verdict; 286 bought kinds have standard, grade and load. The program repeats every calculation and compares every size on a sheet with its solid. No part says "no" without the change that was tried | program; two readers who made none of it read all twenty deciding parts and twenty more drawn by lot |
| 9 | The engine is weighed from its solids, with centre of mass and inertia; those figures replace the targets in the table, and gimbal push, actuators and mounts are solved again with them. Within 5 percent of 2,232 kg (`kg_all`), or the difference is explained part by part | program |
| 10 | Balance closed with the efficiencies, leaks and pressure drops that point 11 found on the solids, not with those assumed today; by two routes that share no equation: power within 0.1 percent, energy within 0.2 | program |
| 11 | The eight solutions of section 5 exist on the solids by hash, on three grids, with the difference between the two finest printed | program, physicist of another play |
| 12 | Four blind forecasts or more, public before the opening; every miss shown | the site's clock, scorer |
| 13 | Log decrement of both shafts at least 0.2 new and 0.1 with every gap doubled, by two programs, with mass and stiffness from the solids and ring coefficients from a method that met a published seal unseen; at half and full pressure, at 0.8 to 1.05 of speed; no ring, bush or stop touches under 27 and 9.4 kN of side load | program |
| 14 | Copper life at least 80 cycles at the low edge of its band, or the wall is changed | program |
| 15 | Every kind can be touched in the machine and gives five answers: what it is, its size, what it carries, how it comes out, take it. From the post, a part drawn by lot is reached, and its STEP file opened, in at most ten presses | program over all 679, outsider |
| 16 | No more than twelve words stand on the machine at rest. Thirty frames a second on a middling phone | program |
| 17 | An outsider sorts twenty crops, ten photographs and ten of ours, and gets fewer than fourteen right; three outsiders, new crops each. A program cuts our crops from cameras fixed beforehand and brings all twenty to one size, blur and light; the outsider holds the photographs; five crops of the parent engine are mixed in, and if those pass too, the test was too easy | program, outsiders |
| 18 | Someone with only the public address makes a different part or a sister engine that passes, in half an hour | outsider |
| 19 | No private path, no key, nothing on fuelling, lighting, starting, stopping or processing | program, sceptic |
| 20 | Each remaining unknown stands on its part with the test that would settle it | sceptic |
| 21 | The ten readers of section 8 have each signed, or refused with part, sum and size and seen the part changed. Each is a model of another family than the builders, and is given files, not summaries | ten readers |
| 22 | `engine/margins.csv`: for every margin of the table the chance that it is below its limit, from 1,000 numbered engines whose sizes are drawn from the limits of joints.csv and the scatter of the metals | program |
| 23 | `engine/edge.csv`: the surface of all solutions over chamber pressure, mixture ratio and both gas temperatures, with its edge and the row that breaks first at each point | program |
| 24 | `engine/tests.csv`: for each of the 23 unknowns the cheapest test that settles it, drawn, with the numbers that would change if it came out badly | program for presence, sceptic |
| 25 | `ask.py` answers 50 changes chosen by outsiders. Each answer equals a full rebuild, and no row that moved was left unsaid | outsider, program |

## 8. The ten who must sign

Ten readers, played by ten AI agents who made none of it, each with the published literature of one office. The offices named below say which literature. **Nobody who works there has seen this engine, and nothing may suggest that they have.**

1. **Rotor dynamics, Turbomachinery Laboratory, Texas A&M,** where the hole-pattern seals were measured. Refuses over a critical speed quoted without damping, a seal without swirl, a gap without its temperature.
2. **Pump hydraulics, in the line of Brennen at Caltech and of NASA SP-8052 and SP-8109.** Refuses over an inducer without its suction margin, equal forces on both sides of an impeller, a volute tongue nobody thought about.
3. **Turbine design, the office that wrote SP-8110.** Refuses over a blade without bending from the gas, a root fillet that is only a picture, a wheel burst margin on mean stress alone.
4. **Combustion stability, Purdue and Georgia Tech.** Refuses over the word stable. Accepts a tone, a damping, a band and what was not calculated.
5. **Cooled walls, NASA Marshall and Glenn, the people of GRCop.** Refuses over a coolant heated without its pressure loss, a smooth printed channel, a life quoted without its strain peak.
6. **Oxygen compatibility, NASA White Sands and ASTM committee G04.** Refuses over one unnamed metal in the hot oxygen, a rub without a material pair, a burn test quoted beyond its pressure.
7. **Structures and fasteners, the owner of NASA-STD-5012 and 5020.** Refuses over torque without scatter, a flange that opens as it rolls, a weld that cannot be inspected.
8. **The integrated powerhead demonstrator team, Air Force Research Laboratory and NASA.** The best documented public full-flow test hardware; the Soviet RD-270 ran before it. Refuses over a balance that hides leakage, two hot turbines that need the same instant of care, a joint between two propellants.
9. **The shop: a lead inspector with forty years at the plate and the probe.** Refuses over a fit without a temperature, a face no spanner reaches, a stack without a shim, "printed" as an answer.
10. **Credibility of models, the reviewer under NASA-STD-7009.** Refuses over a forecast with no lock, a single grid, a coloured field without its error.

Any refusal becomes a request with part, sum and size. The engine changes. The words do not.

**And one from 2126.** She has solved ten billion engines and finds ours charming. She does not ask whether the picture is good. She asks: *Which experiment would teach you most, and did you draw it? Where is the boundary of all engines of this cycle, not only yours? Given the scatter of real castings and real balls, which of a thousand builds fails first, and at which part? Could your file rebuild itself if one assumption were wrong?* So the machine carries four things: a probability on every margin, the surface of all solutions with its edge, the single cheapest test for each unknown, and every number that would change if that test came out badly. Points 22 to 25 count them.

**Her own machine would answer before it is asked.** It holds, for every part, size, joint, step and assumption, what follows if that one thing were different, and it has asked itself all of these questions already. That can be begun now. `engine/ask.py` takes any master and any new value and returns every row that moves, the first limit to break and at which value, the joints, parts and steps it touches, and by name what it could not answer. `--all` puts its own 704 questions and ranks the surprises: a limit that breaks in a section that never reads the number that was changed. Play 6 of [SERIES.md](SERIES.md) builds it out, first on the table, then on the solids, then on a thousand numbered engines, and at last by taking away one assumption after another and seeing what still stands. Work towards her, not towards the ten.

## 9. What went wrong before, and what stops it here

| Trap | What closes it |
|---|---|
| Work that stops at the first complete version | The rule on when a play ends, section 6, and the list that `state.py` prints |
| A check was green over empty files: 679 of them passed for solids | `state.py` opens each file and accepts only what the prover measured |
| A prover that lies there and is never run | Points 5 and 6. First run in the first hour, on two parts |
| Agents without their files | The first message of section 6, with full paths |
| A shape without a STEP file, or solids that nobody proved | First solid through T1 to T3 within thirty minutes. Count solids that passed, not agents |
| Many agents and no part | Before asking an agent, name the part id that will exist afterwards |
| A wheel calculated too weak was published unchanged | Section 4: no is not the end of a part |
| Pipe joints looked melted | One owner for joints; a picture at 20 mm beside a photograph after every join |
| A lead that waits | A program does the waiting. The lead opens solids |
| A forecast published after the report was opened | Publish the lock as a version at once, with its time, and go on working |
| The same size typed five times | One table, one keeper |
| Text that grows while the machine stands still | Twelve words. Answers appear on a touch and go again |
| Requirements that get softer on the way down | Hand on this file, not your summary of it |

**Alarms the lead sets for itself:** no new passed solid in 30 minutes; a named fault older than 20 minutes with its part unchanged; a check not run for 60; nobody assigned to an open point; a hand-in with an open point.

## 10. Settled, and open

**Settled, not to be reopened without a new sum:** the cycle and its stations; both speeds; upright shafts, pump down; one-way shafts; bush at the hot end; one-piece injector body; 336 and 480 channels; the inward inlet legs; bolted modules, though they cost mass; K-500 in hot oxygen; no seal anywhere between oxygen and methane. [RULINGS.md](engine/RULINGS.md) has the reasons.

**Open, in the order of what each can move** ([open.md](engine/open.md)): K-500 in oxygen-rich gas above 242 bar, where public rubbing tests end; whether a K-500 body with 216 posts can be made whole and inspected; whether it tolerates hydrogen at 821 K; how long the copper lives; what the rings and bushes really damp; the efficiencies of four machines. No model settles the first three. Say so on the part, and design what a test would look like.

**Can the chamber pressure go up? Yes.** 230 bar is where we draw first, not where the cycle ends. As drawn, the studs of the oxygen pump cover reach their limit near 233 bar. `step_up.py` changes fifteen sizes, and at 250 bar every row of the table holds, both rotors and all blade tones with it: pumps at 658 and 770 bar, copper at 673 K, 81 cycles even at the low edge, half a percent of impulse given to film. With nineteen it holds at 260. These sizes are found, not proved: the methane wheels at 905 K owe a creep sum, and nobody has shown a copper web of 0.6 mm in print. Past 279 the balance itself ends at these efficiencies and gas temperatures; five points on all four machines, with 700 and 950 K gas, close it at 300 with pumps at 704 and 853 bar. What it buys: at the same flow a smaller engine, throat 212 mm instead of 221; at the same throat 9 percent more thrust, 1,672 kN at sea level instead of 1,537, once seven more sizes are found. So the engine gets two tables from the first day: `numbers.csv` at 230 bar and `sisters/250bar/numbers.csv`. Each part is one program, and it runs with both. The briefs and sums of today are written at 230; the 250 bar engine grows beside it, part by part, and [SERIES.md](SERIES.md) has a branch that goes for 350.

## 11. The limits

Pressures, sizes, temperatures, alloys, conditions, shapes, fits, tolerances, theory and verdicts on makeability belong in, at the depth of open literature.

These stay out: how a real engine is fuelled, lit, started, throttled, stopped or operated; any sequence; process settings and recipes; machine programs and shop packs for rocket parts; anything meant for a weapon. A question that leads there gets one sentence: this machine does not answer that.

Public sources only, linked with page. Every number marked published, calculated or assumed. No maker's marks, no hint of approval. Say once, where the engine is shown: calculated, never built. A wrong answer costs more than an open one. Strangers will ask questions that the builders have not seen; nobody goes looking for them beforehand.
