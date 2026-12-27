# Turbopumps: OTP (oxygen) and FTP (methane)

Calculated, never built. No maker has seen or approved any of this. Shapes, loads, metals and tests are here; how to start, run or process a real pump is not.

How to read the numbers. A figure with its symbol, like 22,000 rpm (`N_O`), comes from numbers.csv and follows it. Every other figure is worked out in `turbopumps.py`, section T1 to T15, unless it carries a link (published) or the word "assumed". Page numbers of NASA books are the printed ones. General theory is not repeated: "HB 2.4" means section 2.4 of the handbook, part two.

Parts, joints and building order of both machines are merged into [parts.csv](parts.csv), [joints.csv](joints.csv) and [order.csv](order.csv).

> **Editor, 26 December 2026.** Every request of this brief has been ruled on: [RULINGS.md](RULINGS.md) has the list. Where the text says "first draft" it tells what was found wrong and why, because the sum that threw a size out is worth reading. A number followed by its symbol is the value of today and is rewritten from [numbers.csv](numbers.csv). A figure without a symbol was worked out by its author on the table of that day; run the section program for the figure of today. Where the two differ, the table rules.

## 1. What this review changed

The first draft described two pumps that could not be put together, and two rotors that would shake themselves apart. Each line below is a fault with its sum, then what we did.

| # | Fault found | Sum | Decision |
|---|---|---|---|
| 1 | Both lands of the balance piston sat behind the runner. Both gaps then open together and the piston has no spring | dF/dz changes sign only when one gap opens as the other closes | The rim land moves in front of the runner, between impeller and runner (section 4) |
| 2 | The shaft cannot enter its bearings: 70 mm between two seats of 65 mm, and 76 mm behind them | a 65 mm ring does not pass 70 mm | Diameters grow one way, toward the hot end: 70, 71, 72, 73, 84, flange 104 (section 5) |
| 3 | The bending mode of the turbine wheel has no damping | log decrement -0.05 at 14,900 rpm (oxygen), -0.12 at 15,000 rpm (methane), section 6 | A damper bush at the hot end, fed in its middle: +4.1 and +0.81 |
| 4 | Steam and hot gas leak inward into the oxygen bearing room | 0.82 kg/s of exhaust gas at 5 mol % steam, from 257 to 68 bar | The same bush keeps dry oxygen flowing outward: 2.0 kg/s |
| 5 | Turbine blades bend beyond yield | 43 blades: 2,400 MPa at the root, 1,100 when thickened, yield 641 MPa | 29 blades, thicker, leaned 1.5 mm: 426 MPa (section 7) |
| 6 | Vane counts 11 and 13 push the 12-bladed impellers sideways | 12 - 11 = 1 and 13 - 12 = 1: a rotating side force | 15 diffuser vanes in both pumps (section 3) |
| 7 | The diffuser ring is wider than the hole it must pass, and studs run through its vanes | 338 mm through 310 mm; 18 studs M10 hold 0.7 MN of the 2.05 MN needed | Vanes are one piece with the casing and are themselves the ties (section 9) |
| 8 | Titanium impellers sit on a steel shaft by a bore that opens cold and opens again at speed | 13 + 85 = 98 um on radius; 5 kg off centre by that much pull with 5.5 kN | Titanium is always the inner part of a pilot |
| 9 | Long studs of the methane pump pass through the crossover | stud edge at radius 161 mm, crossover wall at 167 mm | Two stud sets; the first casing becomes a barrel round the crossover |
| 10 | The runner of the oxygen piston loses its pilot at speed | bore grows 70 to 110 um on radius, fit H6/g5 has 25 | Face teeth on both sides of its hub |

Section 15 lists each number that changed for this, with the reason.

## 2. The two machines, bottom to top

Both shafts stand upright, pump down, turbine up. z is measured on the engine axis, mm.

| Oxygen, z | Part | Methane, z | Part |
|---|---|---|---|
| -330 | inlet flange, strainer, 5 struts | -339 | inlet flange, strainer, 5 struts |
| -250 to -180 | inducer, 162 mm tip | -259 to -194 | inducer, 133 mm tip |
| -178 to -113 | damper ring on the front shroud, 65 mm | -194 to -139 | damper ring of impeller 1, 55 mm |
| -113 | impeller, 258.9 mm | -144 | impeller 1, 225.6 mm |
| -96 to -62 | rim land, runner, inner land, drain labyrinth | -92 | pump-end bearing pair, held by the crossover |
| -45 | pump-end bearing pair | -36 | impeller 2, then piston |
| 110 | turbine-end bearing pair | 85 | turbine-end bearing pair |
| 132 to 178 | damper bush, two lands | 105 to 149 | damper bush, two lands |
| 180 to 196 | hot labyrinth, thermal dam outside it | 150 to 172 | hot labyrinth, lift-off seal, dam |
| 225 | wheel, 29 blades; its flange joint at 206 | 192 and 240 | second and first wheel |
| 300 | joint to the preburner | 299 | joint to the preburner |

The turbine-end bearings stand 20 and 15 mm lower than in the first draft, because the bush, its groove, the labyrinth and the flange need 90 mm between bearing and wheel. It costs a longer overhang, and with the bush the wheel mode does not mind.

The oxygen pump carries 381.4 kg/s to the engine and 5 % more round its own seals, from 8 bar (`p_O1`) to 561 bar (`p_O2`). It takes 24.6 MW (`P_O`) at 10,663 N m (`T_O`). The methane pump lifts 106.2 kg/s to 689 bar (`p_F2`) with 24.3 MW (`P_F`) at 7,253 N m (`T_F`). Each of these shafts is thinner than a wine bottle.

Why no seal between fuel and oxygen appears: each shaft carries one propellant and its own gas. Oxygen pump, oxygen-rich turbine; methane pump, methane-rich turbine. The cycle was chosen to avoid an interpropellant seal and its helium purge. What remains on each shaft is a seal between a cold liquid and a hot gas of the same family. On the oxygen side its enemy is steam, not fire between propellants.

## 3. The pumps

### 3.1 Inducers

Suction sets the shaft speed, not the turbine. The oxygen inducer works at a suction specific speed of 11.7 (`Omss_O`), against 9.1 (`Omss_F`) for methane.

Sum: om sqrt(Q)/(NPSP/rho)^0.75 with 2,303.8 rad/s, 0.3504 m3/s, 6.585 bar and 1,142.6 kg/m3. The table stops at 12, and that limit is reached when the inlet loses 0.30 bar. This is the thinnest margin of the pump. Vapour pressure rises by about 0.11 bar per kelvin at 90 K, so oxygen 2.6 K warmer uses it up.

| Quantity | Oxygen | Methane | Rule |
|---|---|---|---|
| Tip speed | 186.7 m/s | 223.1 m/s | below about 250 in dense liquid, assumed |
| Axial speed, flow angle at the tip | 18.7 m/s, 5.7 deg | 22.3 m/s, 5.7 deg | flow coefficient 0.10 |
| Blade angle at the tip | 9.9 deg | 9.9 deg | incidence over blade angle 0.35 to 0.50, mean 0.425: [SP-8052](https://ntrs.nasa.gov/citations/19710025474) p. 57 |
| Lead at the tip | 89.2 mm | 73.3 mm | 2 pi r tan(blade angle) |
| Chord, solidity, 3 blades | 406 mm, 2.4 | 377 mm, 2.7 | about 2.5: SP-8052 p. 59 |
| Wrap | 283 deg | 319 deg | length over lead |
| Rise | 59.7 bar | 31.6 bar | head coefficient 0.15 |
| Blade cavitation number at the tip | 0.023 | 0.035 | |
| Tip gap 0.45 mm, share of the flow area | 1.2 % | 1.5 % | 1 to 1.5 % good, 3 % limit: SP-8052 p. 62 |
| Gap needed to the impeller | 29.3 mm, have 30 | 24.1 mm, have 27.5 | one blade gap: SP-8052 eq. 76 |

**The hub must taper.** With a straight hub of 0.30 and even work, the swirl behind the oxygen inducer is 47 m/s at mid radius and 117 m/s at the hub, where the metal moves at 56. The stream there would run backward. SP-8052 p. 60 asks for swirl below blade speed everywhere. The hub therefore grows from 48.6 to 84 mm (0.30 to 0.52), and the blades carry less near the hub. The methane hub grows from 46.6 to 69 mm. Alternatives weighed: less head (then the impeller cavitates), a separate boost pump (two more machines with their own seals), a larger hub from the start (a longer tip radius and faster tip for the same flow).

**Blade roots.** 90 kN of axial blade load, three blades, 49 mm of span. With 1.8 on the front third, the root sees 775 MPa at 8 mm, 496 at 10 mm, 344 at 12 mm. We take 12 mm in K-500 at the hub in the front third, falling to 2 mm at the tip and to an edge radius of 0.02 mm or less. Methane: 6 mm in Ti-5Al-2.5Sn for 390 MPa. The edge is sharp because a round one starts vapour early; SP-8052 p. 56 allows a radius of 1 % of the thickness. Sweep of the leading edge moves the load inward and is free.

**Three blades, not four or two.** Three is the usual best at this solidity, and 3 divides into 6 full impeller blades, so each inducer wake meets the same place on every second blade. Two overload the roots. Four would need a thinner blade at the throat.

**No shaft in the inducer.** The first draft gave a shaft of 52.6 mm under a hub of 48.6 mm. Metal cannot be outside itself. Both inducers now stand in front of the shaft, driven by face teeth (oxygen) or a splined spigot (methane). Only the tie bolt passes through, and its nose nut leaves 10 mm of hub wall.

**What it will do that no steady sum shows.** Rotating cavitation: a pattern of vapour that turns 1.1 to 1.25 times as fast as the shaft, so 403 to 458 Hz on the casing and 37 to 92 Hz on the blade (oxygen), 587 to 667 and 53 to 133 Hz (methane). It bends the shaft and shakes the blades below their first mode. Straight grooves in the liner calm it at some cost in head. Neither pump has grooves today. The case is open until a flow calculation with vapour, tested on a published inducer, says so. HB 2.2 has the theory.

### 3.2 Impellers

| Quantity | Oxygen | Methane, each stage |
|---|---|---|
| Head | 47.1 kJ/kg (`gH_O`) with the inducer | half of 155.8 kJ/kg (`gH_F`) |
| Specific speed om sqrt(Q)/gH^0.75 | 0.43 (`Oms_O`) | 0.38 (`Oms_F`) |
| Rim, tip speed | 256 mm, 294.9 m/s | 223.1 mm, 373.8 m/s |
| Exit swirl, meridional | 179.6, 41.3 m/s | 234.2, 48.6 m/s |
| Exit flow angle, relative speed | 12.9 deg, 122 m/s | 11.7 deg, 148 m/s |
| Slip (Wiesner, 12 blades) | 35.0 m/s | 44.2 m/s |
| Blade angle at the rim | 27.2 deg | 27.0 deg |
| Exit width | 11.45 mm | 8.75 first, 8.61 second |
| Relative speed, rim over eye | 1.21 | 1.2 |
| Force on each blade, mean pressure across it | 9.1 kN, 36 bar | |

The exit swirl is the Euler head over the hydraulic efficiency: 46,090/0.87/294.9 = 179.6 m/s. The 0.87 is assumed; seals and disc friction take the rest down to the pump efficiency of 0.78 (`eta_po`).

- **Six full blades and six splitters.** Six leave the eye open: a blade 3 mm thick at 17 degrees covers 10 mm of the circle, so six take 16 % and twelve 31 %. Twelve at the rim keep the slip at 35 m/s; six would let 57 m/s slip and need a rim 17 mm larger. Splitters start at 45 % of the blade length (assumed) and stand 3 % of the pitch toward the hollow side of their neighbour, so both channels carry equal flow.
- **Backward angle of 27 degrees.** Radial blades make more head from the same rim, but more of it as speed, and a head curve that rises where it must fall. A pump with such a curve hunts.
- **Shrouded.** An open impeller needs a side gap under 0.2 mm over a radius of 128 mm, of which the balance piston uses half as travel. The shroud costs stress: a free ring at that radius would see 609 MPa, so it is hung on the blades and thins to 3 mm at the rim. With blades and shroud the hub sees 367 MPa in K-500 and 388 MPa in titanium, 486 and 513 at 115 % speed, against yield of 860 and about 1,100 cold.
- **Why methane has two.** One stage would need 529 m/s at the rim. Stress grows with the square: 388 MPa becomes 777, and 1,028 at 115 % against a yield of about 1,100. Its specific speed falls to 0.23, where the passages are slots and friction takes several points. Hydrogen pumps do run at such rim speeds, so this is a choice, not a wall.

Fatigue at the impeller rim comes from the diffuser: 15 vanes pass at 5,500 Hz (oxygen) and 8,000 Hz (methane). The rim lets go at the fillet between blade and shroud, never in the middle of a sheet.

### 3.3 Diffusers and volutes

**Fifteen vanes.** Pressure waves from 12 rim blades and V vanes add up to a pattern with |12 m - V n| lobes. One lobe is a side force that turns. Eleven and thirteen give one lobe at the first and strongest order. Fifteen gives 3 lobes at m = 1 and 9 at m = 2, and no side force below high orders. Sixteen (4 lobes) is the runner-up; its throats are narrower. Seventeen gives 5 and narrows them more.

| Quantity | Oxygen | Methane, second stage |
|---|---|---|
| Vane nose circle | 271.4 mm, 1.06 of the rim | 236.5 mm |
| Flow there | 173 m/s at 11.1 deg | 224 m/s at 9.8 deg |
| Dynamic pressure | 175 bar | 110 bar |
| Throat, each of 15 | 11.95 x 11.45 mm | 9.13 x 8.61 mm |
| Vane exit circle | 338 mm | 294 mm |
| Area ratio 1.9 opens at | 5.4 deg full angle | 4.4 deg |
| Volute throat | 96.0 mm bore at 45 m/s | 75.0 mm at 55 m/s |

A third of the rise is still speed when the liquid leaves the impeller. If the vanes stall, 175 bar are lost, and the preburners get none of it. A throat close to square resists stall; the old 11 vanes gave 16.3 x 11.5. The radial gap from rim to nose, 6 % of radius, is a bargain between efficiency and shaking: at 3 % the pressure pulse on both edges about doubles (rule of thumb, assumed).

The volute keeps r c_u constant, so its section grows linearly with angle. The tongue stands 10 mm outside the vanes, has a nose of 2 mm, and lies in the lee of a vane, never opposite a gap. The scroll leans toward the inlet (-z) so that the studs of the back cover pass behind it. SP-8109 p. 77 wants the tongue compressed at its surface; that is where scrolls crack ([SP-8109](https://ntrs.nasa.gov/citations/19740020848)).

## 4. Axial balance

The sum for the oxygen rotor, full speed, kN. The table gets 863 (`Fax_p_O`) and 352 (`Fax_t_O`) in one line each; ours agrees.

| Away from the inlet | | Toward the inlet | |
|---|---|---|---|
| tank pressure on the inducer | 49 | turbine blades | 166 |
| inducer rise and front shroud | 802 | wheel rim | 46 |
| turning of the stream | 7 | shaft end | 116 |
| | | drain side of the runner | 161 |
| **sum** | **858** | **sum** | **490** |

The piston holds the difference, 368 kN: the weight of 37 small cars, 37.5 tonnes. A pair of ball bearings of this size holds 3. If the piston fails, the bearings fail, then the wheel or the impeller rubs.

**How the piston works, and why the lands lie on opposite faces.** High pressure liquid from the rim passes the first gap, fills the chamber behind the runner, and leaves by the second gap further in. When the rotor drifts toward the turbine, the first gap must open and the second must close. The chamber pressure then rises and pushes back. So the rim ring OTP-S04 stands in front of the runner and faces the turbine, and the inner ring OTP-S05 stands behind it and faces the inlet. SP-8109 p. 56, figure 32(a), shows this series flow. Put both rings on one side and both gaps grow together: the pressure ratio hardly moves, and the rotor has no place where it wants to stay.

| Quantity | Oxygen | Methane |
|---|---|---|
| Lands, diameter | 244 and 190 mm | 213 and 180 mm |
| Supply, chamber, drain | 402, 200, 68 bar | 578, 469, 355 bar |
| Place between drain and supply | 0.36 (`x_bp_O`) | 0.43 (`x_bp_F`) |
| Gaps at rest point, sum | 0.080 and 0.127, 0.207 mm | 0.080 and 0.093, 0.173 mm |
| Range of force | 623 kN (`Fcap_O`) | 229 kN (`Fcap_F`) |
| Stiffness at the rest point | 6.0 GN/m | 2.6 GN/m |
| Axial frequency, shaft speed | 1,850 Hz, 367 Hz | 1,470 Hz, 533 Hz |
| Leak | 8.1 kg/s (`leak_bp_O`) | 3.3 kg/s (`leak_bp_F`) |
| Spare toward turbine and inlet | 153 and 100 % | 96 and 100 % |

SP-8109 p. 85 asks for 100 % of spare in both directions. Methane misses it by 4 points on one side.

**How sure.** 600 draws with the static share of the rise from 0.62 to 0.80, the side-room swirl from 0.35 to 0.60, and the rotor share of the turbine drop from 0.40 to 0.60:

- Oxygen: the rest point lies between 0.26 and 0.45 in 90 of 100. It never leaves 0.1 to 0.9.
- Methane: between 0.25 and 0.76, and 1 draw in 100 leaves the working range. Its worst enemy is the turbine: if the rotor takes 0.4 of the drop instead of 0.5, the rest point moves by 0.24.

So the reaction of the methane turbine is a number the pump people must sign.

**Decisions.** Range over leak: smaller gaps save oxygen and rub sooner. 0.08 mm is what silver on a 247 mm runner can live with if the face wobbles less than 0.01. A fixed radial land at the rim, with only the inner gap moving, survives a wobble better but has a quarter of the stiffness (1.39 and 0.73 GN/m); it is the runner-up. Opposed impellers would cancel the methane thrust and need another crossover. A plain thrust bearing cannot carry it.

**Runner.** A flat disc sees 563 MPa at its bore and 745 at 115 %. With a hub 26 mm thick, thinning to 7 mm at the rim, it sees 359 and 474 against 860. Its bore still grows by 70 um on radius, so no cylinder can centre it: the face teeth do. Methane, alloy 718, 26 to 6 mm: 517 and 684 against 1,170 MPa.

**Return lines.** 8 kg/s through two lines need 18 mm bore each (14 m/s). The first draft gave 12: 31 m/s, 5.5 bar of dynamic pressure, about 11 bar with entry, two bends and exit. Each 10 bar more at the drain moves the rest point by 0.04.

## 5. Shaft, stack, teeth, bolt

**One way in.** The shaft enters the bearing housing from the hot side. Everything it passes must be larger than everything that went before.

| Seat | Oxygen, mm | Methane, mm |
|---|---|---|
| Inducer | teeth on the impeller hub; bolt M28 and nose nut | spigot 31 |
| Impeller, pump side | teeth 70 outside, 32 inside | impeller 1 on 48 |
| Pump-end bearings | 71 | 50 |
| Between | 72 | impeller 2 on 51, then 52 |
| Turbine-end bearings | 73, shoulder on the hot side | 53, shoulder on the hot side |
| Seal sleeve | 84 | 70 |
| Flange for the wheel | 104 | 88 |
| Bore for the bolt | 30 | 22 |

The price: bearing bore times speed rises to 1.56 and 1.61 million (oxygen), 1.60 and 1.70 (methane). NASA ran 57 mm pump bearings with silicon nitride balls at 1.7 million ([NASA](https://ntrs.nasa.gov/citations/20100023061)). The bolt bore costs nothing: shear in the shaft is 150 MPa (`tau_shaft_O`) at 72/30 against 159 at the first draft's 70/18, because the middle of a round bar carries almost no torque. Methane pays more: 271 MPa (`tau_shaft_F`) at 52/22, where aged 718 yields in shear above 600.

One nut at the pump end clamps both oxygen bearing pairs against the hot shoulder, through a distance sleeve (OTP-R23) between them. The old nut sat where no spanner reaches. The sleeve is the most precise simple part of the pump: a tilt of its faces by 5 um tilts an inner ring by the same amount and the balls run on one shoulder of the race.

**Face teeth.** SP-8101 p. 91 sizes them by D = (T/9.03e6)^(1/3): 105 mm for oxygen, 92 for methane ([SP-8101](https://ntrs.nasa.gov/citations/19740006328)). The first draft had 76 and 62.

| Joint | Teeth outside/inside, flank | Tangential | Shear | Parting force, dry | What closes it |
|---|---|---|---|---|---|
| Oxygen wheel, first draft | 76/57, 30 deg | 312 kN | 314 MPa | 180 kN | bolt M18, 90 kN |
| Oxygen wheel, now | 104/78, 30 deg | 234 kN | 126 MPa | 135 kN | bolt M28, 231 kN; gas push 352 kN |
| Oxygen impeller, now | 70/32, 20 deg | 418 kN | 275 MPa | 152 kN | the same bolt; impeller push 334 kN |
| Methane wheels, first draft | 62/46, 30 deg | 261 kN | 385 MPa | 151 kN | bolt M14, 81 kN |
| Methane wheels, now | 88/66, 30 deg | 188 kN | 142 MPa | 109 kN | bolt M20, 177 kN; gas push 354 kN |

SP-8101 wants a bolt of 1.5 to 2 times the parting force. The oxygen bolt gives 1.71 (`cf_wheel_O`) at the wheel and 1.52 (`cf_imp_O`) at the impeller, the methane bolt 1.62 (`cf_F`), each by its own preload and without the gas. The last draft had M26 and M16, which gave 1.3 and 1.03 and leaned on the gas push; push and torque both grow with the square of speed, but a load that comes without the flow would have parted the teeth. The impeller teeth stay under the size SP-8101 asks for, since they must pass a 71 mm bearing. Their shear of 275 MPa stands against 496 in cold K-500, a factor of 1.9 where the wheel, hot, has 3. That is the weakest joint of the oxygen rotor.

Why not splines for oxygen: a spline moves a little under load in every turn. SP-8101 p. 49 names fretting splines in liquid oxygen as an ignition source and allows them only with tight pilots and firm axial clamping. Ours would press 176 MPa on half the teeth. Teeth on a face are shut by force, centre themselves, and let hub and shaft shrink apart. Splines are kept in methane, where a sleeve of 718 with dry film drives soft titanium: 194 MPa on 30 teeth of module 1.5.

Runner-up for the hot end: wheel and shaft from one forging. It deletes four parts and makes a cracked blade cost a shaft. We keep the joint, since this machine shall come apart.

## 6. Bearings, dampers and motion

### 6.1 Ball bearings

| Quantity | Oxygen, bores 71 / 73 | Methane, 50 / 53 |
|---|---|---|
| Balls in each row, silicon nitride | 13 of 11 mm | 12 / 13 of 9 mm |
| Pitch circle | 93.5 / 95.5 mm | 67.5 / 70.5 mm |
| Cage speed | 9,800 rpm | 14,000 rpm |
| Pull of one ball on the outer race | 110 N | 89 N |
| Peak contact at 1.5 kN axial, 1 kN radial | 2.17 GPa inner, 1.88 outer | 2.57, 2.17 |
| Peak contact at 3 kN and 3 kN | 2.98 GPa | 3.53 GPa |
| Heat in a pair | 18 to 20 kW, nearly all churning | 5 to 7 kW |
| Flow through both pairs in turn, warming | 2.2 kg/s, 10 K | 0.85 kg/s, 4 K |

Angular contact at 22 degrees, back to back in preloaded pairs, races of nitrogen-bearing stainless steel. The SSME work accepts 2.5 to 2.6 GPa for service and tested to about 3.4 ([NASA](https://ntrs.nasa.gov/citations/20100023061)). So the methane pairs are safe only while the damper rings carry the side load.

- **Silicon nitride balls** weigh 40 % of steel. The outer race sees 110 N where steel would give 270. They do not weld to the race when the film fails, and oxygen does not burn them. NASA measured 40 times the running time. The price: they insulate the rotor. Stray charge then jumps through the bearing or a seal and pits it. The rotor needs an earthing contact, and nobody has published one that lives in liquid oxygen at 22,000 rpm. Open.
- **Fit.** The inner rings lose 67 um (`loss_fit_O`) of grip by cold and speed; they go on with 74 um (`fit_brg_O`) at least.
- **Cooling between cage and inner ring,** by a jet ring, since liquid thrown at the outside never reaches the inner race. The room must stay above the critical pressure of oxygen, 50 bar, or the coolant boils in the contact. It does: 68 bar or more.
- **Hydrostatic bearings alone** are the elegant way and the runner-up. A NASA oxygen turbopump with silver-plated ones on a K-500 shaft took 14 rubbing starts ([NASA](https://ntrs.nasa.gov/citations/19930021850)). At 44 kg the rotor needs either a proven lift-off or balls. We take balls and let liquid do the work at speed.

### 6.2 Damper rings

The front wear ring of each impeller is a bearing. On the oxygen side it is 65 mm (`L_ring_O`) long, 180 mm across, with 0.15 mm of gap, rough bore, smooth runner. A pattern of holes slows the liquid that runs round with the shaft. That matters because this swirl pushes the rotor sideways to its own offset and feeds whirl.

Our method is bulk flow after Black and Childs. Tested on four published seals of the SSME preburner pump ([NASA](https://ntrs.nasa.gov/citations/19850018583), tables 1 and 2):

| Seal | Stiffness, published / ours, MN/m | Damping, kN s/m | Leak, kg/s |
|---|---|---|---|
| inlet, damping | 18.6 / 21.3 | 10.0 / 9.8 | 2.35 / 2.35 |
| inlet, smooth | 26.4 / 28.9 | 9.3 / 11.2 | 3.58 / 3.58 |
| outlet, damping | 78.3 / 90.6 | 68.0 / 60.3 | 2.31 / 2.30 |
| outlet, smooth | 163.7 / 176.9 | 52.9 / 57.2 | 3.86 / 3.86 |

That is one published prediction checked by ours; NASA's figures are themselves calculated, and we put NASA's swirl ratio in. We take 20 % as the error of both columns.

For our rings it gives:

| Ring | Length, gap | Stiffness | Damping | Swirl term | Leak |
|---|---|---|---|---|---|
| Oxygen, first draft | 40, 0.15 mm | 130 MN/m | 194 kN s/m | 129 MN/m | 5.1 kg/s |
| Oxygen, second draft | 55, 0.15 mm | 109 | 404 | 289 | 4.0 |
| Oxygen, now | 65, 0.15 mm | 92 | 612 | 450 | 3.6 |
| Oxygen, now, gap doubled | 65, 0.30 mm | 156 | 247 | 142 | 13.5 |
| Methane, each | 44, 0.12 mm | 74 | 139 | 141 | 1.4 |

The first draft had 202 and 142 MN/m, leaks of 8.2 and 2.6 kg/s and 324 bar across the oxygen ring; the impeller gives 255 to 282. **The stiffness is half of what its critical speeds were built on.** The table now carries 93 MN/m (`k_seal_O`) and 76 MN/m (`k_seal_F`). The damping is what saves the design, and a sum without damping cannot see it.

**The gap on the bench is twice the gap at speed.** The land under the ring is a turning skirt. As a free ring it grows by rho u^2 R/E: 8,440 x 207^2 x 90/179e9 = 0.182 mm on radius, more than the gap. Near the shroud it grows by 0.07, over the rest by 0.14 to 0.19. So the bore is cut 0.30 mm wide of the skirt on radius (oxygen) and 0.32 (methane, where cold closes another 0.04), with a cone of 0.12 mm in the first 20 mm that speed takes out. A drawing that shows 0.15 mm at rest shows a pump that seizes. If the growth is wrong by a fifth, the running gap is wrong by a fifth, and the leak by a third.

### 6.3 Stability

Forward modes at full speed, with ring, impeller side forces and turbine tip force. A positive log decrement dies out. Below 0.1 is trouble, above 0.3 is comfort (common practice, assumed).

| Rotor | Case | Pump-end mode | Wheel mode | Next |
|---|---|---|---|---|
| Oxygen | first draft | 8,900 rpm, +4.8 | 14,930 rpm, **-0.05** | 48,970, +0.08 |
| Oxygen | today, no bush | 7,240, +0.7 | 10,420, **-0.29** | 46,060, +0.07 |
| Oxygen | today, with bush | 7,200, +0.8 | 16,470, **+4.1** | 45,270, +0.34 |
| Oxygen | with bush, all gaps doubled | 7,770, +4.6 | 19,110, +1.8 | 45,990, +0.22 |
| Methane | first draft | 11,690, +3.4 | 14,950, **-0.12** | 28,230, +4.6 |
| Methane | today, no bush | 10,940, +1.3 | 10,820, **-0.36** | 19,040, +6.0 |
| Methane | today, with bush | 10,620, +1.3 | 17,920, **+0.76** | 17,240, +6.8 |
| Methane | with bush, all gaps doubled | 13,600, +4.7 | 17,010, +0.44 | 35,830, +2.5 |

With the bush and all side drives of turbine and impellers tripled, the wheel modes stay at +3.2 and +0.38; methane with doubled gaps as well comes down to +0.02. That is the edge of the methane rotor.

The reason is geometry. The wheel hung 95 mm beyond its bearing in the first draft, 115 mm now, and swings while the pump end stands still. A damper at the pump end sits on the still point of that swing and cannot touch it. Ball bearings damp next to nothing (1.5 kN s/m assumed). The leaning gas over the blade tips pushes sideways with 2.7 MN/m (Alford's force, coefficient 1.5 assumed). Drive beats damping.

**The damper bush (OTP-S11, FTP-S16).** A silver-lined bush of 84 mm on the seal sleeve, two lands with a groove between, fed with filtered liquid from the discharge. It does three jobs:

1. It damps the wheel: 135 MN/m and 115 kN s/m together (oxygen), 99 and 52 (methane).
2. The long land (30 mm, 0.10 mm) sends 2.2 kg/s of cold oxygen into the bearing room. That is the coolant.
3. The short land (12 mm) and the hot labyrinth send 2.0 kg/s outward. That is the barrier against steam.

Wheel orbit for 5 um of mass offset in wheel and impeller together: 92 um at 13,750 rpm without the bush, never above 5 um with it. Alternatives weighed: a squeeze film round the bearing (liquid oxygen is thinner than water and gives little), dry friction dampers (wear, and wear in oxygen is heat), a bearing outboard of the wheel (in 600 K gas), a stiffer shaft (moves the mode, adds no damping).

**What it costs.** Oxygen circulation: ring 3.6, piston 8.0, bush 2.2 + 2.0, sum 15.8 of the 19.1 kg/s allowed. Methane: rings 2.9, piston 3.1, bush 0.85 + 1.07, interstage bush 0.92, sum 8.8 of 9.0. Drag on the oxygen side: ring 342, bush 19, bearings 38 kW, 1.6 % of the shaft power where the first draft allowed 1 %; the table now says 1.5 (`f_mech` 0.015).

### 6.4 Side loads

SP-8052 p. 71 takes the side load of an inducer in cavitation as 30 % of its axial load: 27 kN for oxygen. With the 40 mm ring of the first draft that alone uses 173 um of a 150 um gap. The ring touches. The second draft had 55 mm and cleared by 19 um of the nominal gap, and by nothing at the low edge of the gap's tolerance. With 65 mm the ring moves 75 um under the inducer's load, 15 under 8 kN on the impeller, and 90 um (0.0897 mm (`x_ring_O`)) under both. The least gap is 0.12 mm (`cmin_ring_O`), so 0.030 mm (`cl_ring_O`) stay open in the worst engine at the rule load. **That row is the pass mark.**

We also set a target for the inducer: at most 13 kN of side load, 15 % of its axial load, so that two thirds of the gap stay free. It is a wish to whoever computes the vapour and is credited nowhere. Methane: 9.4 and 6 kN move its first ring, 55 mm (`L_ring1_F`) long, by 0.0687 mm (`x_ring_F`) of a least gap of 0.10.

**Softer carriers.** At the rule load the pump-end ball pair of the oxygen shaft moves 58 um and carries 2.3 kN on carriers of 40 MN/m (`k_sup_O`); with the 80 MN/m of the first draft it carried 5.1 kN, more than its contact likes. The bearing stop therefore closes at 0.08 mm (`cmin_brg_O`) and not at 0.06. The rotor stays calm: +4.1 at the wheel mode. Methane the same with 60 MN/m (`k_sup_F`) in place of 110: +0.76. The first draft wanted stiff carriers for a critical speed that the damping has removed.

### 6.5 Balance

Grade G 2.5 means 1.09 um of offset (oxygen) and 0.75 um (methane), 48 and 23 g mm on the whole rotor, and about 250 N turning at full speed. The rotor must repeat this after it has been taken apart and put back, which is why it goes together on teeth and not on cylinders. SP-8101 p. 89 advises to grind metal away on oxygen rotors and to drill no holes, since holes keep chips. The first draft had 12 screwed plugs. We keep plugs in the hot wheel hub and take metal off a ring on the impeller back and the runner rim.

### 6.6 Campbell

| Excitation | Oxygen, Hz | Methane, Hz |
|---|---|---|
| Shaft speed, twice | 367, 733 | 533, 1,067 |
| Full blades, rim blades | 2,200, 4,400 | 3,200, 6,400 |
| Diffuser vanes on the impeller | 5,500 | 8,000 |
| Turbine vanes on the blades | 13,570 (37 vanes) | 22,930 (43), 19,730 (37) |
| Blade, first bending at speed | 6,623 (18.1 per turn) | 7,869 (14.8), 5,402 (10.1) |
| Room between orders at the blade mode | 0.3 % to order 18 | 1.7 % to 15, 1.3 % to 10 |

First bending comes from a beam with 20 % taken off for the soft root. That is good to 15 %, so today nobody can say that no order meets the blade. What we can do is leave nothing upstream or downstream that repeats within 15 % of the tone: 15.4 to 20.8 times a turn in the oxygen turbine, 12.5 to 17.0 at the first methane wheel, 8.6 to 11.6 at the second. `build_tables.py` counts vanes, flames and cold posts against these bands. The oxygen-rich preburner had a ring of 18 flames, at 6,600 Hz exactly on the blade; its rings are now 6, 8, 22 and 24. That holds only while the blade is as drawn: the tone moves with every change of its height, and the 250 bar engine needs its own rings. The exhaust struts are 13 (oxygen) and 17 (methane), and 17 lies just above the band of the first methane wheel, so nobody makes it 16 without a sum. The wheel disc needs a modal sum on the solid. Its dangerous match is a pattern of 8 diameters at 13.6 kHz (37 vanes, 29 blades).

## 7. Turbines

### 7.1 Triangles

One repeating formula set: axial speed phi u, half reaction, loading psi = work/u^2.

| Quantity | Oxygen | Methane, each of two |
|---|---|---|
| Gas | 361.5 kg/s (`m_tO`), 451 (`p_O5`) to 260 bar (`p_O6`), 600 K | 123.5 kg/s (`m_tF`), 460 (`p_F7`) to 346 to 260 bar (`p_F8`), 875 K |
| Density in, out | 252 (`rho_O5`), 174 kg/m3 (`rho_O6`) | 94 (`rho_F7`), 60 kg/m3 (`rho_F8`) |
| Blade speed at mid height | 260.8 m/s | 308.6 m/s |
| Flow coefficient, loading | 0.45, 1.02 | 0.45, 1.06 |
| Vane exit | 288 m/s at 65.9 deg | 346 m/s at 66.3 deg |
| Blade in, out | 1.0, 65.9 deg | 3.5, 66.3 deg |
| Swirl left | -2 m/s | -8 m/s |
| Mach number | 0.52 | 0.42 |
| Blade height | 24.9 mm (`h_bl_O`) | 20.3, 25.4 mm (`h_bl_F`) |
| Gas force on one blade, round and down | 3.25, 5.83 kN | 1.27, 2.17 and 1.36, 2.17 kN |

The gas is as dense as a quarter of water. Hence low speeds, short blades and great bending. Each oxygen blade is 25 mm tall and carries 680 kg.

Swirl after the wheel is nearly zero, so the deswirl vanes had nothing to do. They become straight struts that tie the casing. Half reaction splits the drop evenly, which helps the balance piston; an impulse stage would unload the wheel's face but turn the gas through some 130 degrees and lose a few points (judgement). A second oxygen stage would gain a few points and add a wheel to a rotor that already struggles with its overhang.

### 7.2 How many blades

Pitch over chord is bound by the Zweifel number: Zw = 2 (s/cx) cos^2(b2) (tan b1 + tan b2). At equal Zw, chord grows with pitch, and bending falls about with the inverse square of the blade count.

| Oxygen blades | Axial chord | Zw, thickness | Root bending, tip free, pulled side | First bending |
|---|---|---|---|---|
| 43, first draft | 14.6 mm | 0.85, 20 % | 2,259 MPa | 3,470 Hz |
| 43, thick | 17.7 | 0.70, 24 % | 1,030 | 4,535 |
| 37 | 20.6 | 0.70, 24 % | 774 | 5,236 |
| 31 | 24.6 | 0.70, 24 % | 551 | 6,209 |
| **29** | **26.3** | **0.70, 24 %** | **485** | **6,623** |
| 23 | 27.3 | 0.85, 20 % | 692 | 6,295 |

Add 126 MPa (`s_bl_O`) of pull. 29 blades upright: 611 MPa against a yield of 641, a margin of 1.05 where 1.25 is asked. **Lean closes the case.** If the middle of mass of the blade stands 1.5 mm off the root's, against the gas force, the pull of 21 kN bends it back: 32 of 83 N m. The root sees 426 MPa. The pushed side sees more, 540 before the pull relieves it. Both load and relief grow with the square of speed, so the balance holds from standstill to full speed. The lean is part of the drawing, not a trimming.

Methane: 31 and 29 blades, lean 0.6 mm, 364 and 403 MPa (494 and 557 upright), against about 630 in Haynes 282 at 875 K. The 47 and 53 thin blades of the first draft would see 1,600 and 2,400. Vane counts that go with them: 37 before 29 (8 lobes), 43 before 31 (12 lobes). 31 before 29 would give 2 lobes, the easiest wheel shape to shake.

What would overturn this: a section drawn by a flow calculation has its own thickness. The table says how much metal the root needs, whatever its outline. Below 160 mm2 and 660 mm4 the oxygen blade fails.

A tip shroud would guide the tips (323 instead of 485 MPa) and save leakage. It adds pull and the best place to catch dust and rub in oxygen-rich gas. Open tips with silver above them are the safer metal choice. For methane a shroud is the next thing to try.

### 7.3 Wheels

The hub is solid, with a bolt hole and no other bore. Screening by a thin-disc solver (a flat disc agrees with the closed form within 0.2 %).

| Case | Oxygen, K-500 | Methane 1 / 2, Haynes 282 |
|---|---|---|
| Bore at full speed, rim 120 / 100 K hotter | 371 MPa | 444 / 463 |
| Edge of a balance hole | 448 | 507 / 545 |
| Edge of a hole at 115 % | 539 | 625 / 675 |
| Yield hot | 641 (`Sy_K500_hot`) | about 630 |
| Mean hoop at speed | 152 | 201 / 214 |
| Burst over running speed | 2.3 | 1.9 (0.85 of 960 MPa) |
| Rim when the gas is gone and it is 150 K colder | +291 MPa | |

[SP-8110](https://ntrs.nasa.gov/citations/19740026132) p. 109 asks for yield above 105 % and burst above 120 % of the highest speed. The oxygen wheel passes. The methane wheels yield at the hole edge at 115 %, in a spot; they pass the book and miss our own rule. Fix in the solid: a web ring 3 mm thicker round the holes, and a rounded edge of 1 mm. Aim: below 600 at 115 %.

### 7.4 Gap over the blades

0.55 mm (`tip_O`) for oxygen, 2.1 % of the blade height; 0.35 mm (`tip_F`) for methane. SP-8110 p. 42 lists 0.7 to 0.8 % for pumps in fuel. Every 0.1 mm costs the oxygen turbine about 0.7 points of efficiency (assumed from 1.8 points for each per cent of height), 0.2 MW. We pay nearly four points for not touching.

How the gap moves, from room temperature: the wheel grows 0.06 mm by speed and the housing opens 0.18 mm by pressure. A thick housing warms slower than the wheel; the gap shrinks by at most 0.03 mm (oxygen) and 0.16 mm (methane) and ends 0.11 and 0.07 mm wider. A thin shroud ring on radial keys, free of the housing, follows the blade: never less than -0.04 and -0.06 mm. Decision: methane gets the free ring, oxygen the housing. The cold gap to draw is 0.45 mm for oxygen and 0.40 for methane.

## 8. Seals, heat and the line between cold and hot

| Seal | Kind | Gap, radial | Flow | Why this kind |
|---|---|---|---|---|
| Impeller front | hole-pattern damper ring | 0.15 / 0.12 mm running, 0.30 / 0.32 at rest | 4.0 / 1.4 each | bearing first, seal second |
| Piston lands | face gaps | 0.08 and up | 8.0 / 3.1 | they are the control |
| Piston drain | labyrinth, 84 mm, 7 teeth | 0.13 | 1.5, part of the coolant | keeps the bearing room above the drain |
| Methane interstage | smooth bush, 66 mm | 0.11 | 0.92 | half the head, and coolant for the pump-end pair |
| Damper bush | two hole-pattern lands | 0.10 / 0.09 | 4.2 / 1.9 | section 6.3 |
| Hot labyrinth | stepped, 6 teeth | 0.13 / 0.11 | 2.0 / 1.1 outward | may touch, sheds heat outward |
| Methane lift-off | carbon face on a bellows | shut or 0.8 | none when shut | tightness at rest |
| Dome labyrinth | over the wheel | 0.2 to 0.3 | | separates inlet gas from hub |

**Why the drain labyrinth moved to the shaft diameter.** The bearing room stands near 150 bar, set by the return line L10. At 160 mm the labyrinth would pass 4.3 kg/s from it, and the room would push on a ring 38 mm wide with 120 kN that no balance sum contains. At 84 mm the push is nil and the flow, with 7 teeth, 1.5.

**Labyrinth, floating ring, face seal.** [SP-8121](https://ntrs.nasa.gov/citations/19780022641): a labyrinth leaks about five times as much as a floating ring; rubbing face seals end near 500 psi and 500 ft/s for a few hours. Ours run at 97 m/s (320 ft/s) and 250 bar. A floating ring between the hot labyrinth and the bush would save about 1.5 kg/s. It adds a part that slides on silver in oxygen for its whole life. We leave it out and pay. A carbon face seal has no place in oxygen at all.

**Steam.** The oxygen-rich gas is 5 mol % water. It condenses below 465 K (`T_dew_O`) and freezes on anything cold. If 0.82 kg/s leaked inward, 23 g of ice would arrive in the bearing room every second, with 0.37 MW of heat. The coolant would leave the dense state (oxygen loses most of its density near 160 K at 68 bar). So the direction of that leak is the first thing to check, on every wear state: it points outward while the groove of the bush stands above 257 bar.

**Thermal dam.** Between a bearing room at 95 K and an exhaust casing at 530 K stands a double cone of thin metal: 180 mm across, 2.5 mm thick, 40 mm long. It carries 0.5 kW, nothing. The two ends differ by 0.54 mm in radius and the shell bends by 143 MPa. Methane, 156 mm, 2 mm, 36 mm: 0.74 mm and 239 MPa. Shorter is worse, thicker is worse. Dry gas keeps ice out of the space between the walls. The flanges stay round because six radial pins hold them on centre and let them slide: 0.62 mm on 205 mm.

**The shaft has the same step and no dam.** Bush at 110 K, wheel hub at 500 K, 40 mm apart. The bush cools the sleeve, not the shaft. Between them the gradient is about 10 K/mm. For each 100 K between skin and core of one section the skin sees E a dT/(2(1-nu)) = 190 MPa before any notch. It needs a heat and strain sum on the solid before anything else on the hot end is believed.

## 9. Casings and joints

**Walls.** Volute throat at overload, 639 bar on 96 mm (the 90 percent mark is now 660: 7.5 mm), 467 MPa allowed: 7.2 mm. Methane, 751 bar on 75 mm, 560 MPa: 5.5 mm. Oxygen exhaust collector, 301 bar at 540 K: 8.3 mm. Turbine housing, 514 bar on 267 mm: 21.6 mm. A scroll is open on its inside, and there the vanes hold it.

**Vanes as ties.** The liquid in the vane row forces its walls apart: 639 bar x (338^2 - 271^2) pi/4 = 2.05 MN. Fifteen vanes of 60 x 6 mm carry 379 MPa, 81 % of what we allow. Eleven would carry 517. Methane: 1.81 MN, 15 vanes of 54 x 5 mm, 448 MPa, 80 %. SP-8109 p. 77 says the same of high pressure volutes: the vanes are the main structure, and the load must not pass through their leading edges. So the vane is full thickness from 20 % of its length on, and has a fillet of 3 mm to both walls. No stud, no hole, no screw head in this passage.

The casing is then one hollow body that no tool can reach inside, except through the volute throat and the bore of 264 mm. That is a printed or cast part with an inside finish of its own, and the vane roots must be looked at by CT. If the wall of K-500 is too thick for the available rays (more than about 80 mm of nickel alloy on the way), a vane root crack stays unseen. That is the chief doubt about making it.

**Studs.**

| Joint | Seal circle | Opens with, at overload | Studs hold | Factor |
|---|---|---|---|---|
| Oxygen, cover to casing | 290 mm | 4.22 MN | 24 x M24, 5.67 MN | 1.34 |
| Methane, cover to second casing | 252 mm | 3.75 MN | 22 x M24, 5.20 MN | 1.39 |
| Methane, barrel to second casing | 312 mm | 3.18 MN | 24 x M22, 4.87 MN | 1.53 |

These sums put full discharge pressure at overload on the whole seal circle. The table uses 0.8 of the rise at working pressure, 2,973 kN (`Fs_pO`), and gets 1.95. The truth lies between, since the cover sees rim pressure near the vanes and piston pressure further in. We want 1.4 (`SF_sep`) on the hard sum; the first row misses it by 4 %. Had we put the seal outside the vanes (352 mm), 30 studs M27 on a circle of 438 mm would have been needed. That is why the cover plugs a hole inside the vane row.

Take out one stud of 24 and the factor falls to 1.28, two apart to 1.23. Six, evenly spread, bring it to 1.0. Two side by side are worse than six apart: the flange must bridge 145 mm, and the seal there opens first. Spring-back of the metal ring is 0.1 to 0.2 mm (class value), so flange stiffness, not bolt strength, decides tightness.

**Methane barrel.** The crossover carries the diffuser and return vanes of stage one and holds the pump-end bearing. As a cartridge inside a barrel it sees only the pressure difference of its own passages. The barrel sees 416 bar at overload. The flange needs a radius of 211 mm; the envelope allows 203. For this the crossover must shrink to 300 mm outside.

**Cold and hot.** Studs of 718 shrink less than K-500 (0.216 against 0.23 %): 17 um over 120 mm, 28 of 670 MPa lost. Small. The dangerous pairs are titanium in 718, nickel liners in K-500, and any plastic: Kel-F shrinks about 1 % (assumed) and must be held by its shape.

**Load path.** The pump hangs from its hot flange and one lug. Pipe forces and launch shaking go through the exhaust casing; the volute carries no engine load. Turbine vanes and diffuser take the torque of 10.4 kN m in opposite senses, so the mount sees only changes of it.

## 10. Metals and rubs

The rules for oxygen are in HB 4. Here is what they mean in this pump.

| Place | Metal | Why, and what it is not |
|---|---|---|
| Everything that oxygen-rich gas touches | Monel K-500, nickel 200, silver | K-500 rods, lit at one end, did not go on burning at 689 bar, the limit of the test ([NASA](https://ntrs.nasa.gov/citations/20100021068)). Alloy 718 went on at 69 bar (HB 4) |
| Casings, shaft, impeller in liquid oxygen | K-500 | one alloy, one shrinkage; an aluminium or 718 impeller is lighter and less forgiving |
| Seal faces | silver on K-500 | soft, conducts heat, does not light |
| Races, balls | nitrogen steel, silicon nitride | the only steel in the oxygen pump: small, wet, watched |
| Methane impellers | Ti-5Al-2.5Sn ELI | stays tough in the cold; never near oxygen |
| Methane wheels | Haynes 282 or Waspaloy | holds 630 MPa of yield to 900 K |
| Methane shaft, casings | alloy 718 | |

**The rub.** A blade tip runs at 287 m/s. Friction lights K-500 near 1,550 K (`T_rub_K500`) in the contact, measured only to 242 bar and 22 m/s ([par.nsf.gov](https://par.nsf.gov/servlets/purl/10647813)). Nobody outside the makers has published a rub at our speed, pressure and temperature. Our defence has four layers: a gap of 2 % of the blade, silver above the tips, dampers that keep the orbit under 10 um, and stops that touch before the blades do. 10 um is the orbit from mass out of balance at grade G 2.5; a steady side load moves the shaft as a whole, up to 90 um at the front ring (6.4). The order of touching is a design number: bearing stop 0.08 to 0.11 mm, bush 0.10 at the hot end, where the shaft moves 39 um, front ring 0.12 to 0.18, piston 0.08 axial, inducer 0.35, blades 0.45. Silver meets first, everywhere.

No thread, screw head, blind hole or sharp chip trap in liquid oxygen under pressure where another way exists. Where a screw must stand in oxygen it is wired, vented, and of K-500.

## 11. The parts, their drawings, and whether they can be made

Drawing language: datum A is the axis of the two bearing seats, B the hot shoulder, C a tooth or keyway for angle. Runout is total and measured with A on rollers. Ra in um. "Yes" means with machines on the market, not that it was tried.

| Part | Size and limits that matter | Surface | Can it be made as drawn? |
|---|---|---|---|
| OTP-R01 inducer | tip 162.1 -0.05; profile 0.10, edges 0.05; runout of tip 0.02 to teeth | 0.6 polished, along the flow | Yes. The channel between blades is about 25 mm wide and up to 57 deep: reachable. The edge of 0.02 mm is the hard part, to keep and to measure |
| OTP-R02 impeller | rim 258.9 mm (`D2_O`) -0.05; exit width 11.19 mm (`b2_O`) +-0.10; blade 0.15; faces 0.01 to teeth | 0.8 outside, 3.2 inside | Not by cutter alone: passages 11 mm high and 90 long, closed by a shroud. Printed or joined shroud. Allowable of printed K-500 cold is unknown in public |
| OTP-R03 shaft | seats 71, 73, limits 0.008; cylindricity 0.002; shoulders 0.003 to A; teeth index 0.005 | seats 0.2 | Yes. K-500 of 110 mm, a common size |
| OTP-R04 wheel | blade profile 0.05; lean 1.5 +-0.05; throat area of the ring 1 %; hub teeth 0.005; holes edge radius 1.0 | 0.4 blades, 0.8 disc | Yes. Between blades 26 mm deep in a gap of 9.9 mm: open enough. The tone of every blade has to be proved |
| OTP-R05 bolt | shank 25.4 (456 MPa at 231 kN), thread M28x1.5, rolled; length known to 0.01 | 0.4 | Yes |
| OTP-R17 runner | faces flat 0.003, parallel 0.005, wobble 0.005 to teeth | 0.2 silver, 20 um thick | Yes. Whether silver holds on a face at 281 m/s is not known in public |
| OTP-R23 distance sleeve | faces parallel 0.002 | 0.2 | Yes. The parallelism is the hard part |
| Bearings | class ABEC 7 or better; race 0.52 and 0.53 of ball; ball sets 0.13 um | 0.05 | Special order; race steel for these bores is made to order |
| OTP-B09, B10 carriers | 12 slotted beams; radial 40 MN/m +-10 %, methane 60 | slots 0.8, no recast layer | Yes. The stiffness has to be proved on every one |
| OTP-S01 damper ring | bore 180.50 +0.02 at rest, 65 long, cone 0.12 on radius; holes 1.6 mm wide, 1.2 deep, 60 % open | land 0.4 | Yes. Some 10,600 holes, and one burr spoils it |
| OTP-S04, S05 | face flat 0.003; height matched to the runner in pairs | silver 0.4 | Yes. S04 is a ring 9 mm thick, 264 across: it will not stay flat by itself |
| OTP-S11 bush | bore 84.24 +0.015; groove; 6 feeds of 5 mm | silver 0.4 | Yes |
| OTP-S07, S10 labyrinths | tooth tip 0.20, gap 0.13 +-0.02 | nickel 1.6 | Yes |
| OTP-H03 casing with vanes | vane throat area 2 %; bore 266.9 H7; flange flat 0.02 | wetted 3.2 or better | **Not until** somebody shows a sound K-500 body 440 mm across (some 60 kg, estimate) and its 15 vane roots inspected |
| OTP-H04 cover | plug 266.9 g6; ring pockets in one setting with the housing spigot 0.01 | 0.8 | Yes, forging |
| OTP-H06 bearing housing | bores 116 and 118 in one setting, on one line within 0.01 | 0.4 | Yes. The line of these bores is the pump |
| OTP-H07 exhaust casing | ports; struts 13; wall 9 +2 | wetted 6.3 | Not until printed K-500 is known at 540 K |
| OTP-H08, H12 housing, dome | hook 263 f7 | 1.6 | Yes |
| OTP-H09 thermal dam | walls 2.5 +-0.1; weld full depth | 1.6 | Yes. The weld root between two walls cannot be seen from inside |
| OTP-N01 vane ring | 37 vanes; throat 7.7 mm, area 1 % for the ring, 3 % for one | 0.8, nickel | Yes, though no cutter turns the inside corner |
| FTP-R02, R03 | as R02; rim 225.6 mm (`D2_F`); exit 8.55 and 8.41 mm (`b2_F`) +-0.08 | 0.8 / 3.2 | Titanium with a joined shroud. The strength of that joint is what is not public |
| FTP-R04 shaft | seats 50, 53 | 0.2 | Yes, 718. A bore of 22 mm over some 480 mm is 22 diameters deep: known practice, at its edge |
| FTP-R05, R06 wheels | as R04; holes 8 | 0.4 | Yes, Haynes 282 forging |
| FTP-H04 crossover | bearing bore 85 to spigot 330 within 0.015; vanes 15 and 9 | 3.2 | Printed 718 with ground bores: yes. Return passages seen by CT or borescope only |
| FTP-H08 casing | as OTP-H03, 718 | 3.2 | Yes, class shown in public 718 prints; size at the edge of machines |
| FTP-S10, S11 lift-off | carbon flat to 2 light bands; bellows welded | | Special order |
| Studs, nuts, washers | rolled thread after ageing; face 0.02 to thread | 1.6 | Yes, stock |
| Metal rings K01 to K07 | groove depth +-0.03, finish across the groove only in circles | 0.8 | Stock ring in alloy 718; special order in K-500 |

What a real part has and a sketch lacks: grinding runouts beside every ground shoulder, lifting threads in every casing over 15 kg, jacking threads in every tight flange, a pad to clamp by, part number and serial at the cold end, balance land with its limit line, borescope holes with plugs at the wheel and at the first bearing, tooth marks that let the stack go together one way only, a witness groove that shows wear on every silver land.

## 12. What visitors will ask, and where the answer sits

| Question | Answer in one line | Where |
|---|---|---|
| What holds the shaft up? | Balls at rest, liquid at speed. 93 MN/m (`k_seal_O`) of it stands in the gap of one ring | OTP-S01, OTP-B03 |
| Why does it not slide out with 87 tonnes on it? | The runner pushes back 37 tonnes, turbine, shaft end and drain the rest | OTP-R17 with the two gaps drawn 200 times too large |
| What if a gap wears to double? | It leaks nearly four times as much, stays stable, and the engine loses pressure | OTP-S01, slider |
| Why three blades below, twelve above, fifteen around, 29 on top? | sections 3.1, 3.2, 3.3, 7.2, each with its table | on each part |
| What breaks first? | The inducer edge or the front ring by side load; then a blade root | OTP-R01, OTP-R04 |
| Can oxygen and methane meet in here? | No. Each pump holds one propellant and its own gas | section cut |
| What stops steam? | Dry oxygen that always leaks the other way | OTP-S11 arrows |
| How does the wheel come off? | Preburner, dome, vane ring, nut, wheel. The pump end stays closed | order steps A14 to A16, backward |
| How does the impeller come off? | Inlet, inducer, casing with vanes, impeller. Then S04 frees the runner | A13 back to A10 |
| How do you know the ring sum is right? | Four published seals, within 16 % in stiffness | section 6.2 |
| What if it runs 15 % faster? | Every stress here x 1.32. Methane hole edges pass yield; nothing bursts | OTP-R04, FTP-R06 |
| One stud missing? | Factor 1.34 becomes 1.28 | OTP-F01 |
| Is this how the real ones look? | Nobody outside the makers knows. We name what we took from published books and what we invented | every part, `shape_published` |

## 13. What goes wrong, and what the eye catches

**Failures in the order in which we fear them.**

1. **Fire in the oxygen turbine** after a rub or a particle. Seen as: nothing left to see. Sign before: growing orbit, tip marks, silver on the vanes.
2. **Whirl.** A frequency below shaft speed appears, 0.4 to 0.7 of it, and grows within a second. Not cured by balancing. Causes: worn ring, worn bush, a swirl brake left out.
3. **Loss of axial control.** The runner face shows one bright ring. Causes: blocked return line, wrong shim, S04 in the wrong place, a cracked chamber wall.
4. **Bearing wear.** Balls lose diameter evenly, races turn blue, cage pockets go oval. Causes: side load, poor cooling, a stray current.
5. **Blade root cracks.** They start on the hollow side near the leading edge, at the fillet.
6. **Inducer edges** eaten by vapour, on the back of the blade 10 to 20 mm behind the edge.
7. **Vane roots and volute tongue.** The crack runs from the fillet along the wall. The first sign is a leak at the vented groove.
8. **Loose stack.** Balance changes from one assembly to the next. Causes: dirt in the teeth, a sleeve face out of parallel.

**What a trained eye looks at first.** Does every diameter let its neighbour pass? Is there a way in for the spanner? Are both lands of the piston on opposite faces? Where does each leak go, and which way? Is there a shoulder behind every bearing, a relief behind every shoulder? Does the tongue stand behind a vane? Do the flange, wall and studs look as if somebody added up 4 MN? Do wheel and blades look thick? They must, in gas a quarter as dense as water.

**What each sum hides, and what the drawing asks for because of it.** Judgement from the books, not data.

- A rotor that balances well once and badly after rebuilding has a face problem, not a balance problem. So every face of the stack has its own runout limit.
- The shim decides the pump. Its thickness follows from the measured stack, so the number on the drawing is a start.
- Two parts that look alike must not fit in each other's place. The 71 and 73 mm bearings have different outer diameters: 116 and 118.
- Teeth carry on more than half of each flank, on all of them, or the stiffness of the sum is not there.
- The thickness of a silver land is a mean over its face. A gauge reads the high spots.
- An eddy probe set on K-500 at room temperature lies in the cold: the metal turns magnetic below its Curie point. NASA saw it below about -200 F ([NASA](https://ntrs.nasa.gov/citations/19930021850), p. 25 of the file).
- Holes that somebody drills "for balance" in an oxygen part are the holes in which somebody else finds a chip.

## 14. How to know it is right, and where the frontier is

**Checks, each with a number.** They run on the solids; none needs an engine.

| # | Check | Pass |
|---|---|---|
| 1 | Every ring slides along the solid shaft from its own side, in the order of the list | no overlap, 0.3 mm free |
| 2 | Volume between the walls, filled from the inlet: comes out at the discharge, the piston drains and nowhere else | exact |
| 3 | Flow through the impeller: head and flow of a published pump first, then ours | 3 % there; 46.1 kJ/kg within 5 % here |
| 4 | Swirl behind the inducer below blade speed at every radius | c_u/u below 0.7 at the hub |
| 5 | Vapour on the inducer, tested on a published one | head falls by 3 % at 4.7 bar NPSP or lower (ours over 1.4) |
| 6 | Side load of the inducer | below 27 kN, the load every gap is sized for; 13 kN is the target |
| 7 | Side rooms by flow calculation: axial force | piston at 0.2 to 0.8 in every case |
| 8 | Two faces of the piston: d(force)/dz | negative over the whole travel, above 1 GN/m |
| 9 | Ring and bush by flow calculation, tested on the four seals of 6.2 | within 20 % |
| 10 | Log decrement, all modes to 1.2 times speed, gaps new and doubled, carriers 0.5 to 1.5 | above 0.3 |
| 11 | Orbit at full speed for G 2.5 | below 10 um at rings, 50 um at tips |
| 12 | Blade root, gas load from the flow sum | below 460 MPa in K-500 at 600 K; below 480 in Haynes 282 |
| 13 | Blade and disc tones on the solid against the orders of 6.6 | 5 % apart for the first three, or a stress sum that shows it lives |
| 14 | Wheel at 115 % | no yield at the hole edge; burst above 1.3 |
| 15 | Gap over the blades, warm-up included | above 0.30 mm oxygen, 0.15 methane |
| 16 | Hot labyrinth, new and worn | flow outward, above 0.3 kg/s |
| 17 | Shaft between bush and wheel, heat and strain | below 640 MPa cold side, 427 hot |
| 18 | Casing at overload, vane roots | below 467 MPa mean, 700 in the fillet |
| 19 | Stud factor, flange rotation at the seal | 1.4; opening below 0.05 mm |
| 20 | Mass from the solids | below 265 kg (`kg_OTP`) and 205 kg (`kg_FTP`) |

A test of the turbine method exists already: on a published stage, a blind calculation in this project met the flow in 7 of 7 points, the efficiency in 3 of 6 and the exit angle in 3 of 7. So efficiency from our flow sums is worth two points, not half a point.

**Where the frontier is.**

- **No ball bearings.** We found two pumps on record that ran on liquid alone: the SSME oxygen pump on its damper at least six times ([NASA](https://ntrs.nasa.gov/citations/19940029690)), and an 80,000 rpm oxygen pump that took 14 rubbing starts ([NASA](https://ntrs.nasa.gov/citations/19930021850)). A rotor of 44 kg on liquid only, for 20 flights, has not been published.
- **A stronger metal for oxygen-rich gas.** Hotter gas gains nothing at this pressure, says the balance. More strength at 600 K does: thinner blades, a smaller gap, a faster and smaller wheel. The patent alloys have no open rub data.
- **Printed casings with vanes that can be inspected.** The part is easy to draw. Proof that each root is whole is not.
- **Side forces in cavitation** by calculation. We found no published case that settles the force, only frequencies.
- **Thrust that nobody can measure.** Strain in the shaft of a running pump, sent out without wires, would replace half of section 4 by one number.
- **Suction specific speed above 12** without a boost pump: each point more allows 9 % more speed and a smaller pump.

## 15. Shared numbers that changed for this brief

All taken, some in another form; [RULINGS.md](RULINGS.md) says which.

| Symbol | First draft | Asked | Sum or reason |
|---|---|---|---|
| `n_dif_O`, `n_dif_F` | 11, 13 | 15, 15 | one-lobe pattern with 12 blades |
| `n_b_O`, `n_v_O` | 43, 31 | 29, 37 | root bending 1,030 to 485 MPa; 8 lobes |
| `n_b1_F`, `n_v1_F`, `n_b2_F`, `n_v2_F` | 47, 31, 53, 37 | 31, 43, 29, 37 | root bending 1,600 and 2,400 to 340 and 359 MPa before lean |
| `d_brg_O`, turbine end | 65 | 71 and 73 | the shaft must pass; DN 1.56 and 1.61 |
| `d_shaft_O`, `d_bore_O` | 70, 18 | 72, 28; now 72, 30 | as above; bolt M28 for 152 kN of parting force |
| `d_brg_F`, turbine end | 50 | 50 and 53 | DN 1.60 and 1.70 |
| `d_shaft_F`, `d_bore_F` | 56, 14 | 52, 16; now 52, 22 | the bearing must pass; bolt M20 |
| `z_brg_O_TE`, `z_brg_F_TE` | 130, 100 | 110, 85 | room for bush, labyrinth and flange |
| `d_hub_ind_O`, `d_hub_ind_F` | 52.6, 48.6 | 48, 46 at the inlet | larger than the hub at 0.30 x 162 = 48.6 |
| `L_ring_O`, first ring of `L_ring_F` | 40, 44 | 55, 55; now 65, 55 | both side loads must leave 0.03 mm of the least gap |
| `k_sup_O`, `k_sup_F` | 80, 110 | 40, 60 | halves the ball load, section 6.4 |
| `k_seal_O`, `k_seal_F` | 202, 142 | 109 (55 mm; 130 at 40), 74; now 92 at 65 mm | method of 6.2, tested within 16 % |
| pressure across the oxygen ring | 0.6 of the rise, 324 bar | 255 to 282 bar | from `R_imp` and swirl |
| `R_imp` | 0.72 | 0.67 to 0.72 | rim at 387 bar by the triangles; piston moves from 0.40 to 0.35 |
| `f_mech` | 0.010 | 0.015 | ring, bush and bearings take 347 kW |
| seal circle in the thrust sum | shaft + 6 | shaft + 14 | sleeve is 84 mm; 19 kN |
| methane pump casings, radius | 203 | 211 | barrel flange |
| return lines L12 | 12 mm | 18 mm | 14 m/s |
| nc1, nc2 | undamped | replace by log decrement | the damping of the ring is above critical |

Criticals without damping are 9,688 rpm (`nc1_O`) and 21,649 rpm (`nc2_O`) on the oxygen shaft, 10,263 rpm (`nc1_F`) and 31,588 rpm (`nc2_F`) on the methane shaft. They screen; they do not pass a rotor.

Thirteen steps of the building order changed with this. They place OTP-S04 and FTP-S04 between runner and impeller, let the shafts enter with their sleeves on, and close the methane pump with two sets of studs. The new parts are OTP-R23, OTP-S11, OTP-S12, OTP-F15, FTP-S16, FTP-S17 and FTP-F14 to F17. OTP-R10 and OTP-R22 are struck: teeth on the runner replace them.

## 16. What is weakest here

- **No solid exists.** Every stress above is a beam, ring or thin disc. The hub fillets, vane roots and tooth roots are where it will be decided.
- **The efficiencies are assumed.**
- **The side load of the oxygen inducer** is a rule from 1971. The front ring lives or dies by it.
- **Turbine tip force and impeller side forces** are class values. Tripled, they still leave the oxygen rotor calm; the worn methane rotor is then at the edge.
- **Shaft heat between bush and wheel** has an estimate, not a solution.
- **The rub limit of K-500** at our speed and pressure is unknown in public. If it is bad, the oxygen turbine changes metal and most of section 7 is done again.

Sources opened for this brief: SP-8052 inducers, SP-8101 shafts, SP-8109 centrifugal pumps, SP-8110 turbines, SP-8121 seals, and the NASA papers linked above. Sums: `turbopumps.py`, reading numbers.csv, 15 sections, each runnable alone.
