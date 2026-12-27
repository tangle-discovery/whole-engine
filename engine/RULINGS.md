# Rulings on the first draft

Five specialists, all of them AI agents, worked on one draft of this engine and disagreed with it, and with each other, in the places below. The editor ruled on 26 December 2026. A ruling changes the shared tables; the first tables stay in [history/](history/) so that anybody can run a program on both. 64 master numbers changed and 25 rows are new.

How a ruling was made: the sum was run again on the changed table, by the second route where one exists. The better sum won, not the louder brief. Where neither could be shown better, the safer size was taken and the question went to [open.md](open.md).

## Where the briefs contradicted each other

| Question | The sides | Ruling | Reason |
|---|---|---|---|
| Stiffness of the damper rings | the first draft 202 and 142 MN/m; the turbopump brief 109 and 74 with a rough bore and 55 mm of land; the simulation brief 142 and 100 by plain theory | 109 and 76, coefficient 0.060. The second review made the oxygen ring longer, and it stands at 93 today | The rough-bore method met four published seals within 16 percent. The plain theory describes a smooth ring. The softer figure is also the careful one |
| What passes a rotor | margin of the undamped second critical, or log decrement | log decrement at full speed, at least 0.2, and 0.1 with every running gap doubled by wear | The damping of ring and bush is above critical, so an undamped critical says where a mode lies and not whether it dies. Both rotors failed without the hot-end bush (-0.28 and -0.37) and pass with it |
| Where the inlet legs stand | straight behind the pumps; at y -480; at (160, -460) and (-230, -460) | the last | 37 degrees in one joint against 11.0 and 11.8, limit 14, by the exact motion of three pieces, solved by two programs |
| Where the controller box goes | (0, -400); (-35, -255) | (-110, -248) | The inlet legs now stand at the first place; the second touched the oxygen leg by a few millimetres |
| Seat of the turbine-end bearings | same size as the pump end, or larger | 71 and 73 mm; 50 and 53 mm | A ring cannot pass a larger journal. Diameters now grow one way from the pump to the wheel |
| Fuel post bore | 9.48 mm from a loss-free formula; 10.33 mm with swirler and inlet nipple | flow coefficient 0.716, which gives 10.3 mm | A swirler costs flow. The formula also used the density of the dome where the jet's belongs; the coefficient carries both |
| Film along the wall | two steps; a law | the entrainment law in `cooling.py` | The step made a false kink of 8 MW/m2 |
| Channels | 300 of 8 mm; 336 of 7 mm | 336 | 55 K less on the methane side for 4 bar, and seven channels stand behind every outer element, so one 7.5 degree sector describes the whole wall |
| Interpropellant plate | 22 mm; 34 mm | 34 mm, drawn for 90 bar between its two sides | At 22 mm it holds 40 bar, and nobody can promise that the two manifolds stay so close |
| Film slot ring in the barrel | keep; feed; strike | struck, with its joint | No flow was booked for it. A slot without flow is a hot lip |
| Hot wall coating | keep a row; strike | struck | A row with no part is not a part. Bare copper is the choice and stands in the liner's row |
| Metal of the dilution posts and of the oxygen dome ring | two overlays, two wordings | Monel K-500, solution treated and aged | The metals section owns the wording |
| Studs of the oxygen-rich preburner and its cap | 24 M20 | 24 M22, cap on a circle of 330 mm | At the 90 percent pressure M20 held 1.36 and 1.20 times the pull; the rule asks 1.4 |
| Mass | 1,780 kg; 873 kg for five groups alone, not 527 | 2,232 kg, thrust over weight 70 at sea level | Sum of parts by three leads. The first figure was a hope |
| Clamps | 210 clamps on 120 feet | 90 feet carry two lines, 30 carry one | Only this closes the count |
| Sensors | 78; 94 | 94 | The rows add up to 94 |
| Parts that are one solid with another | counted twice in mass and clashes | column `one_solid_with` in parts.csv, 18 kinds | Each still has its own file, cut out on a stated plane |

## What nobody could settle, and what we did meanwhile

- **Copper life.** After the second review: 114 cycles by the table, 87 with the full heat of Bartz, 48 with a strain concentration of 3, 38 when the second heat law is right as well. The need is 80. Quote the band.
- **Hydrogen and Monel K-500** in the injector body. The metal stays; [open.md](open.md) 22 has the question and the runner-up.
- **The worn methane rotor** passes by little. A shorter overhang is the first thing to try if the bush damps less than theory says.
- **The pocket of the balance piston** must stay under 2.5 mm deep. The field calculation of both side rooms decides.

# Rulings after the second review

Two more readers, both AI agents, went through the whole folder on 26 December 2026, before the first solid. No engineer has read it. One agent took the parts of ten kinds of engineer and refused to sign. The other took the part of the leader who has to work from it, and said: not ready to start. Forty-nine points. Each was checked by a sum of our own before anything changed; [../ANSWERS.md](../ANSWERS.md) goes through them one by one. The table before this round is [history/numbers-before-second-review.csv](history/numbers-before-second-review.csv).

| Question | What was wrong | Ruling | Reason |
|---|---|---|---|
| How the face plate is held | a nut on the tip of the post: no room beside a flame gap of 0.94 mm, and no way in | 60 tie bolts M6 in the lands between the flames, blind into bosses under the plate | A hook on the sleeve was tried on paper first: a sleeve brazed at one end cannot be turned home on 216 posts at once |
| The lid of the oxygen dome | the distributor plate and the outer posts could not pass through the hole; the seat stood over the roof of the oxygen inlet, so its studs ended in gas | opening 346 mm, studs on a circle of 404, seat raised to 315 mm | A ruler on the drawing, and then a floor under each hole as a row of the table (`floor_cap`) |
| Where the copper is hottest | life was summed with the heat of one height and the strain of another | the throat has rows of its own (`T_wg_t`, `T_wc_t`, `T_F_t`), and life is summed there with one height's heat, metal and methane | the hottest copper lies 6 mm above the throat (`z_wg`), the worst bending of the web 30 mm below it; each is now named by its place |
| Whether the copper lives | 71 to 167 cycles were quoted side by side | the low edge counts: 48 cycles (`N_liner_3`) against 80 asked. **Red, and it stays red** until the chamber play has changed the wall | Three walls that might do it stand in COMBUSTION-AND-HEAT 7.5. We did not pick one by lowering the mark |
| Heat into the methane | one published law | a second one beside it puts the copper 90 K hotter on the methane side of the throat. Both are quoted | [Taylor 1968](https://ntrs.nasa.gov/citations/19680004771). Only a measured channel can choose |
| Damper ring of the oxygen shaft | under 27 and 8 kN of side load it moved 129 um in a gap of 120 | 65 mm long instead of 55; it moves 89 | turbopumps.py T8. The rows `cl_ring_O` and `cl_ring_F` now watch it |
| Pump covers | checked at the mean pressure | 22 studs M27, 20 studs M27 at the pressure nine of ten engines stay under | M24 held 1.34 where 1.4 is asked |
| Tie bolts of both shafts | M26 and M16 | M28 x 1.5 and M20 x 1.5 | The smaller one held 1.03 times the force that opens its teeth |
| Flames and blades | rings of 18 flames under a wheel whose blades ring at 18.06 times a turn | rings of 6, 8, 22 and 24 | A row of the table (`npt_bl_O`) and a rule in build_tables.py |
| What 250 bar needs | thirteen changed sizes were said to hold it | fifteen. The two new ones are 41 vanes before the oxygen wheel and longer methane blades | No single row had shown it: with shorter blades the oxygen wheel rang at 33.5 times a turn under 37 vanes, the first methane wheel at 19.7 under 18 flames. `step_up.py` now runs rotors, blade tones and the rules between rows on every rung |
| How the controller cools, how much a loom gives, whether foam stops frost, how a petal grows | conduction; 10 mm; yes; not at all | painted faces; 34 mm at the crossing to the vehicle; no; one hinge in a slot | small_sums.py N1 to N5, [NERVES-AND-COAT.md](NERVES-AND-COAT.md) 1 |
| Flame temperature at mixture ratios between 3.3 and 3.45 | a search that used the frozen heat for its steps; at 3.356 it swung and returned 3,614 K and a characteristic speed of 1,370 m/s without a word | the slope of the last two points; an error when it does not settle; 3,705 K and 1,866 m/s | Found because `ask.py` called an engine red halfway and green at the end. 230 bar and the ladder did not move |
| Results written as checks | twelve results of slow programs stood in the table as typed numbers | role `verdict`; `verdicts.py` runs the programs and compares | A typed result ages without a sound |
| What "covered by a solid" means | the check looked for a file name; 679 empty files made it green | `state.py` opens the prover's report and compares the hash of each file | We planted five kinds of false file. All refused |
| What a joint row means | gap cold and gap running stood without the sum between them | columns for the limits at rest and the growth; nine rows still say OPEN | Solids are drawn at rest |
| The order | 105 steps, many with a dozen kinds in one | 679 arrivals, one kind at a time, in 105 chapters | The prover can only judge one thing moving |

What the review found and nobody had asked: 48 outer sleeves were counted twice in the register, so there are 8,788 pieces and not 8,831 (the split of two gas blocks in the valves is counted in as well).

## The masters that moved in this round

| Symbol | Before | Now | Why |
|---|---|---|---|
| `k90_O` | new | 1.177  | sweep.py mc 120: all assumptions drawn at once, 660 bar beside 561; 3 of 120 draws found no solution |
| `k90_F` | new | 1.118  | sweep.py mc 120: 770 bar beside 689 |
| `z_dome_top` | 285 | 315 mm | Choice; raised from 285 so that the seat of the lid stands 42 mm above the roof of the oxygen inlet and its studs find metal |
| `t_lid` | new | 65 mm | Bending s_lid; the plug reaches 25 mm into the dome |
| `t_rim` | new | 40 mm | Choice; M20 studs |
| `L_recess` | 6 | 3 mm | 0.3 of the bore: seven of the ten cooled millimetres of the plate bore then lie beside a full annulus. At 6 mm only four did (COMBUSTION 5.6) |
| `t_lip` | new | 0.8 mm | COMBUSTION 5.2: too thick, and a hot wake sits on it; too thin, and it burns |
| `L_taper` | new | 4 mm | The bore of the plate closes beside it, so the annulus keeps its area; ends at the lip plane |
| `h_bore` | new | 9.4e+04 W/(m2 K) | Turbulent annulus, 13,150 kg/m2s through a gap of 1 mm (COMBUSTION 5.6) |
| `q_face` | new | 10 MW/m2 | 5 to 10 is a fair range for a gas-gas face, 20 a bad one; no measurement with hot methane-rich backing gas was found |
| `n_tie` | new | 60  | They replace 60 nuts on the post tips: the tip leaves the plate bore no room for a nut (COMBUSTION 5.6) |
| `db_tie` | new | 6 mm | Choice |
| `d_tie` | new | 7 mm | Choice: its own tone must clear the shedding of the cross flow |
| `z_man_o` | new | 32 mm | Outside a radius of 205 mm the floor rises, so that the studs of the chamber flange find metal |
| `h_slot_O` | new | 85 mm | Leaves metal above it for the studs of the lid |
| `L_ring_O` | 55 | 65 mm | Under both side loads together the ring moves 89 um in a running gap of at least 120. At 55 mm it moved 129 and touched (TURBOPUMPS 6.4) |
| `Ck_ring` | 0.06 | 0.043  | Bulk-flow solution for a rough bore of 65 mm, pattern 60 um, 92 MN/m (turbopumps.py T6), a method that meets four published seals of https://ntrs.nasa.gov/citations/19850018583 within 16 %. With 55 mm the same sum gave 109 MN/m and 0.060: the mass of liquid in a longer ring takes stiffness away. That report gives 0.09 to 0.24 for shorter rings |
| `d_bore_O` | 28 | 30 mm | Tie bolt M28 x 1.5; the middle of a round bar carries almost no torque (TURBOPUMPS 5) |
| `d_tb_O` | new | 28 mm | K-500, drawn to 0.65 of 641 MPa |
| `z_ind_O_LE` | -245 | -250 mm | Choice; 5 mm further out since the damper ring grew to 65 mm |
| `z_ind_O_TE` | -175 | -180 mm | Choice; clear of the damper ring, which begins at -178 |
| `cmin_ring_O` | new | 0.12 mm | J-A11 |
| `cmin_brg_O` | new | 0.08 mm | J-A10; 0.06 was used up |
| `d_bore_F` | 16 | 22 mm | Tie bolt M20 x 1.5. M16 held 1.03 times the parting force of the teeth (TURBOPUMPS 5) |
| `d_tb_F` | new | 20 mm | Aged 718, drawn to 0.65 of 1,000 MPa |
| `cmin_ring_F` | new | 0.1 mm | J-F12 |
| `z_ECU` | 420 | 460 mm | Choice: ducts and electronics on -Y, valves and steering on +Y; checked free of clash in envelopes.csv |
| `nb_pO` | 24 | 22  | Pitch of two diameters for a socket |
| `db_pO` | 24 | 27 mm | Checked at the pressure that nine of ten engines stay under, with every loss counted: M24 held 1.34 (DUCTS 6) |
| `bc_pO` | 384 | 392 mm | Choice |
| `nb_pF` | 22 | 20  | as nb_pO |
| `db_pF` | 24 | 27 mm | As db_pO |
| `bc_pF` | 346 | 352 mm | Choice |
| `Ds_cap` | 330 | 358 mm | Outside the opening of the dome: the distributor plate of 340 mm and the outer posts at 342 pass through it |
| `bc_cap` | 392 | 404 mm | Room for the seal and its leak groove inside the studs |

## Who may change a number from here

One keeper holds numbers.csv, joints.csv, parts.csv and order.csv. A section lead sends a request with the sum. The keeper changes the table, runs `build_numbers.py`, `check.py` and `build_tables.py`, writes the reason into the source column and answers with what moved. No section edits a master itself, and no solid carries its own copy.

## The numbers, one by one

Made by a program from the first draft and the table of today. "New" stands where the first draft had no such row or had it as a formula that a ruling replaced.

| Symbol | First draft | Now | Why |
|---|---|---|---|
| `dp_duct_O` | 0.015 | 0.027  | 1.6 velocity heads: neck, bend, dump into the dome (DUCTS 3.1) |
| `dp_duct_F` | 0.02 | 0.028  | As dp_duct_O |
| `f_mech` | 0.01 | 0.015  | Ring 290 kW, bush 19, bearings 38 on the oxygen side (TURBOPUMPS 6.3) |
| `t_ipp` | 22 | 34 mm | Carries 95 bar from one side; 22 mm carried 40 (COMBUSTION 5.5). Written limit on the difference: dp_ipp_max |
| `N_ch` | 300 | 336  | COMBUSTION 7.4: with 0.92 mm ribs and 7 mm depth the methane side of the copper runs 55 K cooler for 4 bar more |
| `w_rib_min` | 1.05 | 0.92 mm | COMBUSTION 7.4; constant rib, wedge-shaped channel, as a printed liner allows |
| `h_ch_t` | 8 | 7 mm | COMBUSTION 7.4 |
| `t_jk_top` | 18 | 21 mm | 18 mm passes its limit at the 90 % mark of the pump pressure (COMBUSTION 7.4) |
| `t_hw_bell` | 0.8 | 0.7 mm | The bell is hottest there and the span is held to 2.2 mm (COMBUSTION 8.4) |
| `w_bell_max` | 3 | 2.2 mm | A web of 0.8 mm over 3.0 mm bends at 450 MPa and dishes on the first pressure; 2.2 mm brings it to 290 at the joint and 130 at the lip (COMBUSTION 8.4) |
| `h_bell_top` | 4 | 5.0 mm | COMBUSTION 8.4 |
| `h_bell_bot` | 3.5 | 5.4 mm | COMBUSTION 8.4 |
| `Cd_ox` | 0.85 | 0.716  | Swirler and inlet restrictor in series, density of the dome (COMBUSTION 5.2) |
| `dp_in_O` | 0.4 | 0.46 bar | 1.37 velocity heads: friction, two elbows, three joints, strainer (DUCTS 3.2) |
| `n_dif_O` | 11 | 15  | A side force turns round when k times the vane count equals n times the 12 blades plus or minus 1; 11 and 13 do that, 15 does not (TURBOPUMPS 3.3) |
| `L_ring_O` | 40 | 55 mm | The side load of a cavitating inducer alone would close the 40 mm ring; 55 mm leaves 19 um (TURBOPUMPS 6.4) |
| `Ck_ring` | 0.13 | 0.06  | Bulk-flow solution for a rough bore of 55 mm, 109 MN/m (turbopumps.py T7), a method that meets four published seals of https://ntrs.nasa.gov/citations/19850018583 within 16 %. That report gives 0.09 to 0.24 for shorter rings |
| `k_sup_O` | 80 | 40 MN/m | Soft on purpose: halves the ball load; the damper ring and bush do the work (TURBOPUMPS 6.4) |
| `d_shaft_O` | 70 | 72 mm | Between the two bearing seats of 71 and 73 mm (TURBOPUMPS 5) |
| `d_bore_O` | 18 | 28 mm | Tie bolt M26 for 132 kN of parting force at the teeth; the middle of a round bar carries almost no torque (TURBOPUMPS 5) |
| `R_imp` | 0.72 | 0.67  | Rim pressure of 387 bar from the velocity triangles (turbopumps.py T2); SP-8109 allows 0.62 to 0.80, https://ntrs.nasa.gov/citations/19740020848 |
| `D_bp_O` | 244 | 247 mm | 6 mm inside the impeller rim; follows the rim, which grew with the pump pressure |
| `D_dome_O` | 180 | 188 mm | Moves the rest point of the piston from 0.28 to 0.35: inside it the wheel has holes and sees exhaust pressure on both faces |
| `d_brg_O` | 65 | 71 mm | One-way shaft: every seat larger than the one before it toward the hot end (TURBOPUMPS 5) |
| `sh_K500` | 0.23 | 0.233 % | Integrated from the maker's mean expansion, 11.2 to 13.0 um/m K below zero, https://www.specialmetals.com/documents/technical-bulletins/monel-alloy-k-500.pdf table 3 |
| `fit_brg_O` | 65 | 74 um | Must stay above loss_fit_O at the larger, turbine-end seat; 65 um held only the old 65 mm bore |
| `n_v_O` | 31 | 37  | With 29 blades: pressure pattern of eight lobes, no wheel mode near it (TURBOPUMPS 6.6) |
| `n_b_O` | 43 | 29  | 43 blades bend beyond yield at the root; 29 thicker ones, leaned 1.5 mm, see 455 MPa (TURBOPUMPS 7.2). Eight lobes with 37 vanes |
| `z_brg_O_TE` | 130 | 110 mm | Room for damper bush, labyrinth and flange behind it (TURBOPUMPS 2) |
| `dp_in_F` | 0.25 | 0.28 bar | 1.07 velocity heads (DUCTS 3.2) |
| `n_dif_F` | 13 | 15  | A side force turns round when k times the vane count equals n times the 12 blades plus or minus 1; 11 and 13 do that, 15 does not (TURBOPUMPS 3.3) |
| `k_sup_F` | 110 | 60 MN/m | As k_sup_O |
| `d_shaft_F` | 56 | 52 mm | Between the two bearing seats of 50 and 53 mm (TURBOPUMPS 5) |
| `d_bore_F` | 14 | 16 mm | Tie bolt M16 (TURBOPUMPS 5) |
| `D_bp_F` | 213 | 215 mm | As D_bp_O |
| `fit_brg_F` | 50 | 52 um | Must stay above loss_fit_F |
| `n_v1_F` | 31 | 43  | With 31 blades (TURBOPUMPS 7.2) |
| `n_b1_F` | 47 | 31  | Root bending falls from 1,600 to 340 MPa (TURBOPUMPS 7.2) |
| `n_b2_F` | 53 | 29  | Root bending falls from 2,400 to 359 MPa (TURBOPUMPS 7.2) |
| `z_brg_F_TE` | 100 | 85 mm | As z_brg_O_TE |
| `d_FPOV` | 30 | 38 mm | At 30 mm the line eats half the drop and the valve can add only 10 % of flow; at 38 it can add 77 % (DUCTS 4.4) |
| `d_in_O` | 200 | 220 mm | 200 mm loses 0.68 bar and puts the inducer at 11.99 of 12 in suction specific speed (DUCTS 3.2) |
| `d_down` | 50 | 60 mm | At 50 mm the 18 bar of the longer pipe do not fit the ladder; 8.3 bar at 60 (DUCTS 3.4) |
| `x_MOV` | 720 | 745 mm | Choice: ducts and electronics on -Y, valves and steering on +Y; checked free of clash in envelopes.csv |
| `y_MOV` | 320 | 338 mm | Choice: ducts and electronics on -Y, valves and steering on +Y; checked free of clash in envelopes.csv |
| `z_MOV` | 90 | 205 mm | Choice: ducts and electronics on -Y, valves and steering on +Y; checked free of clash in envelopes.csv |
| `z_MFV` | -20 | -300 mm | Choice: ducts and electronics on -Y, valves and steering on +Y; checked free of clash in envelopes.csv |
| `x_ECU` | 0 | -110 mm | Choice: ducts and electronics on -Y, valves and steering on +Y; checked free of clash in envelopes.csv |
| `y_ECU` | -400 | -248 mm | Choice: ducts and electronics on -Y, valves and steering on +Y; checked free of clash in envelopes.csv |
| `y_duct_O` | -425 | -460 mm | With x_duct_O: the only place found where three joints stay under 14 degrees at every corner of the steering square (DUCTS 3.2, ducts_metals.py D3) |
| `y_duct_F` | -400 | -460 mm | As y_duct_O |
| `ang_duct_O` | 9.972 | 11.0 deg | Exact motion of three rigid pieces on three two-axis joints at the corners of the steering square, 5 degrees each way (ducts_metals.py D3). The first draft took rise over arm and left out the swing of the standing leg |
| `db_opb` | 20 | 22 mm | M20 falls to 1.36 of the pull at the 90 % mark of the pump pressure (DUCTS 6) |
| `db_opi` | 20 | 22 mm | As db_opb, 1.20 with M20 |
| `bc_opi` | 324 | 330 mm | Two nuts of M22 need 1.95 diameters of pitch |
| `Ds_down` | 66 | 76 mm | Choice |
| `nb_down` | 8 | 12  | Choice |
| `bc_down` | 98 | 110 mm | Choice |
| `kg_INJ` | 230 | 270 kg | Part by part (DUCTS 11, COMBUSTION 5.7 and 13); replaced by the weight of the solids |
| `kg_MCC` | 150 | 215 kg | Part by part (DUCTS 11, COMBUSTION 5.7 and 13); replaced by the weight of the solids |
| `kg_VLV` | 120 | 186 kg | Part by part (DUCTS 11, COMBUSTION 5.7 and 13); replaced by the weight of the solids |
| `kg_DCT` | 185 | 450 kg | Part by part (DUCTS 11, COMBUSTION 5.7 and 13); replaced by the weight of the solids |
| `kg_GIM` | 140 | 157 kg | Part by part (DUCTS 11, COMBUSTION 5.7 and 13); replaced by the weight of the solids |
| `kg_INS` | 60 | 59 kg | Part by part (DUCTS 11, COMBUSTION 5.7 and 13); replaced by the weight of the solids |
| `p_O2_90` | new | 660 bar | sweep.py mc 120: all assumptions drawn at once, 3 of 120 draws found no solution. Pressure walls and joints are checked at this mark |
| `p_F2_90` | new | 770 bar | as p_O2_90 |
| `dp_ipp_max` | new | 90 bar | COMBUSTION 5.5; no state of the engine may exceed it, and the page says so |
| `k_film` | new | 0.0366  | A turbulent layer swallows core gas at 0.324 G Re_x^-0.2 per metre of girth; heat capacities 3.9 and 2.5 kJ/kgK (COMBUSTION 7.3). cooling.py uses it from face to lip |
| `t_bell_mid` | new | 0.8 mm | COMBUSTION 8.4 |
| `t_bell_lip` | new | 1.1 mm | COMBUSTION 8.4: little flux there, so thickness is free |
| `c0_ring_O` | new | 0.3 mm | The land grows 0.15 mm more than the running gap allows at speed; a drawing that shows 0.15 at rest shows a pump that seizes (TURBOPUMPS 6.2) |
| `Ck_ring_F` | new | 0.081  | As Ck_ring, 74 MN/m for 44 mm |
| `x_dp_ring` | new | 0.5  | 255 to 282 bar from the impeller triangles and side-room swirl (TURBOPUMPS 6.2); the first draft had 0.6 |
| `Cd_ring` | new | 0.2  | Backed out from the bulk-flow leaks of 4.0 and 1.4 kg/s (TURBOPUMPS 6.2); the first draft had 0.35 |
| `m_bush_O` | new | 4.2 kg/s | 2.2 to the bearings, 2.0 toward the hot end, where it keeps steam out (TURBOPUMPS 6.3) |
| `d_hs_O` | new | 84 mm | The circle on which exhaust pressure pushes the shaft; largest seat before the wheel flange of 104 mm (TURBOPUMPS 4, 5) |
| `d_brgT_O` | new | 73 mm | As d_brg_O; shoulder on the hot side |
| `ld_O` | new | 4.1  | turbopumps.py T8 with bush; proof_sums.py bush gives more, by other matrices. Without the bush the mode is unstable, -0.28. Pass mark 0.2 until the ring model has met a published seal test, then 0.1 |
| `ld2_O` | new | 1.8  | turbopumps.py T8, the lower of the two programs |
| `L_ring1_F` | new | 55 mm | As L_ring_O |
| `c0_ring_F` | new | 0.32 mm | As c0_ring_O; cold closes another 0.04 |
| `m_bush_F` | new | 2.84 kg/s | 0.85 to the bearings, 1.07 toward the hot end, 0.92 between the stages (TURBOPUMPS 6.3) |
| `d_hs_F` | new | 70 mm | As d_hs_O; wheel flange 88 mm |
| `d_brgT_F` | new | 53 mm | As d_brg_F; shoulder on the hot side |
| `ld_F` | new | 0.81  | turbopumps.py T8 with bush; proof_sums.py bush agrees within 0.2. Without the bush -0.37 |
| `ld2_F` | new | 0.44  | turbopumps.py T8, the lower of the two programs. With all side drives tripled as well almost nothing is left: this is the edge of the methane rotor |
| `x_duct_O` | new | 160 mm | The lying leg turns 45 degrees inward and passes the thrust axis at 430 mm |
| `x_duct_F` | new | -230 mm | The lying leg passes the thrust axis at 460 mm |
| `ang_duct_F` | new | 11.8 deg | As ang_duct_O |
