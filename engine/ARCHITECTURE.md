# Architecture of a full-flow staged-combustion oxygen and methane engine

**Calculated, never built.** Every value here comes from open literature, from a sum that this folder repeats, or from an assumption that is marked as one. No maker has seen or approved it. This is a study of how such a machine works. It gives sizes, pressures, temperatures, alloys, shapes and theory. It gives no fuelling, ignition, start, shutdown or running procedure, no process settings and no shop files, and it is not for weapon use.

The parent is an earlier published concept of the same class: 230 bar, mixture ratio 3.6, 485 kg/s, two shafts, 2,066 parts of 444 kinds. We keep its duty and correct it openly in section 2.

How to read a number: `symbol` in back quotes is its name in [numbers.csv](numbers.csv). There it carries its range, its kind (published, calculated, assumed), its source or formula, and the sections that read it. Numbers in this text followed by their symbol are rewritten from the table by `build_tables.py`, so text, sums and solids cannot drift apart.

## 1. The engine at a glance

| Quantity | Value | Kind |
|---|---|---|
| Chamber pressure, nozzle stagnation | 230 bar (`pc`) | assumed, parent's choice |
| Mixture ratio at the main injector | 3.6 (`MR`) | assumed, parent's choice |
| Flow through the throat | 485 kg/s (`mdot`) | assumed, parent's choice |
| Vacuum thrust | 1,639 kN (`F_vac`) | calculated |
| Sea level thrust | 1,537 kN (`F_sl`) | calculated; parent 1,525 |
| Vacuum impulse | 344.5 s (`Isp_vac`) | calculated, 0.953 of ideal shifting equilibrium |
| Sea level impulse | 323.2 s (`Isp_sl`) | calculated |
| Area ratio | 26 (`eps`) | assumed |
| Throat, chamber, exit bore | 221 mm (`D_t`), 350 mm (`D_c`), 1,129 mm (`D_e`) | calculated |
| Oxygen turbopump | 24.6 MW (`P_O`) at 22,000 rpm (`N_O`) | calculated, speed chosen |
| Methane turbopump | 24.3 MW (`P_F`) at 32,000 rpm (`N_F`) | calculated, speed chosen |
| Pump discharge, oxygen and methane | 561 bar (`p_O2`), 689 bar (`p_F2`) | calculated |
| The same, what nine of ten engines stay under | 660 bar (`p_O2_90`), 770 bar (`p_F2_90`) | calculated from the spread of the assumptions |
| Turbine gas, oxygen-rich and methane-rich | 600 K (`T_opb`), 875 K (`T_fpb`) | assumed |
| Mass target | 2,232 kg (`kg_all`) | summed part by part by three section leads, until the solids are weighed |

One turbopump stands on each side of the chamber, shaft upright, pump down, preburner on top. All the oxygen but the 6 percent that feeds the other burner becomes 600 K oxygen-rich gas. All the methane but 4 percent cools the bell and the chamber and then becomes 875 K methane-rich gas. Both gases drive their own pump, meet for the first time at the face of the main injector, and burn there.

## 2. What we correct in the parent

| No. | Parent | Finding | What this engine does |
|---|---|---|---|
| 1 | Balance without recirculation, turbine leak, duct loss or tank gas | Those flows and losses are real. Set to zero in our own balance they hide 3.9 MW on each shaft and more than 60 bar on each pump: 20.0 instead of 23.9 MW, 484 instead of 548 bar | `f_rec_O`, `f_rec_F`, `f_leak_O`, `f_leak_F`, `dp_duct_O`, `dp_duct_F`, `m_press_O`, `m_press_F` |
| 2 | Chamber pressure of 230 bar without a station | A pressure needs a place. Ours is nozzle stagnation. The momentum balance of the barrel then puts the injector face at 230 bar (`p_face`) as well, because two gas jets arrive with half of the chamber momentum. A liquid injector would sit about 3 percent higher | `k_face`, `phi_inj` |
| 3 | Preburner mixture ratios | They must follow from the enthalpy of the propellants after pump and jacket. We get 78.1 (`MR_opb`) and 0.224 (`MR_fpb`) | solved in `balance.py` |
| 4 | Oxygen pump at 27,000 rpm on 8 bar inlet pressure | That needs a suction specific speed near 13, at the edge of flown inducers | 22,000 rpm and 11.7 (`Omss_O`) |
| 5 | Methane bearings of 61.8 and 55.8 mm at 34,100 rpm | Bore times speed 2.1 and 1.9 million, above any flown value we can cite. The SSME ran 57 mm at 1.7 million ([NASA](https://ntrs.nasa.gov/citations/20100023061)) | 50 mm at 32,000 rpm, that is 1.7 million (`DN_F`) |
| 6 | No rotor dynamics | Two whole-shaft modes lie near the running speed unless the front wear rings carry load | section 7.3 |
| 7 | Thrust balance rings without a force sum | With the lands at 0.7 of the impeller radius the balance chamber would need a pressure below vacuum. The piston could not hold either rotor | Lands at the impeller rim and holes through the turbine wheels, section 7.4 |
| 8 | "Oxygen-resistant nickel alloy", with 718, 347 and MP35N in reach of the gas | The name of the metal is the hardest question of the cycle | Monel, nickel, silver or copper on every surface in hot oxygen-rich gas, aged Monel K-500 where strength is needed; `build_tables.py` turns red when a forbidden alloy touches it |
| 9 | Two hinges on each straight inlet duct | A tilt of 5 degrees needs a slip of about 50 mm that a hinge cannot give | Three gimbal joints on an L-shaped duct, section 7.6 |
| 10 | Two plain seals between oxygen-rich and methane-rich gas | One failed ring joins two burning partners inside the injector | No removable seal parts the two propellants anywhere in the engine. Metal does. Every removable joint has one propellant on one side and air on the other, with a vented groove between two rings |
| 11 | Chamber hung on one welded collar at about 220 MPa | One weld carries the pressure pull, the side load and the thermal strain | A flange with 40 studs M16 and a calculated margin against opening |
| 12 | A 480 kg fused body, printed walls from slivers of 0.2 mm to lumps of 120 mm | Hard to inspect, impossible to part, and such a range of sections heats and shrinks unevenly | Bolted modules, section 5. We pay for the flanges in mass |
| 13 | Building order passes parts through each other | [order.csv](order.csv) brings every kind once, along a free direction, located by a named feature. The solids must prove it | section 9 |
| 14 | Barrier gas between pump and turbine of the oxygen turbopump | Both sides of that seal are oxygen. The seal needs a drain, not a third gas | Labyrinth with drain. The methane side is all methane likewise |
| 15 | No life count | The liner yields every flight, so cycles decide | 114 cycles (`N_liner`) to a crack by the worst published sheet curve at a strain concentration of 2, 1.43 (`life_liner`) times the need of 20 flights with factor 4; 48 (`N_liner_3`) at a concentration of 3, which fails and stands red until the chamber play has cured it. Thinning by creep is in neither figure |
| 16 | Hot ducts too short for flanges and spanners | Round ducts of 182 and 142 mm must also enter low manifolds | Short spools between shaped necks, round to slot inside the injector body |

The parent's turbine exhaust pressure of 253 bar stands, with its station now stated: it is the pressure in both manifolds of the main injector.

## 3. Frame, datums and interface planes

Right-handed frame, millimetres. Origin at the centre of the injector face, cold and unloaded. **+Z** points to the vehicle along the thrust line. **+X** points to the oxygen turbopump, so the methane turbopump stands at -X. **+Y** carries the two main valves and the actuators, **-Y** the inlet ducts and the controller. Angle runs from +X to +Y.

| Datum | Feature | Why this one |
|---|---|---|
| A | Axis of the element field in the injector body | Thrust line; everything of the chamber and the gimbal is set from it |
| B | Chamber flange plane at -10 mm (`z_mcc`) | The one large flat face that both injector and chamber share |
| C | Centre of the oxygen-rich duct bore in the injector body | Clocks the engine |
| D | Bearing bore of the oxygen turbopump, axis at X 585 mm (`X_O`) | All running gaps of that machine |
| E | Bearing bore of the methane turbopump, axis at X -575 mm (`X_F`) | All running gaps of that machine |
| F | Vehicle plane at 705 mm (`z_veh`) | Where our machine ends |

Heights along the thrust line: gimbal centre 590 mm (`z_gim`), top of the ox dome 315 mm (`z_dome_top`), oxygen-rich duct 192 mm (`z_odome`), interpropellant plate 112 mm (`z_ipp`), methane-rich duct 122 mm (`z_duct_F`), throat -444 mm (`z_throat`), joint of chamber and bell -788 mm (`z_joint`), exit -1,798 mm (`z_exit`).

The turbopumps are not at a fixed distance when hot. The oxygen side moves out by 2.1 mm (`grow_O`), the methane side by 4.4 mm (`grow_F`). Cold assembly dimensions are the drawing dimensions. Hot positions are load cases.

The thirty interfaces between sections are rows J-IF01 to J-IF30 of [joints.csv](joints.csv), each with its plane, locating feature, fit, seal and fasteners. A section may change anything inside its interfaces and nothing at them without the owner of the joint table.

## 4. The balance

### 4.1 Stations

Total pressures. All calculated, unless the table in numbers.csv says otherwise.

| Oxygen side | kg/s | bar | K | kg/m3 |
|---|---|---|---|---|
| Engine inlet | 381.4 (`m_pump_O`) | 8 (`p_O1`) | 90.2 (`T_O1`) | 1,143 (`rho_O1`) |
| Pump discharge | same | 561 (`p_O2`) | 108.4 (`t_O2`) | 1,170 (`rho_O2`) |
| Dome of the oxygen-rich preburner | 357.0 (`m_opb_O`) | 539 (`p_O4`) | | |
| Turbine inlet | 361.5 (`m_tO`) | 451 (`p_O5`) | 600 (`t_O5`) | 252 (`rho_O5`) |
| Turbine exit | same | 260 (`p_O6`) | 536 (`t_O6`) | 174 (`rho_O6`) |
| Ox dome of the main injector | same | 253 (`p_O7`) | 535 (`t_O7`) | 170 (`rho_O7`) |

| Methane side | kg/s | bar | K | kg/m3 |
|---|---|---|---|---|
| Engine inlet | 106.2 (`m_pump_F`) | 6 (`p_F1`) | 111.7 (`T_F1`) | 423 (`rho_F1`) |
| Pump discharge | same | 689 (`p_F2`) | 143 (`t_F2`) | 437 (`rho_F2`) |
| Exit ring of the bell | 100.9 (`m_jacket`) | 669 (`p_F3`) | | |
| Leaving the chamber jacket | same | 531 (`p_F5`) | 341 (`t_F5`) | |
| Methane-rich preburner injector | same | 516 (`p_F6`) | 342 (`t_F6`) | 243 (`rho_F6`) |
| Turbine inlet | 123.5 (`m_tF`) | 460 (`p_F7`) | 875 (`t_F7`) | 94 (`rho_F7`) |
| Turbine exit | same | 260 (`p_F8`) | 821 (`t_F8`) | 60 (`rho_F8`) |
| Fuel manifold of the main injector | same | 253 (`p_F9`) | 821 (`t_F9`) | 59 (`rho_F9`) |

Cross flows: 4.57 kg/s (`m_x`) of methane go to the oxygen-rich preburner and 22.6 kg/s (`m_y`) of oxygen to the methane-rich one. Tank gas takes 1.8 kg/s (`m_press_O`) of oxygen, turned to gas in a coil in the turbine exhaust, and 0.8 kg/s (`m_press_F`) of warm methane from the jacket outlet.

### 4.2 Pressure ladders, from the chamber backwards

Oxygen: 230 at the face, 10 percent across the posts gives 253, 2.7 percent of duct loss gives 260 behind the turbine, a turbine ratio of 1.74 (`PR_O`) gives 451 before it. Two percent in the burner and 15 percent across its injector ask for 529 bar (`p_O4_need`) in the dome. The other burner asks for more: its oxygen branch needs 561 bar (`p_OB_need`) at the pump. The pump serves the greater of the two, and a trim orifice at the head of the oxygen-rich preburner takes up the difference of about 21 bar. That is cheaper than a kick stage with its own seals and impeller.

Methane: 230, 253, 260, a turbine ratio of 1.77 (`PR_F`) gives 460, two percent in the burner and ten across its injector give 516, three percent of line loss gives 531 at the chamber outlet ring. The jacket with its rings costs 138 bar (`dp_jacket`), so 669 bar (`p_F3`) enter the bell and the pump delivers 689.

### 4.3 The two power loops

Oxygen shaft: pump work over 0.78 (`eta_po`) efficiency on 381 kg/s, times 1.05 for oxygen that is pumped twice, over 0.985 for bearings and windage, equals 361.5 kg/s (`m_tO`) less 1.5 percent tip leak through a turbine of 0.78 (`eta_to`). Both sides are 24.6 MW. Methane shaft: the same with 0.75 (`eta_pf`), 1.085, and a two-stage turbine of 0.78 (`eta_tf`): 24.3 MW.

The two loops are coupled through the cross flows, and both are coupled to the chamber through the jacket. `balance.py` closes all of it at once with real-gas equations of state for oxygen and methane, equilibrium chemistry for the methane-rich gas with an assumed shortfall of 80 K (`dT_fpb`) guided by NASA's tests, and complete burning of the little fuel in the oxygen-rich gas.

### 4.4 How far to trust it

[check.py](check.py) repeats the headline sums with other equations. All lie within the limits that the file states. The strongest test is outside our engine: the same turbine model gives 181 MW for the RD-170, whose maker's figure is 189 MW ([lpre.de](http://www.lpre.de/energomash/RD-170/index.htm)), 4 percent low.

One input at a time, from `sweep.py` (pump discharge in bar, shaft power in MW). This table and the spread below it are a print of 26 December 2026; run the file for today's numbers.

| Change | O2 pump | CH4 pump | O2 shaft | CH4 shaft |
|---|---|---|---|---|
| none | 561 | 689 | 24.6 | 24.3 |
| chamber 200 bar | 447 | 578 | 19.6 | 20.5 |
| chamber 250 bar | 653 | 779 | 28.6 | 27.4 |
| chamber 260 bar | 723 | 831 | 31.6 | 29.2 |
| chamber 270 bar | 824 | 889 | 35.9 | 31.1 |
| chamber 278 bar | 971 | 940 | | |
| chamber 280 bar | no solution | | | |
| oxygen-rich gas 560 K | 601 | 687 | 26.3 | 24.2 |
| oxygen-rich gas 700 K | 566 | 694 | 24.8 | 24.5 |
| methane-rich gas 825 K | 623 | 750 | 27.3 | 26.4 |
| methane-rich gas 950 K | 548 | 629 | 24.0 | 22.2 |
| all four efficiencies 3 points higher | 522 | 652 | 22.0 | 22.2 |
| all four 3 points lower | 620 | 747 | 28.2 | 27.4 |
| all four 5 points lower | 705 | 808 | 32.9 | 30.4 |
| methane-rich gas at equilibrium, shortfall 0 | 584 | 711 | 25.6 | 25.1 |
| shortfall 150 K | 547 | 665 | 24.0 | 23.5 |
| jacket 40 bar more | 598 | 766 | 26.2 | 27.0 |
| injector drops of 6 percent, not 10 | 526 | 656 | 23.1 | 23.1 |

**What more pressure buys.** At the same flow, thrust hardly moves: 1,537 kN at sea level at 230 bar, 1,538 at 250. The engine gets smaller instead: throat 212 mm and lip 1,080 at 250 bar, against 221 and 1,129. At the same throat the flow rises with the pressure, 527 kg/s, and thrust to 1,672 kN, 9 percent more from the same circle under the vehicle; then seven more rows leave their range beside the thrust row itself, and `s_jacket`, `Omss_O`, `cf_imp_O`, `x_bp_O`, `cf_F`, `tau_shaft_F`, `x_bp_F` and one blade tone need a second round of sizes (`build_numbers.py` with the changes of `step_up.py` and `mdot=527`).

With all uncertain inputs drawn together (120 draws, three of them without a solution) the 10 and 90 percent marks are 524 and 660 bar (`p_O2_90`) for the oxygen pump, 620 and 769 bar for the methane pump, 22.4 and 29.5 MW for the oxygen shaft, 21.3 and 28.3 MW for the methane shaft. **Size walls and studs for the 90 percent marks. Quote the middle.**

**The fold: why the chamber pressure cannot simply be raised.** Turbine work grows with the logarithm of the pressure ratio, pump work grows with the pressure itself. Past a certain chamber pressure the two curves no longer meet. With our gas temperatures and efficiencies that point lies between 278 and 280 bar. Turning up the pressure is therefore not a setting. On the way there the parts give up one by one. `python3 step_up.py` solves each step again and reads every limit of the table:

| Chamber | Pumps, O2 and CH4 | Copper | Out of range |
|---|---|---|---|
| 230 bar as drawn | 561 and 689 bar | 781 K | the liner's low-edge life, owed by the chamber play |
| 233 bar as drawn | 574 and 702 | 783 | the studs of the oxygen pump cover, at the pressure that nine of ten engines stay under |
| 250 bar as drawn | 657 and 787 | 798 | those, the bolt of the oxygen impeller, the methane shaft in shear, its balance piston, the studs of the methane pump cover |
| **250 bar, fifteen sizes changed** | 658 and 770 | 673 | **nothing** |
| **260 bar, nineteen** | 651 and 797 | 668 | **nothing** |
| 270 bar, twenty-one | 689 and 792 | 683 | the liner's low-edge life, the methane balance piston, two blade tones |

The fifteen for 250 bar: methane-rich gas at 905 K, film of 7 percent, web of 0.6 mm, channel 6.2 mm high at the throat, methane shaft of 53 mm, its piston dome of 150 mm, oxygen tie bolt M30 in a bore of 32, 22 studs M30 on 430 mm for the oxygen pump cover, 22 on 384 for the methane one, 41 vanes before the oxygen wheel, methane blades a tenth longer (`phi_t_F` 0.40), and the 0.5 percent of impulse the film costs. The last two sizes came out of a check that no single row makes: with shorter blades the oxygen wheel rang at 33.5 times a turn under 37 vanes, and the first methane wheel at 19.7 under a ring of 18 flames. Every rung now runs both rotors, all blade tones and that rule as well. The complete table stands in `sisters/250bar/`; every program and every part program reads it. What it does not prove: the strength rows of the hot metals are for 600 and 875 K, so 905 K owes a creep sum of the methane wheels; a web of 0.6 mm is not shown in print. **Decision: every part is one program and is built from both tables, 230 and 250 bar, from the first day** ([COMMISSION.md](../COMMISSION.md), point 7). An engine that can only be drawn at one pressure is a sculpture.

Beyond 270 the machines themselves must be better, and the balance says by how much:

| Chamber | What had to improve | O2 pump | CH4 pump | Copper wall |
|---|---|---|---|---|
| 300 bar | four efficiencies 3 points up | 946 | 1,010 | 836 K |
| 300 bar | four efficiencies 5 points up | 818 | 950 | 833 K |
| 300 bar | 5 points, gas at 700 and 950 K | 704 | 853 | 832 K |
| 330 bar | the same | 844 | 1,003 | 855 K |
| 350 bar | 5 points, gas at 700 and 1,000 K | 927 | 1,040 | 868 K |
| 350 bar | the same, injector drops of 7 percent | 879 | 1,012 | 868 K |

Five points on four machines is the whole job of rungs 4 to 6 of [SIMULATION-AND-PROOF.md](SIMULATION-AND-PROOF.md). Seven hundred kelvin of oxygen-rich gas asks for a metal stronger than K-500 at that heat. This is a branch of its own, and it starts from the finished engine at 230.

**Smaller and larger sisters.** `python3 sister.py 240` scales every length with the square root of the flow and every speed against it. At 240 kg/s the balance closes with ten more limits broken than here. Seven are small: three stud pitches, the room in the dome, the barrel, the moment of inertia, the life of the copper with the full heat of Bartz. Three are not: under side load the front damper ring of the methane shaft keeps 2 um of its gap, and the damper ring and the bearing stop of the oxygen shaft touch. At 120 kg/s thirty more break, and the reason is worth seeing: the copper wall and its channels do not shrink with the engine, so the jacket costs 298 bar instead of 138, and the methane turbine is asked for a pressure ratio of 2.39.

### 4.5 Chamber, cooled wall, bell

The chamber has a contraction ratio of 2.5 (`CR`) and 0.95 m (`Lstar`) of characteristic length, short for a liquid injector and enough for two gases if they mix within the first 80 mm. The combustion efficiency of 0.978 (`eta_cstar`) that sizes the throat is assumed, not calculated.

All the jacket methane runs one way: exit ring, 480 channels of the bell, joint at area ratio 7 (`eps_j`), 336 channels in copper, a turn at the face, outlet ring. It takes up 61.7 MW (`Q_jacket`). At the throat it runs at 120 m/s (`v_ch`) in channels 1.16 mm (`w_ch_t`) wide behind 0.7 mm (`t_hw`) of copper. The heat flux there, 99 MW/m2 (`q_t`), is an enthalpy-based Bartz value with a factor of 0.85 (`k_bartz`) and a fuel-rich wall layer that takes off 12 percent. The classic form of the same equation gives 12 percent less before that layer. Codes and tests scatter by about 25 percent, and that moves the wall by about 100 K.

Each flight strains the hot wall by 1.04 percent (`eps_liner`), beyond yield. That is why cycles, not stress, set its life.

## 5. Assembly tree

Thirteen sections, 679 kinds of part, 8,788 pieces, 397 joint rows. Counts are printed by `build_tables.py`. Eighteen kinds are one solid with another (column `one_solid_with`): each still has its own file, cut out on a stated plane, and its mass is counted once.

```
ENGINE
|- OTP  oxygen turbopump            X 585, upright, pump down
|  |- rotor: inducer, impeller, balance piston runner, shaft, turbine wheel, tie bolt
|  |- two bearing cartridges, angular ball pairs on spring carriers
|  |- pump: inlet housing, casing with volute, vaned diffuser, back cover, damper ring
|  |- bearing housing: carries both cartridges in one bored line; thermal dam
|  |- turbine: vane ring, dome, tip segments, exhaust casing with collector and tank gas coil
|- FTP  methane turbopump           X -575, upright, pump down
|  |- rotor: inducer, two impellers, balance piston runner, shaft, two turbine wheels, tie bolt
|  |- interstage unit: crossover, second damper ring, pump-end bearing cartridge
|  |- two-stage turbine, lift-off seal, thermal dam
|- OPB  oxygen-rich preburner       on the oxygen turbine
|- FPB  methane-rich preburner      on the methane turbine
|- INJ  main injector               one body: fuel manifold, interpropellant plate with 216 posts, ox dome walls,
|                                   both inlets; bolted lid; face plate; sleeves; damper ring
|- MCC  chamber                     copper liner, closeout, return passage, jacket, outlet ring, joint ring, flange
|- NOZ  bell                        channel wall, exit ring, stiffening rings
|- DCT  ducts and lines             hot spools, inlet ducts, high pressure lines, downcomers, small lines
|- VLV  valves and drives           four propellant valves, gas control pack
|- IGN  igniters                    three torches, hardware only
|- GIM  thrust frame                cone, ball joint, two actuators, sway struts
|- INS  sensors, controller, harness
|- TPS  insulation and shields
```

[sections.csv](sections.csv) gives for each section its owner, interfaces, first solid, first check that must turn green and hardest open question. [parts.csv](parts.csv) is the register.

Six specialist briefs cover the thirteen sections. The seats that build them are set in [COMMISSION.md](../COMMISSION.md):

| Lead | Sections | Answers for |
|---|---|---|
| Turbopumps | OTP, FTP | both rotors, every running gap, axial balance, suction |
| Combustion and heat | OPB, FPB, INJ, MCC, NOZ, IGN | elements, both manifolds, cooling, liner life, acoustics |
| Ducts, valves, structure and metals | DCT, VLV, GIM | growth, gimbal sweep, load path, the alloy table for all sections |
| Nerves and coat | INS, TPS | 94 bosses named before a casting closes, looms with their length, shields that follow the bell |
| CAD and picture | all solids | one exact solid per register row, mass, order proof, fits at true size |
| Simulation and proof | all sums | flow, heat, stress and rotor sums on those solids, each method tested on a published case |

## 6. Envelopes

[envelopes.csv](envelopes.csv) gives each section its room as upright cylinders in the frame of section 3, with the formula of each edge. `build_tables.py` turns red when two sections overlap that do not meet at a joint, and prints a note when less than 15 mm remain. The tight places today: the two branch valves to the actuators, 13 mm. Cylinders are coarse. The solids replace them.

## 7. Load paths

### 7.1 Thrust

Gas pushes the injector up. The converging cone pulls the chamber down. So the chamber hangs from the injector and pulls on it: the difference between the push on the face and the whole thrust is 650 kN (`T_barrel`) in the chamber wall and in the 40 studs. Above the injector the ox dome pushes its lid up with 2,547 kN (`Fs_cap`), more than the thrust. The thrust cone takes 1,639 kN (`F_vac`) of that into the ball, the socket and the vehicle plate. The 28 studs M20 of the lid hold the remaining 908 kN down on the body. No turbopump, duct or valve is in this path.

Every pressure joint is sized on the full pressure circle of its outer seal with no credit for thrust, a preload of 0.65 of yield, and a factor of at least 1.4 (`SF_sep`) against opening, after NASA-STD-5012 for safety-critical joints. The least margin is 1.84 (`sf_opi`), at the injector cap of the oxygen-rich preburner.

### 7.2 Side load and steering

The bell side load is assumed as 40 kN (`F_side`). It bends the chamber flange with 53 kN m (`M_mcc_side`) and asks 160 kN (`F_act_side`) of one actuator, twice the 84 kN (`F_act`) of steering itself. The actuator lock holds it. The motor need not.

### 7.3 Rotors

The front wear rings are damper rings with a stiffness of 93 MN/m (`k_seal_O`) and 76 MN/m (`k_seal_F`), so that the pump end hangs in liquid and the ball bearings sit on softer spring carriers. Undamped criticals, for screening only: oxygen 9,688 rpm (`nc1_O`) and 21,649 rpm (`nc2_O`) against 22,000. Methane 10,263 rpm (`nc1_F`) and 31,588 rpm (`nc2_F`) against 32,000.

Damper seals of this kind raised the stability limit of the SSME pumps, and one ran on its damper ring alone at least six times ([NASA](https://ntrs.nasa.gov/citations/19940029690)). The older design guide warns that predicted criticals miss by 5 to 50 percent ([SP-8101](https://ntrs.nasa.gov/citations/19740006328)). So we do not lean on criticals at all. A critical speed computed without damping says where a mode lies, not whether it dies out.

**The pass mark is the log decrement at full speed.** Both hot wheels hang beyond their bearings, and the leaning gas over the blade tips drives them. With the front rings alone the wheel modes grow: -0.28 (oxygen) and -0.37 (methane). A damper bush at the hot end of each shaft (OTP-S11, FTP-S16), fed in its middle, stops them: 4.1 (`ld_O`) and 0.76 (`ld_F`), and with every running gap doubled by wear still 1.8 (`ld2_O`) and 0.44 (`ld2_F`). Two programs with different matrices agree on sign and rank. The worn methane rotor is the edge of this design.

The shafts turn against each other, seen from the vehicle. Their angular momenta partly cancel when the engine gimbals.

### 7.4 Axial balance

Suction side and turbine push the oxygen rotor toward its inlet. The front of the impeller outside the wear ring pushes it back. The sums: 863 kN (`Fax_p_O`) away from the inlet and 352 kN (`Fax_t_O`) of turbine end toward it. Without holes through the wheel the turbine end would push with 618 kN (`Fax_t_O_plain`). The balance chamber behind the impeller holds the rest at 182 bar (`pc_bp_O`), which is 0.36 (`x_bp_O`) of the way between its drain and its supply. Its range is 623 kN (`Fcap_O`). The methane rotor balances at 0.43 (`x_bp_F`) with a range of 229 kN (`Fcap_F`).

This balance costs oxygen and methane that are pumped twice. It is a new load on the sums of the parent: about 0.75 MW per shaft and ten bar on each pump. The bearings carry no steady thrust. The pocket behind the rim land may hold at most 49 cm3 of liquid, 2.5 mm of depth; deeper, the liquid answers too late and the piston drives itself.

### 7.5 Bearings at speed

A press fit that is right on the bench is not right at 22,000 rpm and 90 K. Shaft and ring shrink by different amounts and the ring grows with speed. The rings lose 67 um (`loss_fit_O`) and 40 um (`loss_fit_F`) of grip. They are therefore fitted with at least 74 um (`fit_brg_O`) and 52 um (`fit_brg_F`). A usual H6/m5 fit would come loose.

### 7.6 Motion between the parts

The engine tilts by 5 degrees (`gim_deg`) in two axes. Each inlet duct is an L with three gimbal joints: two in the standing leg, one in the lying leg under the pump. The standing legs stand at (160, -460) and (-230, -460), turned inward from the pumps, because a leg straight behind its pump asks 37 degrees of one joint. The largest angles are 11.0 degrees (`ang_duct_O`) and 11.8 degrees (`ang_duct_F`); joints are drawn for 14. Tension across a bellows goes into its gimbal ring, never into the bellows.

Each turbopump hangs from the injector by its hot duct, a short spool ground to length and clamped by one set of long studs, and grows outward freely. Two sway struts with ball ends stop it from swinging and carry no steady load. The high pressure lines take the growth in their bends.

## 8. What turns, moves, is hot, sees oxygen-rich gas

| | Parts |
|---|---|
| **Turns** | Two rotors; four valve motors and gears; two actuator motors |
| **Slides or swings** | Four valves; gimbal; actuators; six duct joints; balance pistons float by about 0.2 mm; lift-off seal of the methane shaft; preburner liners; sliding downcomer clamps; thermal shield petals |
| **Hottest metal** | Copper wall 780 K (`T_wg`) at the cone just above the throat, at 99 MW/m2 (`q_t`) in the throat itself; bell 859 K (`T_bell`) just below the joint; methane turbine near 875 K; face plate |
| **Steepest gradient** | Shaft between cold bearing and hot wheel, on both turbopumps |
| **Sees hot oxygen-rich gas** | Preburner liner and body, vanes, wheel, exhaust casing, coil, duct spool, ox dome, interpropellant plate, posts, three probes, tips of the torches |
| **Sees liquid oxygen at high pressure** | Oxygen pump, main oxygen valve and branch, dome and posts of the methane-rich preburner, coil inside |

Burning methane in oxygen makes water. The oxygen-rich gas holds 5 percent of it by moles. It condenses below 465 K (`T_dew_O`). The turbine exhaust is 71 K (`dT_dew_O`) hotter, so the stream stays dry. Cold walls do not: the tank gas coil, the thermal dam of the shaft and every dead pocket will collect water, and beside liquid oxygen that water is ice. Each such place needs a drain or a wall that stays warm. It is on the list of [open.md](open.md).

**Metal rule for oxygen.** In hot oxygen-rich gas: Monel K-500, Nickel 200, Monel 400, silver, copper, and nothing else until a section shows published evidence. Promoted combustion tests put K-500 and Nickel 200 above 689 bar (`pO2_K500`) as rods, alloy 718 between 28 and 69 bar (`pO2_718`) ([NASA](https://ntrs.nasa.gov/citations/20100021068)). Rubbing sets K-500 alight at about 1,550 K (`T_rub_K500`) in the contact, the same from 69 to 242 bar ([Garcia Jimenez et al. 2025](https://par.nsf.gov/servlets/purl/10647813)). Our gas is at 451 bar (`p_O5`). We found no published test there.

## 9. How it goes together and comes apart

[order.csv](order.csv) lists 105 steps on 17 benches and the engine stand. Each step names what arrives, along which direction, what locates it, which mistake nobody would see, and how it is undone. It says nothing of processes. The scheme:

1. **Bearings first, as closed cartridges.** No ball bearing is ever assembled inside a pump.
2. **Each turbopump grows from its bearing housing,** the one part with the true bore line. The hot end closes toward +Z, the pump end toward -Z. The methane pump needs no split casing, because the crossover arrives with its bearing as one unit over the bare shaft, between the two impellers.
3. **Preburners, chamber, bell, valves, gimbal, controller and torches** are finished on their own benches and checked there.
4. **The engine grows round the injector body,** because every load and both hot gases meet there. Posts are inspected before anything hides them. Lid, cone and gimbal follow from above, chamber and bell from below, the turbopumps from both sides, the preburners from the top, pipes last.
5. **Either turbopump leaves sideways** after its duct studs, the flanges of inlet and discharge, the lines to its preburner, two struts and the small lines. The other half of the engine stays closed. The bell leaves downward after 60 nuts and the feet of the two downcomers.

What can never be opened again: the liner with its jacket, the bell wall, the injector body with its posts, the preburner injector bodies. Each of them is a unit that is inspected before it enters the engine and replaced as a whole.

## 10. Decisions, alternatives, reasons

| Decision | Alternatives weighed | Reason | What would change it |
|---|---|---|---|
| Nozzle stagnation 230 bar, 250 beside it | 200, 250, 270 bar | 250 bar costs 97 and 81 bar at the pumps and fifteen changed sizes; 280 has no solution | measured efficiencies, a creep line for the wheels at 905 K |
| Oxygen-rich gas at 600 K | 560 K costs 41 bar; 700 K or more gains no pump pressure | At the knee of the curve. Aged K-500 still has 641 MPa (`Sy_K500_hot`) of yield there, and the exhaust stays above the dew point | an oxygen-proof alloy with more hot strength |
| Methane-rich gas at 875 K | 950 K saves 60 bar | Parent's value; creep life of the wheels and soot margin | a creep sum on the real wheel |
| No boost pumps | booster at 20 or 40 bar on hot gas or tapped liquid | Two more machines with seals. The slower oxygen shaft does the same work with 8 bar. A booster would allow a smaller, faster main pump | inlet pressure below 7 bar |
| Two shafts, no gearbox or common shaft | one shaft; geared pumps | Different best speeds; no seal between two propellants on any shaft | none |
| Shafts upright, pump down | shafts across; pump up | Hot end next to the hot injector, cold end next to the inlets, gravity drains cold liquid away from the turbine | vehicle inlets from below |
| Oxygen: one impeller, one turbine stage | two of each | 47 kJ/kg (`gH_O`) at 298 m/s (`u2_O`) is within one stage | higher chamber pressure |
| Methane: two impellers, two turbine stages | three impellers; one turbine stage | Tip speed of 378 m/s (`u2_F`) stays inside Ti-5Al-2.5Sn at 142 K; one turbine stage at this speed would want a wheel 1.4 times as large, with twice the rim stress | a stronger, lighter wheel |
| Damper ring at the pump end, damper bush at the hot end, soft ball bearings | hydrostatic bearings alone, as in the integrated powerhead work ([NASA](https://ntrs.nasa.gov/citations/20040084662)); stiff bearings with labyrinths | Balls carry the rotor while there is no pressure, liquid carries it at speed. A ring at the pump end cannot reach the mode of the wheel; the bush can | a proven lift-off of a pure hydrostatic rotor |
| Balance piston at the impeller rim, holes in the wheels | thrust bearing; opposed impellers | A ball pair cannot carry some hundred kN. The first layout, further in, had no equilibrium | flow calculation of the cavity beside the impeller |
| Monel K-500 for the hot oxygen side | nickel-cobalt-chromium alloys of the patent family [US 2010/0266442](https://patents.google.com/patent/US20100266442A1/en) (burn threshold 6,000 to 10,000 psi, 170 to 195 ksi tensile); Haynes 214; coated 718 | K-500 has public strength and ignition data and can be bought. The patent family is stronger and is the first runner-up. Haynes 214 is too weak for the wheel. A coating fails at the first rub | open data on the patent alloys |
| One-piece injector body with posts | brazed posts; bolted interpropellant plate | No seal and no braze between two hot gases that burn on contact | a crack found in such a plate |
| 216 swirl coaxial gas-gas elements, 20.6 mm (`s_pitch`) apart | parent's 127; impinging jets; more, smaller ones | Mixing length scales with the post bore of 10.3 mm (`d_post_i`); smaller posts shake and choke with particles | single-element data at 230 bar |
| Damper ring at the face; elements clear of the chamber tones | baffles | First tones at 1,792 Hz (`f_1L`) lengthwise, 2,091 Hz (`f_1T`) and 3,469 Hz (`f_2T`) across, 4,352 Hz (`f_1R`) radial. Baffles need cooling | a stability calculation that says otherwise |
| Methane cools everything in one pass, exit ring first | split flow; chamber first | All the methane passes the throat, so it stays below 614 K (`T_wc`) at the wall, far from the coking limit of 774 K found with clean methane ([NASA](https://ntrs.nasa.gov/citations/19910011994)). Costs pump pressure | a lower heat flux |
| 336 channels, 7 mm deep and 1.2 mm wide at the throat, wall 0.7 mm | fewer, wider ones; double pass | Limits of printing and of the wall's own bending | a conjugate heat calculation on the solid |
| GRCop-42 to area ratio 7, alloy 625 below | copper to the exit; nickel throughout | Heat is low enough there for nickel, and nickel is stiffer and lighter. Printed GRCop-42 is public ([NASA](https://ntrs.nasa.gov/citations/20190030433)) | a lighter bell alloy with the same reach |
| Warm methane turns at the face and leaves 0.2 m further down | outlet ring at the flange | The ring needs the room in which the flange nuts sit | a chamber joint without a flange |
| Four electric valves, two on the main lines and two on the cross lines | pneumatic or hydraulic; valves in hot gas | Four valves are the least that set power and mixture ratio. All stay in cold liquid | a vehicle that offers other power |
| Oxygen tank gas from a coil | tap of preburner gas | Water and carbon dioxide would freeze in the tank | a tank that accepts them |
| Area ratio 26 | 35 to 40 | Exit pressure of 1.05 bar (`p_e`) runs from the ground without separation, margin 2.06 (`sep_margin`) | an engine for vacuum |
| Three torches, hardware only | one torch; spark plugs in the chamber | Each fire needs its own source. No operating value is given here | not discussed here |
| Bolted modules | fused powerhead | We want to take it apart, inspect it and replace one part. This costs mass: 70 (`TW`) thrust over weight at sea level, below what makers claim for fused engines | proof that a fused body can be inspected |

## 11. Files, and how one number moves everything

| File | What it is | Who writes |
|---|---|---|
| numbers.csv | 352 master numbers with ranges, 340 derived ones with formulas, 12 verdicts of slower programs | one keeper of sizes and joints. A section lead asks, the keeper changes, the reason goes into the source column |
| build_numbers.py | solves the engine and rewrites every derived value | |
| parts.csv, joints.csv, sections.csv, envelopes.csv, order.csv | the machine as tables | the keeper; leads add `NAME.parts.csv` and `NAME.joints.csv` with the same columns and the keeper merges them |
| build_tables.py | lays the leads' files over the register and checks the sum | |
| balance.py, thermo.py, cooling.py, rotor.py, methane_table.py | cycle, gases, cooled wall, shafts, properties of the coolant | simulation lead |
| check.py, sweep.py | second route; sensitivity and spread | |
| sister.py | a smaller or larger sister of the whole table, with what falls out of its range | whoever branches |
| turbopumps.py, ducts_metals.py, cad_sums.py, proof_sums.py, forecast_lock.py | the sums of the four section briefs, and the lock for blind forecasts | the section lead |
| RULINGS.md, history/ | what changed after the first draft and why; the first tables | the keeper |

Data in `data/`: fluid equations of oxygen (Schmidt and Wagner 1985) and methane (Setzmann and Wagner 1991) as coefficient files of [CoolProp](https://github.com/CoolProp/CoolProp); ten gases of [GRI-Mech 3.0](http://combustion.berkeley.edu/gri-mech/) with the coefficients that [Cantera](https://github.com/Cantera/cantera) gives; methane along three pressures from `methane_table.py`, its viscosity fitted to values of the [NIST WebBook](https://webbook.nist.gov/chemistry/fluid/).

```
python3 build_numbers.py pc=250           what moves, what breaks; writes nothing
python3 build_numbers.py                  after editing a master row
python3 build_tables.py                   counts, limits of fit, room, order, texts, sizes in the plays; writes nothing; exit 1 while anything is red
python3 build_tables.py --write           the keeper only, after a master row has changed
python3 state.py OTP                      what is really there: solids opened and measured, places, packs, and each open point by name
python3 places.py; python3 lists.py       where every piece stands; the lists that the prover bench.py reads
python3 verdicts.py; python3 step_up.py   the twelve verdicts of the turbopump sums; the ladder of chamber pressures
python3 ask.py pc=250                     one change, everything it moves, the first limit that breaks, the parts and steps it touches
```

A chamber pressure of 250 bar moves 239 of 704 numbers by more than 0.1 percent, 203 of them by more than 1 percent, and breaks five limits that hold at 230. `ask.py` counts the first, `build_numbers.py pc=250` the second. Either answer takes under a minute.

A solid reads its sizes with `from build_numbers import values`. It never holds a copy. Solids go to `solids/<part id>.step`, one kind per file, drawn in the part's own frame with its axis on +Z. `places/<section>.csv` puts every piece into the engine's frame of section 3: there is one frame for the engine and no frame of a section. Set gaps that have no fit symbol stand as limits in joints.csv and must be edited there when their master changes.

**What each finished part must carry:** exact STEP solid; drawing with datums, fits and tolerances from joints.csv; alloy and condition; mates; mass; a plain verdict on whether it can be made as drawn, with least wall, least radius, reach and what cannot be inspected; its loads and the sums run on that same solid; what fails first; kind and source of every number. Recipes stay out.

## 12. What is red today

- No part has its solid yet: 679 of 679 are missing. This is the starting point of the check, by intent.
- Every kind has a named metal and condition. Metals marked "section owner to confirm" are proposals.
- The copper wall misses its life at the low edge of the band: 48 cycles (`N_liner_3`) where 80 are asked. `red.csv` names the play that owes the wall, and three candidate walls stand in COMBUSTION-AND-HEAT.
- 328 of 352 master numbers are assumed, most of them free choices of size. Each names its range. The ones that move the engine most are ranked in [open.md](open.md).
- The order is proven as logic only. Whether each way is free is a question for the solids.
- Masses are targets.
