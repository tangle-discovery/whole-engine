# Combustion and heat: preburners, main injector, chamber, bell

**Calculated, never built.** This brief covers sections OPB, FPB, INJ, MCC, NOZ and the hardware of IGN. It gives sizes, pressures, temperatures, alloys, shapes, fits and theory from open literature and from sums repeated here. It gives no fuelling, ignition, start, shutdown or running procedure, no process settings and no shop files. It is not for weapon use. No maker has seen or approved any of it.

**Marks.** [P] published, with the link. [C] calculated, with the sum. [A] assumed. A number followed by a symbol in back quotes is the shared value from `numbers.csv`. A size called *proposed* was mine and differed from the first draft; section 2 collects those, and the shared table has taken them. "FF" is the handbook part *flow and fire*, "MM" is *metal, motion and light*; I point to them and do not repeat them.

> **Editor, 26 December 2026.** Every request of this brief has been ruled on: [RULINGS.md](RULINGS.md) has the list. Where the text says "first draft" it tells what was found wrong and why, because the sum that threw a size out is worth reading. A number followed by its symbol is the value of today and is rewritten from [numbers.csv](numbers.csv). A figure without a symbol was worked out by its author on the table of that day; run the section program for the figure of today. Where the two differ, the table rules.

## 1. What decides this section

Six facts, in the order in which they can lose the engine.

1. **The hot wall has less margin than the heat-flux equation has error.** In the first draft, at a correction of 0.85 (`k_bartz`), the copper peaked at 855 K; at 1.00 it peaked at 967 K, and the methane side reached 759 K, 15 K below the clean-methane coking limit, before two-dimensional effects add 40 to 50 K. Section 7 gives the wall that replaced it: 780 K (`T_wg`) now, alive at 1.00 as it stands and at 1.15 with the film raised to 5 percent.
2. **Main chamber stability cannot be proven from open data.** The first tangential tone lies at 2,091 Hz (`f_1T`). Absorbers on the face have never been shown to hold a tone that low with the area we have. The ox posts are 19 percent of the face and are the largest acoustic opening in the chamber. Their length is therefore a stability decision.
3. **The interpropellant plate is a pressure vessel wall, not a tube sheet.** At the 22 mm of the first draft it carried about 40 bar of difference between oxygen-rich and methane-rich gas. The manifolds hold 253. It is 34 mm now and drawn for 90 bar (`dp_ipp_max`).
4. **The fuel has to get to the middle of the element field.** Between sleeves the free path is so narrow that the sleeve length, not the manifold bore, sets the spread of mixture ratio.
5. **The bell's hot wall bends between its ribs beyond the yield of annealed alloy 625** over most of its length, at the 3.0 mm channel and 0.8 mm wall of the first draft.
6. **The oxygen-rich preburner makes a flame near 3,500 K inside a stream that must arrive at a turbine at 600 K.** Its worst fault is one starved oxygen orifice, which leaves a streak, not a warm mean.

A trained eye goes first to the throat ribs, then to the post tips, then to the outer row and the wall behind it.

## 2. What changed in the shared table

All ten are taken. The sums are in the sections named.

| No. | First draft | Now | Why | Section |
|---|---|---|---|---|
| 1 | `Cd_ox` 0.85 | 0.716 in the table's own formula: bore 10.32, post 13.32, sleeve bore 15.20 mm; the last 4 mm step to 11.92 and 13.99 mm | A swirler and an inlet restrictor cost flow, and the formula uses dome density where jet density belongs | 5.2 |
| 2 | `t_ipp` 22 mm | 34 mm, thickened into the ox dome | 90 to 95 bar one-sided instead of 40; the dome's height tone leaves the chamber's first tangential | 5.5, 9.3 |
| 3 | post 128 mm long | 140 mm in the body plus a 7 to 11 mm removable nipple | The oxygen flow stops answering both tangential tones | 9.2 |
| 4 | `N_ch` 300, `w_rib_min` 1.05, `h_ch_t` 8 | 336, 0.92, 7.0 mm | Methane-side copper 55 K cooler for 4 bar; seven channels behind each outer element | 7.4 |
| 5 | film effectiveness 0.25 and 0.12 with a step | a law from entrainment, 0.71 at 20 mm, 0.25 at the end of the barrel, 0.17 at the throat | The step makes a false kink of 8 MW/m2 | 7.3 |
| 6 | `w_bell_max` 3.0, `t_hw_bell` 0.8 constant, height 4.0 to 3.5 | 2.2 mm, 0.7 growing to 1.1 mm, height 5.0 to 5.4 mm | Web bending falls from 450 to between 290 and 130 MPa | 8.4 |
| 7 | `kg_MCC` 150 kg | 215 kg, give or take 20 | My estimate of the drawn metal | 13 |
| 8 | a film slot ring in the barrel (MCC-H09) with no flow in the balance | slot struck from the register; film stays at the outer element row and the face | A slot without flow is only a hot lip | 7.3 |
| 9 | damper ring and fuel sleeve ring at the same radius (INJ-H07 at `D_c`+12, INJ-H06 at `D_c`+10) | pockets at radius 177 to 187, perforated ring at 198 mm | Two solids in one place | 9.4 |
| 10 | preburner element fits taken from the main injector | own sizes, see joints J-B04, J-B05, J-B10, J-B13, J-G04 | The FPB gap would pass 60 percent of its methane | 3, 4 |

## 3. Oxygen-rich preburner (OPB)

### 3.1 Duty and the choice of element

All the oxygen but one branch, 357 kg/s (`m_opb_O`), meets 4.57 kg/s (`m_x`) of liquid methane and leaves at 600 K (`t_O5`), 451 bar (`p_O5`) and 252 kg/m3 (`rho_O5`). The overall mixture ratio is 78 (`MR_opb`). Oxygen in excess burns everything, so chemistry is easy and mixing is the task (FF 4.4).

Gas temperature against local mixture ratio, complete equilibrium with real-gas oxygen, 439 bar [C, the shared `thermo.py`]:

| Mixture ratio | 4 | 10 | 15 | 20.5 | 30 | 40 | 50 | 60 | 70 | 78 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 3,008 | 2,981 | 2,363 | 1,878 | 1,386 | 1,087 | 894 | 760 | 661 | 600 |

The peak is 3,584 K near mixture ratio 6. Slope matters as much as level: at 78 one unit of mixture ratio is worth 8 K, at 31 it is worth 36 K. Elements that differ by 3 percent in oxygen flow differ by 18 K when fully mixed and by 34 K while still in the core.

**Options.** (a) 84 equal elements at 78 to 1: no stable flame root. (b) A core at mixture ratio 30 to 35 with the rest of the oxygen added downstream. A Penn State rig for oxygen-rich staged combustion took this road with hydrogen in its preburner: a core at a target ratio near 30, diluted to an overall 170 ([P](https://ntrs.nasa.gov/citations/20040075886)). (c) A fuel-centred module inside an oxygen annulus with slots for the remaining oxygen round each mixing chamber, as a public patent for a kerosene gas generator describes ([P](https://patents.google.com/patent/US6244040B1/en)).

**Decision: (b), oxygen-centred.** 60 swirl elements carry 40 percent of the oxygen at a core ratio of 31.2, which gives 1,342 K after the core has mixed. 24 plain posts add the other 60 percent. It keeps one cap, one plate between propellants and one trim orifice. The methane film must be drawn through the oxygen sheet, which the recess does. Option (c) hides the flame inside oxygen and spares the face. It is the rival to calculate beside ours: if our face burns, (c) is the answer.

### 3.2 Sizes, with sums

Injector drop: 514.8 - 1.02 x 438.8 = 67.1 bar. Ideal jet: sqrt(2 x 67.1e5 / 1,169) = 107 m/s, so 125,000 kg/m2s [C].

| Feature | Sum | Size |
|---|---|---|
| Core post flow | 0.40 x 357.3 / 60 | 2.38 kg/s |
| Core post bore, swirl nozzle at Cd 0.28 | sqrt(4 x 2.38 / (pi x 0.28 x 125,000)) | 9.3 mm |
| Swirl number of the nozzle | ideal swirl theory at Cd 0.28: filling 0.49, A = 2.09, half angle 50 degrees | four tangential holes of 2.7 mm at radius 3.3 mm |
| Oxygen sheet at the lip | 0.143 x 9.3 | 1.3 mm |
| Post wall, outer diameter | 1.5 mm wall | 12.3 mm |
| Methane per element | 4.58 / 60 | 0.0764 kg/s |
| Methane metering hole | 0.0764 / (0.7 x 419 x 179) = 1.45 mm2 | 1.36 mm |
| Methane annulus | 0.5 mm radial gap round the post | sleeve bore 13.3 mm, 9 m/s |
| Recess of the post | sheet meets the cup wall about 2 mm past the lip at 50 degrees; four times that | 8 mm |
| Dilution post | 0.60 x 357.3 / 24 = 8.93 kg/s at Cd 0.82 | bore 10.5, outside 13.0 mm |
| Liner hole for each jet | 13.0 + 2 x 0.5 | 14 mm |
| Element pitch | rings of 6, 8, 22, 24 round a centre kept for the torch, at radius 22.5, 45, 67.5 and 90 | 19.3 mm at the closest, in the ring of 22 |

The first draft had 18 in the third ring. The first bending tone of the turbine blades is 18.1 beats per turn (`npt_bl_O`), so a ring of 18 flames would strike every blade in step with itself. Nothing that repeats between 15.4 and 20.8 times per turn may stand ahead of that wheel. The same rule for the methane turbine bars 12.5 to 17.0 and 8.6 to 11.6; its preburner rings of 6, 12, 18, 24 and 36 pass, the ring of 12 closely.

The methane annulus cannot meter. A gap that did so would be 0.05 mm wide. The flow is set by a 1.36 mm hole at the sleeve inlet (OPB-J06), so the strainer upstream must stop anything above 0.4 mm. A blocked hole gives a cold element and does no harm. A half-blocked oxygen hole gives a core ratio of 15.6 and 2,310 K from that element.

**Dilution.** The jets enter through the liner at 107 m/s into core gas of 124 kg/m3 and 29 m/s: momentum flux ratio J = 1,160 x 107^2 / (124 x 29^2) = 130 [C]. NASA's rule for round jets into a can puts best mixing near n = pi sqrt(2J)/C with C about 2.5 ([P](https://ntrs.nasa.gov/citations/19910014889)). That is 20 jets. Twenty-four gives C = 2.1: holes a little too close, jets a little short, inside the flat of the optimum. The rule comes from gas jets in air; dense oxygen at 439 bar extrapolates it.

**Length.** The bore is 230 mm (`D_opb`), the length 170 mm (`L_opb`), the mean speed 35 m/s (`v_opb`), the stay time 4.9 ms (`tau_opb`). That is enough for the mean and thin for the tail of the temperature distribution, and the tail is what lights a vane.

### 3.3 Body, plate, shell

- **Interpropellant plate OPB-H05:** 30 mm of Monel K-500 between oxygen at 515 bar and methane at the same pressure. Clamped plate, one-sided p: 0.75 p (115/t)^2 / 0.5. At 220 bar of difference this gives 485 MPa cold, against 500 allowed [A]. The drawing states the limit: 220 bar, either way. A through crack here is the worst single fault of the section, hence one piece with body and posts and ligaments above 8 mm.
- **Cap OPB-H04:** 55 mm over the 250 mm seal circle gives 204 MPa in bending at 527 bar.
- **Shell OPB-H01:** least wall 19.64 mm (`t_opb_wall`); draw 22, which leaves room for the 90 percent mark of the pressure spread. Monel K-500 loses strength fast above 800 K, so the liner carries the heat and the shell carries the pressure.
- **Liner OPB-H02:** Nickel 200, 3 mm, clamped at the injector end, free at the turbine end. It carries only its own pressure drop. Nickel resists ignition better than any strong alloy and spreads streaks. Haynes 214 was turned down: stronger at 1,300 K, but I found no public ignition threshold for it at 430 bar of oxygen. Hole edges have a 0.5 mm radius, because a sharp edge is where a particle lights.
- **Mixing ring OPB-H10:** a blunt ring of 5 mm height after the jets, only if the calculated tails need it. Every body in oxygen-rich gas is a particle target.
- **Damper ring OPB-H11:** the first tangential lies at 1,413 Hz (`f1T_opb`), the first lengthwise at a/(2L) = 1,622 Hz. Twelve Helmholtz pockets, neck 8 x 16 mm and 10 mm deep, need A/(V l) = (2 pi f/a)^2 = 256 per m2, so 50 cm3 each at 552 m/s. Only 36 cm3 each fits a 40 mm ring. Either make the ring 56 mm long or accept a tone 18 percent high. NASA's newest oxygen-rich preburner tests report 700 to 800 Hz in a 19 inch chamber and 1,300 Hz in an 11 inch one ([P](https://ntrs.nasa.gov/citations/20260010015)). Those follow chamber length; a ring tuned to 1T will not stop them.

### 3.4 What proves it

Temperature spread at the vane ring below 5 percent of the mean. Oxygen flow of all 60 core orifices within 1.5 percent, of the 24 dilution posts within 2. No liner point above 900 K. Injector drop 15 percent of chamber pressure: a kerosene oxygen-rich preburner chugged near 200 percent of chamber pressure and fell below 10 after an orifice was added ahead of the fuel manifold ([P](https://ntrs.nasa.gov/citations/20150016307)). Our metering hole, with 67 bar across it, stands exactly there.

## 4. Methane-rich preburner (FPB)

### 4.1 Duty

The jacket's 100.9 kg/s (`m_jacket`) of warm methane arrives at 516 bar (`p_F6`), 342 K (`t_F6`) and 243 kg/m3 (`rho_F6`). I send 94 percent through the elements and keep 6 for the head of the liner and the damper pockets [A]. The methane meets 22.6 kg/s (`m_y`) of liquid oxygen at a mixture ratio of 0.224 (`MR_fpb`) and leaves at 875 K (`t_F7`). At equilibrium the gas would be 955 K. We take 80 K off, because methane-rich gas does not reach equilibrium in the time it has; NASA measured this at lower pressure ([P](https://ntrs.nasa.gov/citations/19900009152), page 133). Slope: from ratio 0.16 to 0.30 the equilibrium gas goes from 842 to 1,061 K, so 1 percent more oxygen is about 4 K. Mixture ratio is a gentle lever here; the danger is oxygen that has not yet burned.

**Why coaxial swirl again.** Impinging elements were turned down: their mixing hangs on a momentum balance that shifts when the methane warms by 30 K. In a coaxial element the fast methane strips a hollow cone of oxygen 0.4 mm thick.

| Feature | Sum | Size |
|---|---|---|
| Oxygen per post | 22.31 / 96 | 0.232 kg/s |
| Oxygen drop, jet | 0.15 x 458 = 68.7 bar | 108 m/s |
| Oxygen nozzle at swirl Cd 0.30 | sqrt(4 x 0.232 / (pi x 0.30 x 127,000)) | 2.8 mm |
| Tangential holes | filling 0.51, A = 1.89, half angle 49 degrees | four of 1.3 mm into a 6 mm chamber |
| Post outside | 1.6 mm wall | 6.0 mm |
| Methane per sleeve | 0.94 x 100.9 / 96 | 0.988 kg/s at 200 m/s |
| Methane annulus at Cd 0.80 | 0.988 / (0.80 x 225 x 200) | 27.4 mm2, gap 1.21, sleeve bore 8.42 mm |

The shared joint J-G04 has an 8 mm post and a gap of 0.55 to 0.65 mm. That is 16.2 mm2: the drop across it would be (27.4/16.2)^2 = 2.9 times the one the balance pays for. My joint row carries the gap above.

The swirl chamber sits inside the plate, where metal is thick. Its 1.3 mm holes ask for a 0.4 mm strainer in the oxygen branch.

### 4.2 Body and wall

- **Two metals meet here.** Monel K-500 on the oxygen side, alloy 718 for the body, joined by one ring weld (J-G03) that both sides can reach. With oxygen at 107 K above and methane at 353 K below, alpha E dT / 2 is about 290 MPa. Put the weld where the plate is at its mean temperature. A body wholly in K-500 would drop the weld and has no strength at 875 K.
- **Plate FPB-H05:** 30 mm; the same formula gives 367 MPa at 220 bar.
- **Shell:** least wall 10.8 mm (`t_fpb_wall`); draw 14 at the flange fillet, where creep at 875 K and the bolt load meet.
- **Liner FPB-H02:** Haynes 230, 2.5 mm. Copper was turned down: a streak may reach 1,300 K. The outer row runs at a mixture ratio below 0.15 to shield the first 40 mm.
- **Face plate FPB-J01:** solid GRCop-42, 6 mm, cooled from behind by methane at 353 K. A porous face was turned down: NASA's injector guide calls brazing into porous faces unsatisfactory ([P](https://ntrs.nasa.gov/citations/19760023196)), and soot closes pores from the hot side.
- **Tones:** 1T 2,410 Hz (`f1T_fpb`), 1L 2,158, 2T 3,986. The damper ring faces gas at an unknown temperature between 353 and 1,300 K. FF 6.5 says why that decides the tuning.

**Soot.** Less than with kerosene, and I found no measured rate at our state. The film holes of the main injector would show it first, which is a reason not to drill them below 1.4 mm.

**What proves it.** Oxygen flow within 1.5 percent and methane within 3 percent over all elements; no free oxygen above 0.1 percent by mole at the vane ring; a spread below 40 K there; the 80 K shortfall recomputed with a published kinetic scheme and a stated stay time of 4.6 ms (`tau_fpb`).

## 5. Main injector (INJ)

### 5.1 What kind of injector this is

Both propellants arrive as gas, so nothing has to atomise or evaporate. What remains is turbulent mixing of 362 kg/s (`m_tO`) of oxygen-rich gas at 535 K (`t_O7`) with 124 kg/s (`m_tF`) of methane-rich gas at 821 K (`t_F9`). Densities are 170 (`rho_O7`) and 59 kg/m3 (`rho_F9`). The oxygen-rich gas is 92.5 percent oxygen, 5.0 water and 2.5 carbon dioxide by mole; the methane-rich gas is 80 percent methane, 8 water, 5 hydrogen, 5 carbon dioxide and 2 carbon monoxide [C].

**Element choice.** Impinging triplets and pentads mix gases faster per length. NASA's gas-gas handbook also shows the cost, poor compatibility at the wall ([P](https://ntrs.nasa.gov/citations/19730021067)). The same work found that a moderate swirl in the centre jet of a coaxial element gives most of the gain, that swirl mixing is nearly blind to mixture ratio and area ratio, and that heat near the face rises (report pages 37 to 39). NASA's later full-flow gas-gas tests used seven shear coaxial elements up to 71 bar and reached at least 97 percent of ideal characteristic velocity with 4 to 6 percent uncertainty ([P](https://ntrs.nasa.gov/citations/20030003786)). **Decision: coaxial, oxygen-rich gas inside with moderate swirl, methane-rich gas outside, plain annulus.** Fuel outside puts fuel at the wall and at the face without a second system.

### 5.2 The element, size by size

Isentropic jets at 23 bar of drop: oxygen-rich 167 m/s at 159 kg/m3, methane-rich 285 m/s at 54.6 kg/m3; Mach 0.35 and 0.39. The shared table uses dome density and gets 164 (`v_ox`) and 279 m/s (`v_fu`).

**The post bore.** One element passes 361.8/216 = 1.675 kg/s. At the first coefficient of 0.85 the bore is 9.70 mm with the true jet density, against 9.48 mm in the first table. But 0.85 is a clean tube, and our post has an inlet nipple, a swirler and a sharp lip. With a quarter of the drop taken at the inlet, which section 9 wants, the effective coefficient is 0.85 x sqrt(0.75) = 0.74. I take 0.75:

d = sqrt(4 x 1.675 / (pi x 0.75 x 159.3 x 167.3)) = **10.33 mm**. With a 1.5 mm wall (`t_post`) the outside is 13.33 mm. The shared table reaches 10.32 mm (`d_post_i`) and 13.32 mm (`d_post_o`) with its own densities; those two are drawn.

**The annulus.** 0.97 x 123.2 / 216 = 0.553 kg/s at Cd 0.80: 44.4 mm2. Sleeve bore sqrt(13.33^2 + 4 x 44.4/pi) = 15.31 mm, gap 0.99 mm, with the jet density. The table carries 15.20 mm (`d_sleeve`), a gap of 0.94, 5 percent less area; the first cold flow of one element decides between them, and the row changes, not the drawing. An offset of the post by 0.05 mm changes the local gap by 5 percent, and with it the local mixture ratio. Hence the three pads.

| Ratio | Table | With the proposed bore | What it does |
|---|---|---|---|
| Fuel over oxygen velocity | 1.70 (`VR_inj`) | 1.97 | Shear at the interface |
| Fuel over oxygen momentum flux | 1.00 (`J_inj`) | 1.33 | Entrainment of the core by the annulus |
| Element mixture ratio | 3.03 | 3.03 | The 3 percent film and the preburner gases bring the total to 3.6 |

3.03 is a ratio of two streams already partly burned.

**Swirl.** A swirler at the inlet end, four vanes at 30 degrees, hub 3 mm: tangential over axial velocity about 0.5. A swirl number near 0.35 stays below the 0.6 where a central recirculation zone usually forms [G in FF]. A breakdown bubble would draw the flame into the post. Swirl alternates from ring to ring, so that neighbours do not add up to a chamber-wide swirl. NASA's swirl correlation at our length over bore of 43 predicts complete mixing (Em = 100 - 5 ln[Ks/(L/D)], Ks 21 to 24 at our velocity difference, page 165 of the same report). It was fitted to hydrogen at small thrust; I read it as ample length and not as an efficiency.

**Recess: 3 mm** (`L_recess`), 0.29 of the bore. The first draft had 6. The face plate decided it: its only cold surface is the bore of each outlet, and every millimetre of recess is a millimetre of that bore washed by flame. With 6 mm the plate reads 1,196 K without credit for the cup, with 3 mm 1,072 K (`T_face_hi`). NASA's one-bore optimum is for gas-liquid elements (SP-8089). In a gas-gas element a deep cup burns inside, raises the drop with heat release and heats the sleeve lip. Penn State's main element for hot oxygen and kerosene used a cup 15 mm deep and 19 mm wide, with weak oscillation of 0.2 to 0.3 percent ([P](https://ntrs.nasa.gov/citations/20040075886)). Sweep 0, 3, 6 and 10 mm in calculation; choose on wall heat and pressure response and not on mixing.

**Post tip.** The lip is 0.8 mm (`t_lip`) thick. The post thins to it outside over its last 4 mm (`L_taper`), from 13.32 to 11.92 mm (`d_lip_o`), and the bore of the face plate closes beside it from 15.20 to 13.99 mm (`d_exit`), so that the annulus keeps its 42.1 mm2 and its 279 m/s right to the lip: a gap of 1.03 mm (`g_exit`). In a straight bore the taper would open the annulus by two thirds and halve the shear that mixes the gases. The lip holds the flame: too thick, and a hot wake sits on the metal; too thin, and it burns or bends. The tip is nickel for the last 8 mm. Heat into the post wall: inside coefficient 32,000, outside 12,100 W/m2K, so 1.57 MW/m2 and 107 K across 1.5 mm of Monel [C]. Thermal stress alpha E dT/2(1-nu) = 200 MPa. The gases trade 1.3 MW through the posts.

### 5.3 Count and pattern

216 elements (`n_el`) in eight rings of 6n round a torch position. Each carries 7.6 kN. Fewer and larger ones lengthen the flame. With 400 the gap would be 0.7 mm and an offset of 0.05 mm would be worth 7 percent. Mass flux at the face is 5,040 kg/m2s.

The rings stand at a pitch of 20.55 mm (`s_pitch`). The outer ring lies at radius 164.7 mm, 10.3 mm from the wall, and has 48 elements, one every 7.5 degrees. **I propose 336 liner channels and keep 480 bell channels: 7.5 degrees then holds exactly one outer element, seven liner channels and ten bell channels.** One sector model then covers the whole wall, and every channel has a known place under its element.

**Outer row bias.** The 48 outer sleeves are 0.11 mm wider in bore, which gives 6 percent more fuel and an element ratio of 2.86, and they carry the film holes. FF 8.1 puts 20 to 50 percent of wall flux on one to two units of mixture ratio at the wall.

### 5.4 Getting the fuel to the centre

The free path between sleeves is the hidden throat of this injector. Shared geometry, with sleeves 60 mm tall and posts of 12.48 mm: the ring at radius 164.7 leaves 212 cm2, so 99 m/s and 2.9 bar of velocity head, 13 percent of the injector drop. If the sleeves ran the full height of the manifold it would be 205 m/s.

Proposed: **sleeves end 32 mm above the face**, outside diameter 17.3 mm. The gas enters over a window 80 mm high between bare posts: 291 cm2, 72 m/s, 1.5 bar. Summing eight rows at a loss of 0.35 heads each, with the speed falling inward: 1.9 bar from rim to centre, 8 percent of the drop, 4 percent of flow. The centre rings get sleeves 0.04 mm wider and the spread falls below 2 percent. The section target is 3.

The annulus is still 16 hydraulic diameters long.

**The two inlets.** Methane-rich gas arrives from one side at 110 m/s through a slot 235 mm (`w_race_F`) by 80 mm: 3.5 bar of head. The manifold is 98 mm (`h_fman`) high over the elements and 80 at its rim, because outside radius 205 its floor is 42 mm thick: the 40 studs of the chamber end blind in it and need 10 mm (`floor_mcc`) of metal over their holes. A perforated ring at radius 198 mm (INJ-H06) with 29 percent open area takes 2.5 bar and evens the field; the guide ring INJ-H05 ahead of it turns the flow round the field. The duct allowance of 2 percent covers both. Oxygen-rich gas enters the dome at 72 m/s, 80 with the thicker plate: 5.4 bar of head. Its slot is 324 mm (`w_race_O`) wide and 85 mm (`h_slot_O`) high; the 42 mm of roof above it carry the lid studs, whose holes stop 8 mm (`floor_cap`) short of the gas. A distributor plate with half its area open would cost 4.4 bar, more than the whole allowance. **Draw it with 65 percent open, bevelled holes, 2.0 bar**, and let the nipple at each post inlet take the rest. Five vanes at the neck (INJ-H03) split the inlet flow so that it does not fall on the far wall as one jet.

### 5.5 The interpropellant plate

It parts 537 K oxygen-rich gas from 823 K methane-rich gas, holds 216 posts and has no seal, because no seal may do this work.

- **Pressure.** Clamped plate, 350 mm free, ligament efficiency 0.54 from the pitch and the bore: stress per MPa of difference is 0.75 (175/t)^2/0.54. At 22 mm: 88 MPa per MPa, so 40 bar at 348 MPa (`Sa_K500_hot`). At 34 mm: 37, so 95 bar. At 60 mm: 294 bar, enough for one empty side, at 20 kg more than 22 mm and with 38 mm less dome. **Decision: 34 mm and a written limit of 90 bar difference in either direction.** It belongs on the drawing. Whether the engine keeps inside it is outside this brief.
- **Temperature.** With 4,000 and 3,000 W/m2K on the faces the plate holds 181 K across its thickness: 340 MPa of elastic surface stress before the ligaments concentrate it. That is a strain range near 0.3 percent, fine for 80 cycles, provided the post roots have a radius of 1.5 mm or more and no print line at the root.

**Post shake.** First bending tone 3,904 Hz (`f_post`) with foot fixed and tip guided. It scales with sqrt(D^2 + d^2)/L^2. The first radial tone lies at 4,352 (`f_1R`). That leaves it 10 percent under the first radial tone. Set the pads 14 mm above the lip and the free length falls from 109 to 95 mm: 3,904 x (109/95)^2 = 5,140 Hz, 8 percent above the third tangential (4,772) and 15 percent below the next mode (6,055). It stands between the two and near neither; the solid with its gas mass decides. The cross flow of 72 m/s sheds at 0.2 to 0.4 V/d = 1,080 to 2,160 Hz, which includes the chamber's 1T. Each ring sees its own speed, so only one or two can meet 2,091 Hz at once. Steady drag bends the root by only 10 MPa. The pads are there for damping as much as for centring.

### 5.6 Face plate

**Heat.** A flux of 5 to 10 MW/m2 is a fair range for a gas-gas face; 20 is a bad one [A]. I found no measurement with hot methane-rich backing gas; NASA's full-flow report warns that its gas was far colder than real turbine exhaust.

**Where the cooling happens.** The back of the plate is almost useless: slow gas at 823 K. The bore of each outlet is not: 13,150 kg/m2s through a 2 mm annulus gives 94,000 W/m2K. So the plate must itself be the outlet bore. In the shared joint J-J06 a separate sleeve is threaded M20 through the plate. That breaks the heat path, and at a pitch of 20.59 it leaves 0.6 mm of metal between threads. **Proposed: the sleeve sits in a socket 2 mm deep in the back of the plate; the last 10 mm of the annulus is the plate's own bore.**

| Flux, MW/m2 | GRCop-42 plate, 10 mm | Nickel alloy plate, 10 mm |
|---|---|---|
| 5 | 894 K, 947 with no credit for the cup | 1,055 K |
| 10 | 967 K, 1,072 | 1,286 K |
| 20 | 1,114 K, 1,325 | 1,750 K |

Fin sum of the shared table: the heat of one place in the pattern, q times 288 mm2 (`A_land`), over h times the 10 mm of bore and its fin efficiency. The first number lets the methane-rich gas wash the whole bore; the second takes the 3 mm beside the recess as flame. The nickel column is the first draft's sum. At 20 MW/m2 copper without the cup has lost its strength: that flux is the limit of this face, and the part says so. Copper it is. A porous plate was turned down: 823 K gas in pores cools little and soot closes them.

**The load.** 23 bar over 0.0962 m2 pushes the plate into the chamber with 221 kN. The first draft had 36 nuts on the post tips at 6.1 kN each, spanning 55 mm; plate bending in 10 mm is then near 60 MPa at 950 K, where the sister alloy GRCop-84 lasts about ten minutes. Two things end that idea. The span is too long, and there is no room: a post tip of 11.92 mm in a bore of 13.99 to 15.20 leaves 1 to 1.6 mm all round, where the smallest usable nut needs 3, and a nut there would stand in the fuel annulus of its own element.

**Now: 60 tie bolts (`n_tie`), M6 on a shank of 7 mm (`d_tie`), through the lands between the sleeves, into blind bosses 12 mm deep under the interpropellant plate, and a plate of 12 mm.** They carry 3.7 kN each at 183 MPa (`s_tie`) in Haynes 214 near 826 K. `places.py` found the 60 sites by search: six rows on the seams of the pattern, at radius 27, 73, 110, 132, 151 and 153 mm, every axis at least 13.29 mm from the nearest element, 1.13 mm (`cl_tie`) of room beside a sleeve of 17.3 mm, no point of the plate farther than 34 mm from a bolt. Three ways were turned down. A sleeve that hooks behind the pads of its post must turn to lock, and 216 sleeves brazed to one plate cannot turn. Joining the plate to all posts would never come apart again. Bolts from the back need holes through the one wall that parts the two gases. The plate then bends at 25 MPa between bolts. The bolt's first tone lies at 3,804 Hz (`f_tie`), above the first tangential and the shedding. Its head sinks 1 mm behind the flame face and is staked; the owner replaces the limit of 330 MPa, half a class yield, by a creep figure for the bar that is bought.

Rupture life by the published lines for as-pressed GRCop-84 at 950 K is about 60 hours against a need of 4 ([P](https://ntrs.nasa.gov/citations/20020070630); the report prints natural exponentials, but only base ten fits its own figures, and I use base ten). GRCop-42 has less strengthening phase and no public rupture data that I found, so 60 hours is an upper estimate. The 10 mm plate on 60 points would give under 5 hours: this part has a cliff in it.

**Growth, which nobody draws.** The plate runs near 900 K in copper, the interpropellant plate near 680 K in Monel. At the outer ring they differ by (18e-6 x 607 - 15e-6 x 387) x 164.7 = 0.84 mm in radius. The posts are tied to both. A guided post bends by 6 E delta c / L^2 = 6 x 170e3 x 0.84 x 6.66 / 109^2 = **480 MPa**; a tie bolt, thinner and as long, by 6 x 180e3 x 0.78 x 3.5 / 88^2 = 380 MPa. The answer costs nothing: drill the face plate on a smaller pitch. With 60 percent of the difference taken cold, the outer posts carry 290 MPa cold and 190 MPa hot, the outer bolts 230 and 150. The drawing gives the face plate hole pattern its own scale factor, 0.9969, with that reason beside it. The bolt holes in the plate are 0.35 mm wider on radius than the shank, so the bolts bend only when the plate has used that up. The rim must slide: 0.25 to 0.40 mm of radial gap at temperature behind a split copper ring (INJ-K06), which is 1.16 to 1.31 mm on the cold drawing, because the plate grows 0.91 mm more than the body at radius 178.

### 5.7 Body, dome and lid

- **Body INJ-H01.** One piece: manifold wall, plate, dome wall, two inlet necks. The manifold wall needs p r / S = 25.3 x 239 / 348 = 17.4 mm; the shared radii leave 20. In the necks a round duct of 142 or 182 mm becomes a slot, and flat sides bend. Each slot needs two or three ties across it, shaped as vanes. INJ-H03 are those ties: draw them as loaded parts.
- **Lid INJ-H02.** A rim of 40 mm (`t_rim`) on 28 studs M20 at 404 mm (`bc_cap`), and a plug of 346 mm (`d_dome`) that stands 25 mm into the dome: 65 mm (`t_lid`) in the middle. Over the 358 mm (`Ds_cap`) seal circle 0.75 p (a/t)^2 = 144 MPa (`s_lid`) alone. The first draft had its seal at 330 mm inside a dome opening of 345: the seal had nothing to sit on. The plug centres the lid inside the seal and leaves the seal face flat. The thrust of the engine passes through it in the other direction and relieves it. Check it with and without that reaction. The studs hold 1.80 (`sf_cap`) times the pressure pull with no credit for thrust.
- **Heat break sleeves INJ-H10, -H11.** They keep the necks from seeing the gas at once. Slip fit at the free end, 0.20 to 0.45 mm.
- **Weight.** Plate 52, lid 80, manifold wall 26, dome wall 27, flange ring 22, posts 11 kg, necks and bosses 40 to 60. About 270 kg; the first draft had 230.

## 6. Chamber

**Characteristic length** 0.95 m (`Lstar`). Volume L* A_t = 36.5 litres. Stay time V rho / mdot = 0.0365 x 16.7 / 485 = 1.26 ms. Drops would need 1.0 to 1.3 m of characteristic length; here the flame must only mix. Heat release is assumed to build over 80 mm (`L_release`), eight bores. If it takes 200 mm instead, efficiency still survives, because the throat is 443 mm away, and the barrel flux peaks lower down. 0.80 m would save 60 mm of copper and 2.7 MW of heat; I would not take it before a single-element calculation has shown the flame length.

**Contraction ratio** 2.5 (`CR`). At 2.0 the barrel flux rises by (2.5/2.0)^0.9 = 1.22 and the pressure at the face climbs with the momentum loss. At 3.0 the outer diameter of everything grows by 10 percent, the pull on the flange by 20, and the first tangential falls to 1,910 Hz. 2.5 is also what 216 elements need for a ligament that can be made.

**Shape.** Barrel diameter 349.9 mm (`D_c`), straight 253.6 mm (`L_barrel`), corner radius 1.0 throat radii, cone 28 degrees (`beta_conv`), upstream throat radius 1.5 (`k_Ru`) and downstream 0.382 (`k_Rd`) throat radii. Tangent points from the throat, upstream positive, x and r in mm: arc ends 77.9, 130.1; cone ends 138.0, 162.0; barrel begins 189.9, 174.95. A cone of 28 degrees leaves 68 mm of straight wall between the two arcs. At 40 degrees the arcs would meet and no cone would be left.

**Throat** 221.3 mm (`D_t`). Area sensitivity: 0.1 mm on the radius is 0.18 percent of area and 0.42 bar of chamber pressure. The J-2's throat tolerance was 0.76 mm on 373 mm, and its contour 0.025 in slope (SP-8120, page 23, [P](https://ntrs.nasa.gov/citations/19770009165)). We ask for plus or minus 0.10 mm on the diameter and 0.10 mm profile. The reason is heat, see 7.4.

## 7. Hot wall and cooling

### 7.1 Heat flux by Bartz

FF 8.1 has the equation and its six failings. The shared `cooling.py` uses it in enthalpy form with the arc radius 0.5 (1.5 + 0.382) throat radii, 0.85 (`k_bartz`), radiation 0.06 (`q_rad`), and film. It gives 99.4 MW/m2 (`q_t`) at the throat and 61.7 MW (`Q_jacket`) in all. The step film and the 300 channels of the first draft gave 102.8 and 65.8.

How far to trust it: FF 8.1 cites tests from 45 percent below to 80 percent above; FF 8.2 grants a good field solution 10 to 20 percent at the throat. I found no public throat measurement at 230 bar with methane. NASA's guide adds that the region behind the injector is predicted worst of all (SP-8087, [P](https://ntrs.nasa.gov/citations/19730022965)). **So the wall is designed for a correction of 1.00, and must survive 1.15.**

### 7.2 What moves the wall

One input at a time, shared geometry, one-dimensional march at fixed inlet state [C]:

| Change | Throat flux | Hottest copper, gas side | methane side | Bell peak | Friction, bar |
|---|---|---|---|---|---|
| none | 102.8 | 855 | 669 | 918 | 116 |
| Bartz correction 1.00 | 115.4 | 967 | 759 | 1,015 | 123 |
| Bartz correction 1.15 | 126.9 | 1,074 | 845 | 1,106 | 129 |
| no fuel-rich layer | 112.8 | 938 | 734 | 962 | 120 |
| layer 0.25 at the throat | 90.6 | 769 | 600 | 868 | 113 |
| sand roughness 8 um instead of 15 | 101.2 | 892 | 709 | 918 | 103 |
| sand roughness 30 um | 103.7 | 828 | 624 | 918 | 137 |
| hot wall 0.1 mm thinner | 103.9 | 837 | 673 | 918 | 117 |
| conductivity 280 instead of 315 | 101.3 | 886 | 678 | 918 | 116 |

**The methane side has its own doubt, and it is as large.** `cooling.py` uses Gnielinski's law with the change of density and heat capacity between wall and stream. Taylor's law for a gas in a much hotter tube, 0.023 Re^0.8 Pr^0.4 (wall over stream temperature)^-(0.57 - 1.59 d/x) ([NASA TN D-4332](https://ntrs.nasa.gov/citations/19680004771)), was fitted to hydrogen at wall ratios up to 23. At our throat it gives 649 K on the methane side where Gnielinski gives 559 K (`T_wc_t`). The whole web then stands 90 K hotter, near 870 K on the gas side, and the life falls from 114 to 89 cycles at a strain concentration of 2, from 48 to 38 at 3. Neither law was made for methane at 573 bar and 277 K. `check.py` prints this disagreement each time and names the chamber play as the one who owes the answer: a field solution first held against the published tube tests with supercritical methane, then used on our channel.

The unknowns of the gas side move the wall by 100 to 220 K, everything a shop can change by 20 to 40. **A polished channel makes the wall hotter**: roughness is part of the cooling, and it must be measured and held, both ways.

### 7.3 Film

The film is a share of 0.03 (`f_film`) of the methane-rich gas, 3.7 kg/s, through 192 holes in the film ring and the outer sleeves. A turbulent layer that starts at the face swallows core gas at 0.324 G x Re_x^-0.2 per metre of girth. Film effectiveness is then the film's heat capacity over that of film plus swallowed gas, with heat capacities of 3.9 and 2.5 kJ/kgK:

| Distance from the face, mm | 20 | 50 | 100 | 150 | 254 | 350 | 443 |
|---|---|---|---|---|---|---|---|
| Effectiveness | 0.71 | 0.55 | 0.41 | 0.33 | 0.25 | 0.20 | 0.17 |

The shared 0.25 and 0.12 are the right size. Their step 150 mm from the throat is not physics and leaves a false kink of 52 to 44 MW/m2 at z = -290. With the law the throat falls to 97.8 MW/m2 and the copper to 816 K at 0.85, and to 110 and 918 at 1.00. Elements 10 mm from the wall stir the layer, so I count the gain only as reserve.

**Hole sizes.** 3.7 kg/s at Cd 0.8 needs 297 mm2: 192 holes of 1.40 mm. The ring is drawn so that the same holes opened to 1.82 mm pass 6.2 kg/s, 5 percent. Cost: a film leaves at a characteristic velocity of 979 m/s against 1,847, so 3.7 kg/s costs 0.36 percent of impulse and 6.2 costs 0.60. **The reserve costs 0.8 s and buys 65 to 85 K of copper.**

**A slot in the barrel (MCC-H09)** at z = -250 would start a new layer half as far from the throat. 2.5 kg/s of warm methane there gives 0.22 at the throat, more than 3.7 kg/s at the face. It is better film for less flow. It also takes 2 percent of the fuel turbine's gas and puts raw methane on the wall. The balance does not carry it. Either book it, or leave the ring out and close its groove.

### 7.4 The wall we draw

**Alloy.** GRCop-42: conductivity near pure copper's and strength held by chromium-niobium particles to 1,000 K. NARloy-Z was turned down because it creeps one to three orders of magnitude faster than GRCop-84 (NASA GRCop-84 paper, [P](https://ntrs.nasa.gov/citations/20050123582)). GRCop-84 has the public fatigue and creep data and about 10 percent less conductivity, worth 30 K here. The 315 W/mK (`k_cu`) of the table is an assumption at 700 K. I found no public creep data for -42.

**Channels.** Now against the first draft:

| | First draft | Now |
|---|---|---|
| Count | 300 | 336 |
| Rib at the throat, mm | 1.05 | 0.92 |
| Channel at the throat, wide x high, mm | 1.28 x 8.0 | 1.16 x 7.0 |
| Channel in the barrel, mm | 1.8 x 9.5 | the same, ribs 1.45 |
| Hot wall, throat and barrel, mm | 0.7 (`t_hw`), 0.9 (`t_hw_c`) | the same |
| Methane at the throat | 108 m/s, Mach 0.13 | 120 m/s, Mach 0.15 |
| Copper, gas side, at correction 0.85, 1.00, 1.15 | 855, 967, 1,074 K | 779, 876, 974 K |
| Copper, methane side | 669, 759, 845 K | 612, 693, 772 K |
| The same with 5 percent film | | 809 and 889, 633 and 705 K at 1.00 and 1.15 |
| Friction in bell and chamber, bar | 116 | 120, 127, 133 |

The first column has the step film, the second the film law and the new bell of section 8.4, computed with a 0.8 mm web at the joint. A bar of jacket costs nearly two at the methane pump (shared sweep: 40 make 76), so 11 bar at correction 1.00 is about 20 bar and 0.7 MW. I would pay it.

The wall of today, station by station, correction 0.85 [C]:

| z, mm | radius | area ratio | MW/m2 | gas side K | methane side K | methane K | bar | m/s | channel |
|---|---|---|---|---|---|---|---|---|---|
| -1,783 | 562 | 25.8 | 5.5 | 523 | 247 | 143 | 643 | 40 | 2.2 x 5.4 |
| -980 | 369 | 11.2 | 10.5 | 745 | 336 | 200 | 616 | 49 | 2.2 x 5.1 |
| -794 bell | 295 | 7.2 | 14.5 | 906 | 377 | 217 | 608 | 52 | 2.2 x 5.0 |
| -775 copper | 287 | 6.7 | 19.5 | 407 | 351 | 218 | 607 | 48 | 1.8 x 9.5 |
| -475 | 123 | 1.24 | 78.9 | 709 | 534 | 266 | 584 | 97 | 1.4 x 7.0 |
| -441 throat | 110.7 | 1.00 | 99.4 | 778 | 557 | 275 | 573 | 120 | 1.16 x 7.0 |
| -401 | 116 | 1.10 | 91.1 | 767 | 564 | 284 | 557 | 114 | 1.26 x 7.0 |
| -367 | 129 | 1.36 | 74.2 | 775 | 592 | 291 | 549 | 86 | 1.5 x 8.0 |
| -304 | 162 | 2.16 | 48.8 | 717 | 578 | 304 | 543 | 63 | 1.8 x 9.5 |
| -6 | 175 | 2.5 | 8.8 | 410 | 385 | 339 | 524 | 71 | 1.8 x 9.5 |

**Two dimensions.** I solved conduction in half a channel pitch with the local coolant film on every wetted face, for the shared geometry. The fin model reads low on the methane side:

| Station | Fin model, gas and methane side | Two-dimensional, mid channel | over the rib |
|---|---|---|---|
| Throat | 849, 621 K | 867, 674 | 856, 654 at the corner |
| Cone, z -367 | 855, 661 | 863, 703 | 844, 673 |
| Barrel, z -146 | 680, 561 | 692, 600 | 683 |
| Bell under the joint | 918 | 932 | **989** |

Add 40 to 50 K to every methane-side copper number above. The wall then reads 740 K at a correction of 1.00, under the 774 K at which clean methane left no carbon in NASA-sponsored tests ([P](https://ntrs.nasa.gov/citations/19910011994)); at 1.15 it needs the 5 percent film and reads 750. In the bell the sign turns over: nickel alloy ribs do not carry heat, so the wall over a rib is the hot spot, 57 K above the mid-channel. Copper cools through its ribs, nickel only through its web. Hence the different proportions of the two walls.

**Coking and sulfur** (FF 9.4). For a reused copper wall sulfur comes first: 1 ppm of hydrogen sulfide roughened and closed channels. The drawing states 0.1 ppm as a limit of the part.

**Transcritical heat transfer.** Methane stays above 520 bar, 11 times its critical pressure, far from the deterioration of FF 9.3.

**Curvature.** The methane bends round the throat with its centre of curvature outside the chamber, so it is thrown at the hot wall. Ito's factor [Re (r/R)^2]^0.05 is 1.24 on the upstream arc and 1.42 on the short downstream one, and needs 33 mm to develop. At the corner into the barrel the sign turns and the factor is 0.8 at z -305 to -254. Neither is in the table. The gain falls where we want it. The loss lifts the methane-side copper at the corner by about 70 K and makes it the hottest methane-side metal: 650 K at 0.85, and with two-dimensional effects about 770 at 1.00. So the channel must stay 7 mm high to z -300 and open only after the corner.

**Roughness.** The equivalent sand roughness of 15 um (`ks_ch`) stands for a printed channel. NASA reports 15 to 20 um average as built, 5 to 8 um on good chambers ([P](https://ntrs.nasa.gov/citations/20170008942)); sand roughness is 2 to 8 times that average. So 15 um asks for a good chamber. Write it on the drawing as a friction factor with limits, 15 plus 10 minus 5 um, and prove it by flow on a cut channel.

**The gas side cannot be smooth.** At the throat the wall gas has 42 kg/m3 and the shear is 18 kPa, so the viscous length is 0.04 um and the sublayer 0.2 um thick [C]. A finish of 0.4 um average, say 2 um of sand, has a roughness Reynolds number near 48, where 5 is smooth and 70 fully rough. Bartz knows nothing of this. It is my strongest reason for not trusting 0.85, and the reason for 0.4 um on the hot wall from z -330 to -560.

**Closeout, return, jacket.** 3 mm of copper (`t_close`) over the channels. At the injector end the methane turns through 180 degrees and runs back 150 mm in a 6 mm gap (`h_ret`) at 68 m/s (`v_ret`) to the outlet ring; that keeps the flange plane free of high-pressure joints. Jacket of alloy 718, 11 mm (`t_jacket`) and 21 mm (`t_jk_top`), at 394 MPa (`s_jacket`) and 492 MPa (`s_jk_top`) of hoop stress. At the 18 mm of the first draft the second stood at 93 percent of its limit at nominal pressure and passed it at the 90 percent mark of the pump pressure. **Draw 21 mm at the top.**

**Outlet ring MCC-H04.** One outlet of 95 mm bore serves all channels. A ring of constant 50 mm bore would run at 110 m/s with 14 bar of head, against 120 bar in the channels: 6 percent between near and far channels. Taper it: 62 mm at the outlet, 72 m/s and 6 bar, down to 30 mm opposite.

### 7.5 Stress, strain and life

- **Web.** Temperature falls 221 K (`dT_web`) through 0.7 mm at the throat: 780 K (`T_wg_t`) on the gas side, 559 K (`T_wc_t`) on the methane side, methane at 277 K (`T_F_t`). Pressure difference p, channel w, wall t: edge bending p w^2/(2t^2). The worst station is **not the throat**. At z -475, 30 mm below it, the channel has opened to 1.54 mm behind a wall still 0.7 thick, and the gas pressure has already fallen: 52 MPa of difference gives 126 MPa, against 75 at the throat. Rupture life there for as-pressed GRCop-84 at the mean wall temperature is 14 hours, and half an hour at a Bartz correction of 1.00, against a need of 4 (20 flights of 180 s, factor 4; the lines are stretched beyond their tests). The proposed 1.40 mm channel gives 103 MPa and over 100 hours at 1.00. **The wall ramp must run ahead of the channel ramp on the bell side of the throat.**
- **Ribs.** Tension p w/rib is 55 MPa at the throat, 76 at z -475 as shared. The bond of the closeout carries the same.
- **Strain.** alpha (T_hot - T_mean of the cold metal)/(1 - nu). With two-dimensional temperatures the first throat gave 19e-6 x (867 - 0.5(674 + 281))/0.66 = 1.12 percent, not 0.99. The wall of today gives 1.01, against 1.04 percent (`eps_liner`) of the one-dimensional table, which now takes all three temperatures at the throat. Its first row mixed the hottest places of three stations and read 0.87. The strain hardly depends on the wall design, because the closeout always sits at coolant temperature. A warmer closeout, not a cooler hot wall, would lengthen life.
- **Cycles** by the shared worst-sheet line: 114 (`N_liner`) at a concentration of 2; 122 with the two-dimensional temperatures; 87 (`N_liner_100`) with the heat of Bartz taken in full; **48 (`N_liner_3`) at a concentration of 3, against a need of 80.** NASA's lower confidence line for bar gives 440 for the same strain. Part of that spread belongs to the material data. But a wall that passes only when the kindest of two concentrations is chosen has not passed, so the row stays red and the play of the chamber owns it (`red.csv`). No table shows a cure for free. Two walls pass by this sum and a third misses by one cycle, all with a web of 0.6 mm:

| Film | Channel height at the throat, mm | Cycles at concentration 3 | What it costs |
|---|---|---|---|
| 7 percent | 6.5 | 86 | about 0.5 percent of impulse, no pump pressure |
| 6 percent | 6.0, barrel 8.0 | 83 | about 0.35 percent, and 57 bar more at the methane pump |
| 5 percent | 5.5 | 79 | about 0.25 percent, and more pump pressure than the second |

A fourth way leaves the wall as it is and measures the concentration: a cut channel, its web printed or rolled as in the part, pulled and pushed at temperature. 3 is an assumption [A]; 0.6 mm of web is not shown in print for this alloy either (0.76 mm channels were held to 0.025). The section chooses, shows the sum on the real solid, and says what it gave away.
- **How it really ends.** Each cycle the hot web yields in compression, is stretched when it cools, and bulges a little into the chamber until it thins and splits at mid channel: the dog house. A strain line misses this. The right model is one channel sector with rate-dependent plasticity over 20 cycles, reading the thinning per cycle (MM 3.2). It has not been run, and the part must say so.
- **Coating MCC-H13:** none. A nickel-chromium layer of 50 um would lower the copper by 20 K and add an interface that sees 100 MW/m2 and one percent of strain.

## 8. Bell

### 8.1 Area ratio and contour

26 (`eps`) suits a first-stage engine: exit pressure 1.05 bar (`p_e`), so sea-level thrust loses little and vacuum impulse stays at 344.5 s (`Isp_vac`). At 34 the vacuum impulse would gain 5.5 s, sea level lose 0.8, and the exit pressure fall to 0.75 bar.

Canted parabola, x and r from the throat in mm: start N at 23.6, 117.9 with 34 degrees (`theta_n`); end E at 1,354.3, 564.3 with 8.5 degrees (`theta_e`); control point 495, 436. The length is 0.8 (`k_bell`) of a 15 degree cone. My reading of NASA's chart for this ratio and length is 31 and 9 degrees (SP-8120, figure 5, page 15).

I ran an axisymmetric Euler solution of the whole bell, about 140 by 30 cells, constant effective exponent, at several angles [C]:

| Entry, exit angle | Divergence efficiency | Lip wall pressure, bar | Lip Mach |
|---|---|---|---|
| 34, 8.5 | 0.993 | 1.52 | 3.46 |
| 30, 8.5 | 0.992 | 1.56 | 3.46 |
| 32, 8.5 | 0.993 | 1.54 | 3.46 |
| 34, 7 | 0.993 | 1.67 | 3.42 |
| 34, 10 | 0.992 | 1.38 | 3.50 |

**The angles are worth less than 0.1 percent of thrust and 20 percent of lip pressure. Choose them for separation and side load.** The shared 0.990 (`eta_div`) is slightly low. The exit is far from uniform: 0.18 bar on the axis, 1.5 at the lip, and an internal shock from the curvature jump at N (FF 7.1). A characteristics solution with equilibrium gas should replace mine.

### 8.2 Separation margin

NASA's fit for the wall pressure at separation is 0.583 (p_a/p_c)^0.195 of ambient = 0.205 bar here; Schmucker's at Mach 3.46 gives 0.34; the fixed rule gives 0.405. The lip has 1.52, or 0.84 by the shared one-dimensional estimate with 0.8. Margins run from 2.1 (`sep_margin`) to 7. The bell flows full at sea level at full thrust, and still at 55 percent of chamber pressure by the harshest pair. Below that the parabola's internal shock allows restricted separation. That is a loads case and nothing else in this brief.

### 8.3 Joint at area ratio 7

Copper above, nickel below. Moving the joint toward the lip costs about 12 kg per unit of area ratio and buys a cooler nickel wall. At 7 (`eps_j`) the nickel starts at 14.5 MW/m2 and is the hottest metal in the engine relative to its limit: 906 K by the fin model, 1,004 at a correction of 1.00, and 57 to 70 K more over the ribs, against 1,050. **There is no margin for the correction of 1.15.** Options: joint at 9 (flux 12, 23 kg more), a 0.7 mm web in the top 150 mm (50 K cooler), or a film. I take the thinner web, which still holds at 2.2 mm, with the joint at 9 as fallback.

### 8.4 The bell wall

Hot wall milled from alloy 625, 480 channels, skin welded along each rib. The shared web of 0.8 mm spans 3.0 mm with 61 to 64 MPa behind it:

- elastic edge bending 64 x 9/(2 x 0.64) = 450 MPa;
- plastic collapse of a clamped strip at 4.6 S (t/w)^2, so a factor of 1.5 needs a yield of 280 to 294 MPa;
- annealed alloy 625 has about 240 to 290 at 450 to 650 K [A].

It would not burst. It would dish on the first pressure. **Now: channel 2.2 mm, web 0.7 mm at the joint, 0.8 at 150 mm, 1.1 at the lip, height 5.0 to 5.4 mm.** Required yield falls to 190, 145 and 84 MPa. The lip can afford the thickness: its flux is 5.5 MW/m2 and the wall there stays at 520 K.

**Weld of skin to rib.** Rib pull p w / rib is 77 MPa at the joint and 27 at the lip. The weld must be at least 0.8 of the rib wide. Skin 1.2 mm: 107 MPa in bending.

### 8.5 Rings, lip, exit manifold, side load

- **Exit ring NOZ-H03.** Two downcomers feed a torus. At 50 mm bore the quarter flow runs at 30 m/s with 1.9 bar of head; at 55 mm, 25 m/s and 1.3. Channel inlets take 2.5 to 3 bar. Take 55 mm and the 480 restrictors (NOZ-H10) can stay below 5 bar and hold the spread at 3 percent. Wall 9 mm in alloy 625 at 654 bar and 230 MPa.
- **Lip.** The cold ring at 143 K and a wall at 520 K meet within 15 mm. The lip ring NOZ-H07 is a thin tongue so that it can follow.
- **Stiffening rings.** Five hat sections, 30 x 30 x 1.5 mm. The channel wall is itself a sandwich: 9.6 mm3 of inertia per millimetre, as stiff as 4.9 mm of plate. A panel between rings buckles under external pressure at 19 bar after a knock-down of 0.75, and the 40 kN side load gives 41 MPa of bending against 300 critical. **The rings are not there for buckling. They are there for ovalising**: the two-lobe tone of the lip is 34 Hz with them [C], low enough for a turbulent separation line to find. Clips let the bell grow 3.2 mm in radius inside cold rings; a welded ring would print itself into the hot wall.
- **Side load.** 40 kN (`F_side`) has no source. I found no public figure for this bell. The joint has 60 studs M12 with 3,390 kN of preload against 1,470 kN of ring pressure and 24 kNm of side moment, 72 N/mm of line load: comfortable. The chamber flange with 52.55 kNm (`M_mcc_side`) would notice first.
- **Joint flange.** The seal on the methane side holds 545 bar. On the flame side I would fit no ring, because a seal there melts first, and fill the gap with a methane bleed of 0.05 kg/s [A] through six notches. MCC-K02 stays open in the register.

**Extension.** None. An area ratio of 26 needs no uncooled skirt.

## 9. Stability

### 9.1 Tones

Chamber at 1,249 m/s (`a_c`): 1L 1,792 (`f_1L`), 1T 2,091 (`f_1T`), 2T 3,469 (`f_2T`), 1R 4,352 (`f_1R`), 3T 4,772 Hz. The gas near the face is not yet burned and slower, so the real transverse tones lie 5 to 20 percent lower (FF 6.1).

### 9.2 The ox post is an organ pipe

Purdue's tests made post length famous: with the same burner, a 14 cm post was violently unstable, 8.9 cm marginal and 19 cm on the boundary ([P](https://arxiv.org/pdf/1711.00981), [P](https://ntrs.nasa.gov/citations/20150016521)). Take our post as a line of density 159 kg/m3 and sound speed 474 m/s with the dome behind it and the chamber in front, a quarter of the drop at the inlet and the rest at the exit. Flow swing at the exit per relative swing of chamber pressure [C, linear, one-dimensional]:

| Acoustic length, mm | at 1L | at 1T | at 2T |
|---|---|---|---|
| 134 | 5.0 | 2.8 | 4.8 |
| 146 | 3.9 | 1.6 | 3.4 |
| 158 | 2.6 | 0.8 | 1.4 |
| **170** | 1.6 | **0.2** | **0.3** |
| 182 | 0.9 | 0.8 | 1.2 |

At 170 mm the post is three quarter-waves long at 1T and five at 2T, and its mouth is a wall to both. The round chamber gives us that: 2,091/3,469 is 0.603. Acoustic length is not metal length: add 6 mm for the ends and divide by 1 - M^2 with the gas at Mach 0.29. Metal length 147 to 151 mm gives 167 to 171. The shared 128 mm gives 146. If the true 1T lies 10 percent lower, the best acoustic length is 189 mm and the nipple 27: the tuning must stay replaceable.

**So: 140 mm in the body with the thicker plate, and a screwed inlet nipple INJ-J07 of 7 to 11 mm that carries the inlet restriction.** The tuning is then a replaceable part. Two nipple lengths, 5 and 13 mm, on alternate posts widen the band. The price: a post that does not answer does not absorb either. At 134 mm the posts would take energy from 1T at about 66 per second; at 170 mm, 9. Whether deaf posts beat absorbing ones depends on the flame, which no open source settles for gas-gas methane.

### 9.3 Dome and manifold

The dome is a drum of 347 mm bore. With the thin plate its height was 116 mm and its height mode 2,093 Hz: within 0.1 percent of the chamber's 1T. The thicker plate leaves 104 mm (`h_odome`) at 486 m/s (`a_O6`) and moves it to 2,334. Its lateral modes are 820, 1,360, 1,706 and 1,871 Hz. The fuel manifold has 893, 1,480, 1,857 and 2,036 Hz; the last is 3 percent from 1T, with three lobes against one, which couples weakly.

### 9.4 Absorbers, baffles

**Evidence first.** NASA's absorber guide lists open area against result: 5 percent of the face did nothing at 1,800 Hz in the J-2; 9.3 was marginal and 18.5 percent worked in the lunar ascent engine; its rule is an open fraction above 3/f^2 (SP-8113, table IV and figure 30, [P](https://ntrs.nasa.gov/citations/19750020175)). With f in kHz, the reading that fits its own table, the rule asks for 0.69 of the face at 2.09 kHz. No absorber does that.

**What fits.** The outer elements leave 10 mm to the wall, so no pocket fits on the face. The ring INJ-H07 stands in the fuel manifold: 24 upright pockets, 26 x 8 mm, at radius 177 to 187, opening into a corner slot at z -10 to 0. Open area 50 cm2, 5.2 percent. Sixteen pockets serve 1T with depths of 82, 88, 94 and 100 mm for gas between 850 and 1,250 K, eight serve 2T with 50 to 56 mm. Standing in 823 K gas fixes their wall temperature, which is the best defence against detuning. Plugs INJ-H08 trim the depth. They block 63 percent of the fuel's way in; the rest passes at 50 m/s for 0.7 bar.

**Baffles.** FF 6.5 gives lengths of 70 to 105 mm for this bore. A blade in the first 80 mm sees 20 to 40 MW/m2 on both sides. The only coolant at hand is methane-rich gas at 823 K; at 8,800 kg/m2s through 3 mm passages it takes heat at 52,000 W/m2K, so the passage wall stands at 1,200 to 1,590 K. A baffle would need cold methane led through the injector body. **No baffle.** If calculation with a flame response shows 1T growing, the remaining choices in order are post length, outer row velocity ratio, a chamber 10 percent narrower, and a cold-methane baffle.

### 9.5 Chug and the middle band

Treat the chamber as one volume with a fill time of 1.27 ms, both gas streams with their drops and lines, and one burning lag. The shortest lag that can sustain an oscillation [C]:

| Drop, both sides (post of 170 mm except in the shared case) | Lag, ms | Tone, Hz |
|---|---|---|
| 5 percent | 0.38 | 470 |
| 7 | 0.47 | 412 |
| 10, shared | 0.53 | 342 |
| 10, a quarter of it at the inlet | 0.60 | 326 |
| 15 | 0.86 | 284 |

The flame's own lag is about 50 to 100 mm at 150 to 200 m/s, 0.3 to 0.6 ms. So **10 percent is not lavish for this engine**. The model lumps all burning at one instant and errs on the safe side; a spread flame is steadier. NASA's gas-gas handbook (pages 77, 78, 93) found impinging elements steady above 10 percent on the fuel side. Its coaxial and swirl elements went the other way: high fuel drop came with 600 to 1,100 Hz, low drop was steady. That contradicts this model for our kind of element. So do not buy stability with 15 percent, which would cost 11.5 bar at both turbine exits. Keep 10 (`dp_inj_O`, `dp_inj_F`) and compute the flame transfer function of one element.

## 10. Where the performance goes

| Loss | Efficiency | Basis |
|---|---|---|
| Unmixed core | 0.985 (`eta_er`) | assumed; NASA full-flow elements 0.97 or better, uncertainty 0.04 to 0.06 |
| Film and wall bias | 0.993 (`eta_mr`) | film alone 0.9964 [C], outer row the rest |
| Finite rate in the bell | 0.996 (`eta_kin`) | assumed; high pressure keeps it near equilibrium |
| Divergence | 0.990 (`eta_div`) | my Euler run says 0.993 |
| Boundary layer | 0.988 (`eta_bl`) | assumed; the heat lost to the wall comes back through the methane |

The product is 0.953 (`eta_isp`): 344.5 s against 361.6 s (`Isp_id`). One percent of characteristic velocity is 3.4 s. The mixing term is the largest unknown of the impulse.

## 11. Torch hardware (IGN), as geometry only

Three torch bodies in Monel K-500, each with two plugs, a flange and a tube. The main one passes through the lid, the dome, the plate and the fuel manifold in the tube INJ-J09 of 22 mm bore. Four things must be real about it: the tube is one piece with the interpropellant plate, so that no joint meets the other gas; the free end grows 0.8 mm more than the dome and slides on two split rings (INJ-K07); the plug thread M14 has a solid nickel washer; oxygen and methane tubes carry different threads.

## 12. Drawings and whether the parts can be made

Datum A is the axis of the element field, B the chamber flange plane, C the oxygen-rich duct bore. Joint fits are rows of [joints.csv](joints.csv). Rules for making and drawing: MM 5 and 6.

| Part | Sizes and tolerances that carry the function | Surface, Ra in um | Can it be made as drawn? |
|---|---|---|---|
| OPB-H03 body with posts | 60 posts: position 0.10 to A, bore 9.3 +0.02, tangential holes 2.7 +/-0.02; metering holes 1.36 +/-0.01 | bores 0.8, seal faces 0.4 | Probably. Stop: loose powder behind 84 posts cannot be seen, only weighed and flowed |
| OPB-H02 liner | outside 224 h6, 24 holes 14 +0.05 at 0.15 position, edges R 0.5 | 1.6, no burr | Yes |
| FPB-H03/H05 | weld ring centred on the mean-temperature plane; post concentric to sleeve 0.05 | 0.8 | Doubtful: Monel to 718 in 30 mm section has no public proof I found |
| INJ-H01 body | post position 0.05 to A over 140 mm, plate 34 +/-0.3, root R 1.5 min, B flat 0.03 | posts 1.6, bores 0.8 | **Not proven.** Gap between posts 7.2 mm, 109 deep: no cutter reaches it. No public part of this size in K-500 |
| INJ-J01 post | bore 10.32 +0.02, outside 13.32 -0.02, over the last 4 mm to 11.92 -0.03, runout 0.05, lip 0.8 +/-0.05 | 0.8; tip 0.4 | Only as part of the body |
| INJ-J03 sleeve | bore 15.20 +0.02, 32 long, outside 17.3 | 0.8 | Yes |
| INJ-J05 face plate | 216 bores 15.20, closing to 13.99 +0.02 over 4 mm at the lip plane, on a pattern scaled 0.9969; 60 holes 7.7 for the tie bolts; 12 thick, flat 0.05, rim 353.5 cold | flame side 0.8 | Yes; brazing 216 sockets without a leak is the risk |
| INJ-H07 pockets | depths 82 to 100 +/-0.5, slot 8 +/-0.1 | 1.6 | Yes |
| MCC-H01 liner | web 0.70 +/-0.05, channel width +/-0.03, height +/-0.05, throat bore +/-0.10, profile 0.10 to A | gas side 0.4; channels by friction factor | **Not in one piece on record.** 780 mm tall and 640 wide against public chambers up to 156 kN and 97 bar, one in two halves ([P](https://ntrs.nasa.gov/citations/20190033311)). 0.76 mm channels were held to 0.025 |
| MCC-H03 jacket | bond to copper over full area, 21 at the top | outside 3.2 | Published in kind (625 on GRCop); peel at the ends is the limit |
| MCC-H05 flange | B flat 0.03, 40 holes at 0.2, spigot 389.7 g6, seal face to A 0.05 | seal 0.4 | Yes |
| NOZ-H01 bell wall | web +/-0.05 along the taper, contour 0.25, throat to exit axis 0.3 | gas side 0.8 | Yes in kind; skin weld is the risk |
| NOZ-H03 exit ring | bore 55, wall 9 +1, lip tongue 1.2 | 1.6 | Yes, as welded halves |

The liner's web is the smallest number with the largest effect: 0.05 mm is 13 to 16 percent in bending stress and 10 K. Measure it by ultrasound in every channel at three stations, before the jacket hides it.

**Mass.** MCC: 81 kg of copper, 71 jacket, 35 flange, 31 rings and studs, 218 in all (150 in the first draft). INJ about 270 (230). NOZ: wall 70, exit ring 57, hats 17, top ring and flange 35, 179 against 205 (`kg_NOZ`). Estimates by area; the solids decide.

## 13. What goes wrong, and what the bench teaches

This list is judgement [A]; I opened no source for it.

- **A leak check passes and the engine still has a crack.** A post root crack opens hot. Look at the 217 roots with a scope from the fuel side before the sleeves hide them.
- **The hot wall fails where the pattern repeats.** Streaks at every 7.5 degrees come from the outer row. Streaks at random come from dirt. One streak alone is one bad element.
- **A blocked channel shows no sign cold.** Flow every one of the 336 against its neighbours; the acceptance is 3 percent, not "open".
- **Hot-gas parts grow the wrong way round.** Copper face against Monel plate, cold ring against hot lip, tube against dome. Draw every one hot and cold.
- **Blanching.** The copper turns pale and rough where mixture ratio swings between rich and lean. It loses conductivity first and thickness later.
- **Seals fail at the corner nearest the flame.** Heat relaxes the spring long before pressure moves the flange.
- **First touch: the throat.** A fingernail finds a rib print-through of 0.05 mm that a photograph hides.
- **First look:** whether channels run straight through the throat, whether ribs exist at the joint, and whether the two gases share a seal.

## 14. How to know each answer is right

| Claim | Number | Check that could break it |
|---|---|---|
| Throat flux | 103 +/- 25 percent | the same method on a published calorimeter chamber |
| Hot web | 780 to 880 K, 221 K through it at the throat | three-dimensional conjugate run of one 7.5 degree sector, two grids, energy balance within 1 percent |
| Coolant friction | 116 bar | measured friction of a cut printed channel |
| Liner life | 48 to 122 cycles | viscoplastic sector, thinning per cycle |
| Post flow spread | 3 percent | flow field of both manifolds with all 216 posts as resistances |
| Plate limit | 90 bar | solid with holes, ligament peak below yield |
| Tones | 1,792, 2,091, 3,469 Hz | eigenmodes with a sound-speed field; dome and posts attached |
| Lag margin | 0.60 ms | transfer function of one element, large-eddy, forced at five tones |
| Vane-ring temperature | 600 +/- 30 K | scalar mixing on the real OPB solid, checked first on the public jet-in-can data |
| Bell thrust | 0.993 divergence | characteristics with equilibrium gas |
| Separation | 1.5 bar at the lip | wall pressure against the published fits, all three |

The two-dimensional and Euler runs, the acoustic line model and the lag model are mine, written for this brief and checked against one another only. None has met a measurement.

## 15. Questions a visitor will ask, and where the part answers

| Question | On | Answer in short |
|---|---|---|
| Can I print the chamber? | MCC-H01 | Not in one piece on any machine with public proof |
| What if the chamber runs at 260 bar? | MCC-H01 | As drawn, the oxygen pump cover opens first, near 233 bar. With nineteen changed sizes every row of the table passes at 260 (`step_up.py`); the wall then carries 7.5 percent of film |
| What if one channel is blocked? | MCC-H01 | The web behind it loses its sink. No sum here says that it survives |
| Why not cool with oxygen? | MCC-H01 | A crack would feed oxygen to a fuel film on hot copper |
| Why is the bell not copper too? | NOZ-H01 | Below 15 MW/m2 nickel holds and weighs less |
| What holds the face plate? | INJ-J06 | 60 tie bolts against 221 kN, each in a land between the flames |
| Which part keeps the gases apart? | INJ-H01 | One plate, no seal |
| What if a post cracks? | INJ-J01 | Oxygen-rich gas burns inside the fuel manifold: no fallback |
| Why 216 elements? | INJ-J01 | Gap against tolerance, ligament against flow |
| Why no baffles? | INJ-H07 | Nothing at hand can cool them |
| Is it stable? | INJ-H07 | Nobody can say from open data; section 9 gives the margins |
| Why does the oxygen preburner not burn its walls? | OPB-H02 | Fuel is 1.3 percent, flame in the core, nickel wall |
| How long will it last? | MCC-H01 | 114 cycles by the worst sheet line, 48 if the corner of the channel doubles the strain once more, thinning not counted |

## 16. The edge of what is known

Open literature has no wall heat flux for gas-gas methane at 230 bar, no flame response for such an element, no creep line for GRCop-42, no ignition threshold for printed K-500 at 430 bar and 600 K, and no side load for this bell. Each of the five moves a dimension here. NASA's oxygen-rich preburner of July 2026, in an oxide-strengthened nickel alloy, came through sixteen tests at up to 103 bar and mixture ratios down to about 27 with one eroded patch near the face (abstract cited in 3.3). If that alloy has a public threshold at our pressure, the liner, the hot necks and the turbine housing change metal. The largest single gain left in this section is not efficiency. It is a measured film and wall flux, which would let the film fall from 3 percent to 1 or tell us that it must be 5.
