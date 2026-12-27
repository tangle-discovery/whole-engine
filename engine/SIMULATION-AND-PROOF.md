# Simulation and proof

**Calculated, never built.** This brief sets out the calculations that carry load, heat, flow and vibration through the solids of this engine, and the published measurements that decide how far each calculation may be believed. It holds no fuelling, ignition, start, shutdown or running procedure, no process settings and no shop files. No maker has seen it. Not for weapon use.

Three marks follow the numbers. **P** is published, with a link. **C** is calculated: the sum is in [proof_sums.py](proof_sums.py) unless another file is named. **A** is assumed. A symbol in back quotes is a row of [numbers.csv](numbers.csv). Textbook matter is not repeated: "FF 9.2" means section 9.2 of the handbook *flow and fire*, "MM 2.6" section 2.6 of *metal, motion and light*.

> **Editor, 26 December 2026.** Every request of this brief has been ruled on: [RULINGS.md](RULINGS.md) has the list. Where the text says "first draft" it tells what was found wrong and why, because the sum that threw a size out is worth reading. A number followed by its symbol is the value of today and is rewritten from [numbers.csv](numbers.csv). A figure without a symbol was worked out by its author on the table of that day; run the section program for the figure of today. Where the two differ, the table rules.

## 1. What the first sums already say

No three-dimensional field solution has been run on these solids yet. Screening sums on the shared sizes already move the design in nine places. They come first because a mesh cannot repair them.

| # | Finding | Sum | What must change |
|---|---|---|---|
| 1 | **Both rotors whirl as drawn.** The first shaft mode sits near 14,960 rpm (oxygen) and 15,020 rpm (methane), below running speed. The damper rings stand at the pump end, where that mode hardly moves. The tip force of the turbine drives it | Log decrement with undamped ball bearings: +0.07 and +0.06 without tip force; −0.15 and −0.18 at a tip force coefficient of 1.5; −0.28 and −0.33 at 2.4 (C). MIT measured 2.4 to 4.0 on unshrouded turbines ([NASA](https://ntrs.nasa.gov/citations/19940029671), abstract, P) | Damping at the hot bearing. The turbopump lead reached the same verdict with other matrices and draws a damper bush there. In our program that bush holds even at 4.0 with every gap doubled: +1.7 and +0.25 (rung 10) |
| 2 | **Eleven and thirteen diffuser vanes shake the shaft.** A net side force appears when k times the vane count lies one away from a multiple of the blade count | 1 × 11 = 12 − 1 and 1 × 13 = 12 + 1: the strongest case there is, at 4,400 and 6,400 Hz (C) | A count that shares a factor with 12 never does it. The turbopump lead's 15 leaves three nodal diameters, 10 or 14 leave two. Confirm on the wet modes of rung 11 |
| 3 | **The impeller eye grows by as much as the ring gap.** | Free thin ring u = ρω²r³/E: 0.18 mm on a gap of 0.15 mm (`c_ring_O`), 0.17 mm on 0.12 mm (`c_ring_F`). A solid disc rim grows a sixth of that (C) | J-A11, J-F12 and J-F13 carry a cold gap and a running gap in joints.csv, 0.27 to 0.33 and 0.12 to 0.18 mm on the oxygen side. The truth lies between the two figures and only the solid gives it |
| 4 | **The rings are softer than the first table said.** | Short-seal theory at the shared leak: 142 against the 202 MN/m of the first draft, 100 against 142. Second criticals fell to 26,800 and 35,700 rpm: margins of 22 and 12 percent, not 39 and 25 over running speed (C) | The table now holds the turbopump lead's lower pair for a rough bore, 93 MN/m (`k_seal_O`) and 76 MN/m (`k_seal_F`), and the pass mark has moved to the log decrement, until a ring calculation has met thirteen measured seals (section 7, B2) |
| 5 | **The pocket of the oxygen balance piston may be 2.5 mm deep, not 3.** Deeper, the liquid in it answers too late and feeds an axial oscillation | Stable only while gap stiffness < Aρc²/depth: 5,992 against 4,960 MN/m at 3 mm (C; stiffness from `turbopumps.py`; ρ and c at 200 bar and 110 K from [NIST](https://webbook.nist.gov/chemistry/fluid/), P) | Total liquid volume joined to the pocket, holes included: at most 46 cm³ oxygen, 35 cm³ methane |
| 6 | **Every wet wall is rough.** | Smooth means ks below 0.07 to 0.17 µm. A finish of Ra 0.8 µm gives 190 to 480 wall units and doubles skin friction (C) | The drawing's finish sets the efficiency, and with it the pump pressure. Cold-air turbine tests are smooth and cannot show this |
| 7 | **The oxygen wheel's mean stress left out its bore.** | 191 MPa became 210 with a bore of 18 mm: the disc term carries (b³−a³)/(b−a), the blade term b/(b−a) (C) | Corrected: 222 MPa (`s_disc_O`) with the bore of today. A flat disc shows 454 MPa at the bore, 600 at 115 percent speed, against a yield of 641 MPa (`Sy_K500_hot`) |
| 8 | **The heat step loads the shaft nearly as hard as the torque.** | Where the temperature slope starts, σ = 0.353 E α T′ √(rt): 195 MPa on the oxygen shaft, 295 on the methane shaft, beside 268 and 356 from torque (shear × √3); the dams themselves 73 and 123 (C, thin-shell formula on a thick shaft, so an order of size) | The slope must start gently. J-A19 said 200 K over 60 mm; stations say 537 less 108 K, about 430, and the joint table now does too |
| 9 | **An impeller disc in dense liquid loses a third to three quarters of its frequency.** | Two nodal diameters: ×0.64 in open oxygen, ×0.33 with a 5 mm gap on one side, ×0.25 on both (C, plane-wave estimate) | No resonance diagram from dry modes is admissible for the pumps |

## 2. One solid, four states

**One geometry.** Every rung reads the same exact solid as the page and the drawing, by part id. A simplified copy is allowed only if a program makes it from the solid and lists what it removed. The first defect we look for in any study is a stress model whose gap, fillet or wall differs from the flow model.

**Four states.** A part has one drawing and four shapes.

| State | Temperature, load | Used by |
|---|---|---|
| D, drawn | 293 K, free | drawing, order of assembly |
| A, assembled | 293 K, bolts tight, shrink fits closed | joints, first clash test |
| C, cold | each part at the temperature of its liquid, still | shrink fits, dam, liner strain |
| R, running | 100 percent point, pressures of the 90 percent marks | flow, stress, all running gaps |

Limits are taken at R with 115 percent speed for wheels and 1.2 times pressure for bodies (MM 3.1). Changes in time are bounded by two artificial cases, a unit step and an even ramp. They bound stresses. They are not a procedure and are never shown as one.

**Gaps are results.** A running gap is the drawn gap plus pressure, spin, heat, shaft orbit and tolerance. The loop is: field pressure and temperature, deformed solid, new gap, new leak, new pressure. It closes when no gap moves by more than 5 percent. For the rings that is 0.0075 mm, so the solid must be exact to 0.001 mm and the mesh nodes projected on the true cylinder. A faceted cylinder of 180 mm needs 940 facets to stay within 0.0005 mm (r(1−cos(π/n)), C).

**What a solid must carry for us:** datum A, shaft axis from the two bearing seats; datum B, the thrust face; named faces for inlet, outlet, each wetted wall with its finish, each contact with its joint id; the cyclic sector count; every fillet drawn, because a sharp inside corner has no stress that converges.

**Handing loads across meshes.** Force, moment and heat are summed on both sides. They agree within 0.5 percent or the transfer is wrong. Small pressure errors matter here: 1 percent on the front of the oxygen impeller is 8.6 kN, more than its ball bearings are meant to carry.

## 3. The ladder

| Rung | Gives | Takes from | Goes back up when |
|---|---|---|---|
| 1 Cycle balance | pressures, temperatures, flows, powers | assumed efficiencies | any efficiency moves by half a point |
| 2 Meanline and through-flow | diameters, angles, work by radius | 1 | 3 to 6 disagree by more than 2 points |
| 3 Inducer | head, suction limit, blade load | 1, 2 | the limit exceeds what the tank gives |
| 4 Impeller, diffuser, volute | head, efficiency, side force, pulsation | 2, 3 | head misses by 3 percent |
| 5 Side cavities, rings, piston | axial force, leak, stiffness, damping | 4, growth from 9 | leak moves by 10 percent |
| 6 Turbine stage | power, efficiency, blade load, heat | 1, 2 | efficiency moves by half a point |
| 7 Injector element, preburners | mixing length, face heat, gas unevenness, damping | 1 | flame reaches the throat, or a streak passes the metal limit |
| 8 Cooled wall | metal temperature, pressure loss | 1, 7 | loss moves by 5 bar |
| 9 Stress, burst, cycles | margins, life, growth | 3 to 8 | any gap moves by 5 percent |
| 10 Rotor | modes, damping, orbit, bearing load | 5, 6, 9 | orbit exceeds a third of a gap |
| 11 Modes in fluid | frequencies, forced stress | 4, 6, 9 | count of vanes or blades must change |
| 12 Growth of the assembly | duct forces, flange load, alignment | 8, 9 | a joint opens |
| 13 Uncertainty | bands, ranked causes | all | a cause is worth a test |
| 14 Optimisation | trade surface | 1 to 13 as fast models | the best point leaves the tested range |

Four loops tie them together: gaps (5, 9, 10), efficiency (1, 4, 6), heat (1, 7, 8, 9), counts (4, 6, 11). Rungs 1, 2, 5, 10 and 13 run on one core in minutes. They run first, every night, and again after each change of a size.

## 4. The rungs

Every rung closes on the same proof of convergence, so it is said once. Three systematic grids, refinement at least 1.3 per direction, observed order, grid band after Roache with factor 1.25 (FF 14.3). The band is quoted for the wanted number, never for a residual. Time steps get the same three-step study. A run counts when mass closes to 0.1 percent, energy to 0.2 percent and the wanted number has moved less than its band over the last third of the run.

### 4.1 Cycle balance

**Equations.** Mass and enthalpy at every node, power equality on both shafts, two gas temperatures; unknown are two pump pressures and two preburner mixture ratios. Fluids: reference Helmholtz equations for oxygen and methane, equilibrium gas with a corresponding-states correction for the burnt gases (`thermo.py`).

**Limits.** Steady, one value per station. Methane-rich gas is not in equilibrium: 80 K (`dT_fpb`) stands in for kinetics. Efficiencies are inputs, so rungs 4 and 6 own the answer.

**Why can the chamber pressure not simply rise?** Pump work grows with pressure, turbine work with the logarithm of the pressure ratio. At 250 bar both pumps need about 95 bar more; at 279 bar 1,021 and 972 bar; at 280 there is no solution. The parts give up before the balance does: as drawn, the studs of the oxygen pump cover leave their range near 233 bar. With fifteen changed sizes 250 bar holds in every row of the table, with nineteen 260 (`step_up.py`). Five points on all four efficiencies buy 300 bar at 818 and 950 bar. With our uncertainty, one draw in three has no balance at 270 bar (rung 13). So the way up is sizes to 260, then efficiency, then gas temperature where the alloy allows it (ARCHITECTURE 4.4).

**Options.** Hand-made solver, chosen: every line can be read. Cantera 3.2.0 and CoolProp 8.1.0 serve as the second route.

**Test.** `check.py` closes both shafts to 4 parts in 100,000 (C). RD-170, opened: published turbine power 189.3 MW, our model 181, 4 percent low. Unopened: the steady points of the DLR methane engine LUMEN ([test](https://elib.dlr.de/219029), [thesis](https://elib.dlr.de/200226/)), 38 to 78 bar. NASA once reported that its own model of the Shuttle engine broke energy conservation when matched to test data ([record](https://ntrs.nasa.gov/citations/19940019971)). So balance the measured data first; a sensor set that does not close cannot judge a model.

**Right when** a change of any input by 1 percent gives the same slope from both routes, and total enthalpy in equals enthalpy out within 10 kJ/kg of throat flow. **Goes wrong:** two tables with different enthalpy zeros; static pressure used as total at the injector; a leak that is pumped twice and counted once.

### 4.2 Meanline and through-flow

**Equations.** Euler work, continuity, slip after Wiesner, profile, secondary, gap and windage losses by correlation; then radial equilibrium on 11 to 21 streamlines from hub to tip (MM 2.1 to 2.3).

**Limits.** Loss correlations come from air at Reynolds numbers of 10⁵ to 10⁶. Our blades run at 2 to 3.4 × 10⁷ (C). Blade height over axial chord is about 26/21 = 1.2, so end walls, not profiles, make most of the loss, and correlations scatter most there.

**Decision.** Use it to choose, never to prove. We carry two loss systems side by side and quote their difference as the model band. TurboFlow 0.1.18 is the open program with real fluids; the hand sums of the turbopump lead are the second.

**Test.** Opened: NASA's cold-air single stage ([1974](https://ntrs.nasa.gov/citations/19740008589)): 0 of 5 points passed flow, efficiency and exit angle together; at 40 percent speed the flow missed by six gates and one efficiency was 70 against 87 percent. A second stage ([1974](https://ntrs.nasa.gov/citations/19740018139)): flow 7 of 7, efficiency 3 of 6, angle 3 of 7. Lesson: an off-design claim needs its own test. Unopened: the two-stage turbine at two tip gaps, [TN D-4388](https://ntrs.nasa.gov/citations/19680005170), nearest to our methane turbine.

**Right when** efficiency from 21 streamlines differs from 11 by less than 0.1 point and the free-vortex hub reaction stays positive. **Goes wrong:** total-to-static efficiency compared with total-to-total. The oxygen stage takes 67 kJ/kg from the gas and lets it leave with 6.7 kJ/kg of motion (C, exit speed 116 m/s from `turbopumps.py`): ten points between the two definitions.

### 4.3 Inducer

**Equations.** Reynolds-averaged momentum with k-ω SST and curvature correction, a transported vapour fraction (Zwart or Schnerr-Sauer), liquid density by pressure.

**No energy equation, and why.** Equal volumes of vapour and liquid cool oxygen by 0.49 K, which lowers its vapour pressure by 0.05 bar: 0.8 percent of the suction pressure of 6.5 bar (`NPSP_O`). Methane: 0.05 bar, 1.1 percent of 4.7 bar (`NPSP_F`) (C, saturation data from NIST). So cold-water tests are nearly true models of these inducers and hydrogen tests are the wrong ones, since hydrogen's thermal effect is its main feature.

**Limits.** Averaged turbulence smears the closure of the vapour pocket and damps its shedding. It finds the head-drop curve within perhaps a fifth in suction pressure (A) and cannot be trusted for the frequency of rotating or surging cavitation. Those need the whole wheel, all three blades, the inlet duct, and at least ten turns.

**Options.** One passage, steady: cheap, blind to alternate pockets. Whole wheel, unsteady: chosen for the last three suction pressures.

**Grid.** 15 to 20 cells across the tip gap of 0.45 mm; 40 round a leading edge of about 0.2 mm, where the suction limit is decided. A smooth grid with an averaged leading edge gives a better limit than the real part.

**Test.** Unopened: NASA's flat-plate helical inducers of 80.6 degrees ([TN D-1439](https://ntrs.nasa.gov/citations/19630000462)) and 84 degrees ([TN D-2553](https://ntrs.nasa.gov/citations/19650002617)). For the thermal model, hot water ([TN D-6809](https://ntrs.nasa.gov/citations/19720015598)) and Hord's hydrofoil in nitrogen and hydrogen ([CR-2156](https://ntrs.nasa.gov/citations/19730007528)). Spent: the Fastrac pump, whose answers we have read.

**Right when** head without vapour is within 5 percent and the suction pressure at 10 percent head loss within 20 percent of the blind case. The tip cavitation number of 0.033 (C) must reappear from the field at the inlet plane. **Goes wrong:** gas in the liquid, prewhirl from the elbow, a tip gap taken cold.

### 4.4 Impeller, diffuser and volute

**Equations.** As 4.3 without vapour. Oxygen is solved as a slightly compressible liquid.

**Why compressible.** At blade passing the wavelength of sound is 0.23 m in the oxygen volute and 0.25 m in the methane volute (C). The scroll is several wavelengths long. A liquid of constant density has an infinite speed of sound and puts the pulsation of every vane in the wrong phase. For head alone constant density is enough.

**Options.** Mixing plane: head and efficiency, no pulsation, no true volute. Frozen rotor: one clock position, misleading. Sliding mesh of the whole pump: side force and pulsation, chosen for one design point and two off-design points. The wheel repeats every 60 degrees and 15 vanes every 24, but the tongue does not repeat, so no sector is honest for side force.

**Rough walls.** A finish of Ra 0.8 µm is 240 to 350 wall units (C, ks = 5.9 Ra, a conversion that scatters by up to four times, [NASA](https://ntrs.nasa.gov/api/citations/20090029914/downloads/20090029914.pdf)). SU2 has rough walls for SST since version 8.4. The wall cell sits at 30 to 100 units and must be taller than the grain. A first cell at one wall unit would be 28 nm tall and means nothing on this wall.

**Grid.** 2, 5 and 12 million cells per passage; whole pump 60 million. The gap between impeller and vanes holds 40 cells along the flow. A blade moves less than half a degree per step.

**Test.** Calibration, open: the ERCOFTAC radial pump, 7 blades and 12 vanes ([Chalmers](https://research.chalmers.se/en/publication/101019)). Unopened: Rocketdyne's laser velocity fields behind two rocket impellers and an inducer ([CR-193939](https://ntrs.nasa.gov/citations/19940022094)). For the volute: Dong, Chu and Katz, J. Turbomachinery 119, 1997, pages 506 to 515, paper not in hand.

**Right when** head is within 3 percent, efficiency within 2 points, torque from pressure and friction equals torque from angular momentum within 0.5 percent. **Goes wrong:** efficiency read without the leaks and disc friction of rung 5. That flatters it by several points and sends a false pump pressure to rung 1.

### 4.5 Side cavities, damper rings, balance piston

This rung carries the most weight for the least money. The front of the oxygen impeller feels 863 kN (`Fax_p_O`); the piston holds the difference of such forces, about 370. That rests on two guesses: static share 0.67 (`R_imp`) and swirl 0.5 (`k_sw`).

**Equations.** Side cavity: axisymmetric averaged flow with swirl at Reynolds numbers of 10⁸. Ring: bulk flow in the film (Hirs), or full field with the rotor whirling at 0, 0.5, 1, 1.5 and 2 times spin. The two force components over whirl speed give stiffness, cross stiffness, damping, cross damping and added mass by a parabola through five points. Piston: two gaps in series with a compressible pocket between them.

**The pocket rule.** Let A be the piston area, K the stiffness from the gaps, R the flow resistance, C = V/(ρc²) the compliance of the pocket. For small motion the damping is (A²R − KCR)/(1 + ω²C²R²). Its sign does not depend on frequency. It is positive only while **K < A²ρc²/V**. Fluid inertia in the lands is left out and may make it worse. The oxygen pocket fails this rule at 3 mm depth and passes below 2.5 mm; methane passes up to 3.5 mm. The rule decides the depth of a groove that a drawing would otherwise leave to taste, and every balance hole that opens into the pocket counts in V. Japan's LE-7 work saw a balance chamber far from its predicted pressure ([NAL TR-1201](https://jaxa.repo.nii.ac.jp/records/41186)), and a [2023 rig](https://www.jstage.jst.go.jp/article/mej/10/6/10_23-00361/_article/-char/en) measured self-excited axial motion. Abstracts read, data not.

**Options for the ring.** Plain-ring theory with a rougher stator: seconds, chosen for all loops. Full field with every hole resolved: 40 to 80 million cells, chosen for the final ring. Measured data scaled: refused, since no test reaches 324 bar over 0.15 mm.

**A warning from the literature.** Childs and Fayolle (J. Tribology 121, 1999, pages 42 to 49) tested liquid hole-pattern seals. Their abstract reports that damping behaved, but direct stiffness came out unexpectedly low. Our plain theory also gives less than the table. Both point the same way.

**Tolerance.** Stiffness goes roughly as 1/gap at given pressure. Over the band of J-A11, 0.12 to 0.18 mm, that is +25 to −17 percent; for the methane rings +20 to −20 (C).

**Test.** Unopened: thirteen hole-pattern seals with varied hole area and depth ([CR-171595](https://ntrs.nasa.gov/citations/19850022746)), the most useful single report for this engine. Then sawtooth seals ([CR-179026](https://ntrs.nasa.gov/citations/19870009386)). Hydrostatic bearing in water at 29,800 rpm ([NASA](https://ntrs.nasa.gov/citations/19940029693)). For side cavities: Will, Benra and Dohmen, J. Thermal Science 21, 2012, pages 197 to 208, wall pressures with and without balance holes. Spent: the SSME preburner pump rings of [von Pragenau](https://ntrs.nasa.gov/citations/19850018583), which our table was built on.

**Right when** the thirteen seals come out in the right order, stiffness within 25 percent, damping within 20, leak within 10. **Goes wrong:** inlet swirl. At mean swirl 0.5 instead of 0.25 the cross stiffness doubles. The swirl brake is a rotordynamic part and must be in the mesh.

### 4.6 Turbine stage

**Equations.** Compressible averaged flow, SST, real-gas tables, rough walls, conduction in blades and vanes. Mixing plane first, then the whole ring.

**Reynolds number.** The Reynolds number is some hundred times that of the cold-air rigs; transition does not matter, finish does. At Ra 0.8 µm the rough friction is about 2.3 times the smooth value (C, plate formula). A coated or printed blade at Ra 6.3 has 3.8 times. So a method can pass every cold-air test and still be optimistic here. It takes two tests: aerodynamics on a cold stage, roughness on a rough cascade.

**Options.** Whole ring sliding, 74 passages, 220 million cells: chosen once per turbine, because 37 vanes and 29 blades share no factor. The first draft's 31 and 43 share none either. Harmonic balance: ten times cheaper, chosen for design changes. Large eddies: at 3 × 10⁷ out of reach.

**What it must deliver.** Work and flow; blade force at 13,567 Hz (`f_vp_O`) and 22,933 Hz (`f_vp_F`) for rung 11; force against shaft offset for rung 10; wall heat with a 100 K streak on one vane; loss per 0.1 mm of tip gap. The earlier turbine play found 0.18 to 3.46 K of work per 0.08 mm from different programs, so that slope is not yet knowledge.

**Test.** Unopened: [TN D-4388](https://ntrs.nasa.gov/citations/19680005170); a single stage with shaped casings, where the abstract already says a recess loses less than a shorter blade ([TM-79025](https://ntrs.nasa.gov/citations/19790003844)); the maps of the two-stage E3 turbine ([CR-168289](https://ntrs.nasa.gov/citations/19900019237)), its design efficiency being known. MIT's force data by configuration ([NASA](https://ntrs.nasa.gov/citations/19940029671)), only the range is spent.

**Right when** flow is within 2 percent, efficiency within 2 points and the change with gap within a quarter. **Goes wrong:** averaging. A mass-averaged and a mixed-out total pressure differ by more than the difference between two designs. The averaging goes into the lock file.

### 4.7 Injector element and preburners

**What is real gas here and what is not.** Both streams of the main element are gas: 170 kg/m3 (`rho_O7`) of oxygen-rich gas within 2 percent of the ideal law (C). So the main flame needs no dense-fluid model. The preburners do: liquid oxygen at 108 K enters far above its critical pressure and passes through its density step inside the flame. The two problems get two solvers.

**Equations.** Filtered momentum, energy and species; tabulated flamelets for the main element, finite-rate chemistry with a high-pressure methane set for the fuel-rich burner, where soot precursors and slow reforming decide the 80 K (`dT_fpb`) shortfall. Peng-Robinson or Soave with volume correction for the oxygen core.

**Limits.** At 230 bar the reaction zone is thinner than 0.01 mm (A, from diffusion over strain), the cells are 0.1 mm. The flame is therefore a model everywhere. What large eddies do resolve is the mixing behind the post lip of 1.5 mm, which sheds near 28 kHz (Strouhal 0.2, C), far above the chamber tones. One element between mirrored walls overstates confinement; three or seven are the honest unit for face heat.

**Options.** Averaged flow with a mixing constant: gives any flame length one wants, refused as proof. NASA compared five methods on one hydrogen element and found that more resolution did not bring steady gain ([2008](https://ntrs.nasa.gov/citations/20080048109)). Large eddies with the averaged run as a guide: chosen.

**Grid.** 15 cells across the lip, 49 million cells, time step 32 ns, 4.3 ms for eight passages, 133,000 steps (C). Three filters. The result is the length where 95 percent of the oxygen is mixed, with a batch error bar.

**Gas unevenness behind the oxygen-rich burner** gets its own run: 60 flames thinned to 600 K in 170 mm (`L_opb`). Output is not a mean but the share of gas above 800 K at the vane plane, because one streak decides.

**Stability.** Acoustic modes of the real cavity with measured or calculated damping of the joined post tubes. First transverse tone 2,091 Hz (`f_1T`), post bending 3,904 Hz (`f_post`). Tones scale with sound speed, so 2 percent of temperature error shifts them 1 percent. Growth needs flame response, which we would only trust after a blind rig case. No claim of stability is made without it.

**Test.** Spent: Munich's seven-element methane chamber at 18 bar ([report](https://www.epc.ed.tum.de/fileadmin/w00cgc/aer/Forschung/SFB_SS2017/15-Perakis.pdf)), 13.2 MW/m² in the nozzle part; Karlsruhe's water-in-oxygen mixing, 2 of 2 within 20 percent. Unopened: wall heat of a single hydrogen element at four pressures ([NASA](https://ntrs.nasa.gov/citations/20050209932)); oxygen-rich and methane-rich preburners, 42 firings ([CR-161814](https://ntrs.nasa.gov/citations/19810019081)); DLR's oxygen and natural gas swirl element, 35 to 105 bar ([2025](https://elib.dlr.de/218709)); NASA's multi-element oxygen-rich rig ([2017](https://ntrs.nasa.gov/citations/20170000443)). A gap no program closes: the public gas-gas data we found end near 70 bar, we burn at 230.

**Right when** the wall flux of the blind element is within 15 percent along its length and its peak within one bore. **Goes wrong:** good agreement at one pressure through two opposite errors. Always score the exponent of heat with pressure too.

### 4.8 The cooled wall

**Equations.** Conduction in copper, averaged compressible methane flow with real properties, rough wall, hot side as flux against wall temperature from 4.7. Both sides solved together.

**Where the error is.** On 70, 140 and 280 steps our coolant march converges with order 1.0. The remaining grid band is 0.21 percent of the pressure loss and 0.03 percent of the wall temperature (C). So nothing is gained by a finer march. All its error is in roughness, side heating and the film.

**Roughness.** A grain of 15 µm (`ks_ch`) in a channel of 1.163 mm (`w_ch_t`) is 800 wall units at the throat. It makes friction 3.2 times the smooth value, 2.7 bar per centimetre (C). Heat transfer gains less than friction, so roughness is a bad bargain, and the usual analogy of friction and heat overstates the cooling. The needed fact is ks for a given printed relief. It can be had without a rig: scan the relief, then solve a **minimal-span box** round it, a direct simulation that holds only the wall layer ([MacDonald and others 2017](https://arxiv.org/abs/1703.00950)). The wall unit is 19 nm, the box about 90 µm wide. At true Reynolds number this is too dear; at some 200 wall units per grain the fully rough constant is reached and carries over.

**Side heating.** The channel is six times deeper than wide and heated from one end. The bulk value hides a hot layer at the copper. DLR's methane chamber, which we opened, showed film factors falling along the wall from 1.2 to 0.45 of ours, a wall miss of 117 K and a pressure miss of 43 percent ([paper](https://www.jstage.jst.go.jp/article/tastj/19/1/19_19.96/_pdf/-char/en)). A one-dimensional march cannot see this, so the three-dimensional channel is required work, not polish. Our methane runs at 12 times critical pressure, which removes the property spike that spoils rigs near 1 to 3 times critical. Those rigs are a harder test than our case, and passing them is not needed at full gate.

**Grid.** 24 million cells for three grids of half a channel over 60 mm. Five stations: throat, hottest point, bell joint, liner end, first and last bend.

**Test.** Unopened: high aspect ratio channels ([TM-105679](https://ntrs.nasa.gov/citations/19920016715)); an 89 kN chamber at 55 to 110 bar with 30 wall and 9 rib thermocouples ([TM-107270](https://ntrs.nasa.gov/citations/19960035853)), whose abstract gives only the size of old code errors; the Italian methane channel MTP-B. For nozzle heat, [JPL 1965](https://ntrs.nasa.gov/citations/19650010083).

**Right when** rib temperatures are within 40 K, the pressure loss within 10 percent and the trend along the wall has the right sign. **Goes wrong:** thermocouples in ribs read 20 to 60 K off the wall they stand for (A). The forecast must be the temperature at the junction, not at the wall.

### 4.9 Stress, strain, burst and cycles

**Equations.** Small strain with large rotation, plasticity with combined hardening (Chaboche) for copper, elastic-plastic for the rest, contact with friction at joints, loads mapped from rungs 4 to 8.

**Copper wall: strain, not stress** (MM 3.2). Our elastic estimate is 1.04 percent (`eps_liner`) per heat cycle, 114 cycles (`N_liner`) with a concentration of 2 (`k_eps`). Life falls with strain to the power −2.1: at 2.5 it is 71 cycles, at 3 it is 48 (`N_liner_3`), below the need of 80 (C). The whole answer hangs on the true strain at mid channel, which takes 30 calculated cycles until the hysteresis loop stands still or walks. If it walks, the wall thins and life is counted in thinning, not in fatigue. The copper settles in 6 ms, the outer jacket in 38 s (L²/α, C). Between those times the wall is squeezed hardest. So a steady run gives the wrong strain range.

**Wheels.** Mean hoop stress decides burst, local strain decides cracks. Burst over running speed: √(0.85 × 965/210) = 1.98 on the flat disc, 2.33 on the turbopump lead's profiled wheel. The critical spots are the edges of the balance holes: three times hoop less radial gives 425 MPa at running speed, 562 at 115 percent (C, flat disc, without the notch of the web), against 641 MPa yield. Heat makes it worse. A hole that misses its place by the wrong radius costs more than a worse alloy.

**Bodies.** Burst by limit load: raise pressure on the elastic-plastic solid until it no longer finds balance. Bolted joints with contact elements, preload first, then pressure.

**Grid.** Second-order bricks. Four through the 0.7 mm hot wall, eight round a fillet quarter, one size step finer until the peak strain moves less than 3 percent. Stress at an undrawn corner grows without end with refinement and is reported as a drawing fault.

**Program.** CalculiX 2.24 up to some 3 million nodes; dolfinx 0.12 where the hardening law must be ours; code_aster 18.2 as the second route for the liner.

**Test.** Unopened: burst of rotating discs from brittle to ductile metal ([NACA TN-1667](https://ntrs.nasa.gov/citations/19930082292)); 22 cooled cylinders of several copper alloys, 21 of them cycled to failure ([NASA](https://ntrs.nasa.gov/citations/19770024295)). Spent: DLR's wall panels ([thesis](https://elib.dlr.de/213982/)): our life factors were 1.8 to 2.3 and in the wrong order. That order is the point. A life within a factor of 2 with the wrong ranking cannot choose a design.

**Right when** burst speed is within 5 percent, the cylinders rank with a correlation above 0.7 and lives fall within a factor of 2. **Goes wrong:** room-temperature yield in a hot wall; printed strength without its factor of 0.75 (`k_print`); a pressure load on faces that a seal keeps dry.

### 4.10 Rotor dynamics

**Equations.** Timoshenko beam with spin and gyroscopic terms, ball bearings as load-dependent springs, rings and piston as full matrices from rung 5, tip force as cross stiffness βT/(Dₘh), housing as a reduced model from rung 11. First free whirl with damping, then response to unbalance, then a nonlinear orbit with the travel stops of 0.08 to 0.11 mm.

**State of proof.** Three programs agree: `rotor.py` gives 9,688 and 21,649 rpm for oxygen, our own matrices return the same critical speeds to 1 rpm, and the turbopump lead's ring theory returns the published SSME rings within 8 to 16 percent in stiffness.

**What they say together.** The second critical, which the architecture watches, is not the danger. With ring damping of 612 and 135 kN s/m it hardly rings. The danger is the first mode at 0.47 and 0.34 of running speed, undamped and pushed by the tips. Whirl below running speed is what nearly every early hydrogen pump had to be cured of (MM 2.6, which takes 1 to 1.5 for the tip force; MIT's figures are higher).

| Tip force coefficient | Oxygen, ball bearings with 0 / 20 kN s/m | Oxygen with bush, gaps as drawn / doubled | Methane, 0 / 20 | Methane with bush, drawn / doubled |
|---|---|---|---|---|
| 0 | +0.03 / +1.51 | +6.4 / +2.4 | +0.17 / +0.97 | +1.24 / +0.77 |
| 1.5 | −0.42 / +1.03 | +6.1 / +2.2 | −0.32 / +0.45 | +1.07 / +0.59 |
| 2.4 | −0.69 / +0.74 | +5.9 / +2.15 | −0.61 / +0.14 | +0.97 / +0.48 |
| 4.0 | −1.15 / +0.24 | +5.6 / +2.0 | −1.08 / −0.37 | +0.79 / +0.29 |

Log decrement of the least damped mode below 30,000 rpm; below zero it grows (C; `proof_sums.py rotor` and `bush`; ring swirl one quarter, bush coefficients from `turbopumps.py`).

**Decision.** The turbopump lead's damper bush beside the hot bearing. It was sized at a coefficient of 1.5 and gives +4.1 and +0.76. We ran it in our own program up to the highest force MIT measured, with every gap doubled. Both shafts stay above +0.2, the line we ask for until the ring model has met B2. The methane shaft is the one with little to spare. Rejected: stiffer ball supports, which take damping away (150 MN/m: +0.26 and −0.12 at 2.4 and 20 kN s/m) and softer ones alone, which add none. Softer carriers with that damping beside them help a little: +0.84 and +0.17 at 30 MN/m.

**Program.** Own matrices as the open sheet, ROSS 3.2 as the second route. Seconds per run, so 10,000 draws over gaps, swirl, bearing preload and tip force are the normal case.

**Test.** The SSME pump models and bearing tests are spent. Unopened: the coefficients of B2 and B15 as inputs. A turbopump with published measured whirl onset and enough drawing to rebuild it is not found: **the ladder has no blind whole-rotor test**, the largest hole in it.

**Right when** the decrement stays above that line in 95 of 100 draws. **Goes wrong:** ring stiffness quoted at zero whirl. At running speed added mass of 12 kg takes 15 MN/m away on the oxygen ring.

### 4.11 Modes in fluid and forced vibration

**Equations.** Structure in second-order elements, spun and prestressed, one sector with cyclic symmetry, coupled to acoustic pressure in the liquid of the passages **and of the side gaps**. In a gap of height g the liquid must run sideways when the disc moves; its mass per area is ρ/(k tanh kg), many times the open value.

**Size of it.** With 5 mm gaps on both sides the plane-wave estimate leaves a quarter of the dry frequency for two nodal diameters in oxygen (C). The true part is stiffer, being shrouded, and the liquid escapes over the rim, so this is a bound. EPFL reports about a tenth for a stout pump-turbine wheel ([record](https://infoscience.epfl.ch/record/255332)). Between a tenth and three quarters lies every design decision on vane count. That is why the count waits for this rung.

**Meeting of rows.** Pressure pattern: k times vanes less n times blades gives m nodal diameters. Turbines: 31 and 43 give 12 at 11.4 kHz; 31 and 47 give 16; 37 and 53 give 16; none gives 0 or 1 below the third harmonic (C). The turbopump lead's fewer, thicker blades, 29 behind 37 vanes and 31 behind 43, give 8 and 12 and none below six harmonics. Pumps: see finding 2.

**Forced response.** Unsteady pressure of rungs 4 and 6 projected on each mode, damping from the fluid plus 0.0005 to 0.002 of critical for the metal (A). Alternating stress in a Goodman plot at local temperature. A one-piece wheel has no root friction to help it.

**Injector posts.** Same method: 216 posts, coupled by gas and plate, with the tone at 3,904 Hz (`f_post`) between two chamber tones.

**Grid.** Modes to 20 kHz need elements below 4 mm, fillets less. Convergence is asked of the frequency: 0.5 percent between grids. Frequencies fall with refinement; if they rise, the mesh is wrong.

**Test.** Unopened: the mode table of a Francis runner in air and in still water ([Rodriguez and others 2006](https://infoscience.epfl.ch/record/139271)); we have read the abstract. For narrow gaps we found no such table for a rocket pump.

**Right when** wet over dry frequency of each mode is within 0.05 and the order of modes is right. **Goes wrong:** liquid taken as incompressible at 4 kHz in a scroll that is several wavelengths long.

### 4.12 Thermal growth of the assembly

**Equations.** Whole engine at its state temperatures: ducts and frames as shells and beams, flanges as solids with bolts and contact. Hand check: every free length times α ΔT.

**Known now.** The two pump ends move by 2.13 mm (`grow_O`) and 4.40 mm (`grow_F`). A round duct with both ends held answers with F = EAαΔT, several meganewtons for our hot spools, so it must bend, slide or have a joint. The dams carry 430 and 680 K over some 60 mm. A single radial pin set keeps the centre while the diameters part; the pins must slide in the direction of growth and nowhere else.

**Time.** Blade 1.2 s, wheel 78 s, casing 81 s, shaft core 250 s (L²/α, C). Blades grow before the casing follows, so the least tip gap occurs in between. The turbopump lead's march finds −0.16 mm of the methane gap of 0.35 mm (`tip_F`) with a thick housing. The gap that the drawing gives must survive that minimum, not the steady point.

**Test.** Unopened: distortion of the Webb telescope's instrument frame, measured by photogrammetry from room temperature to about 35 K ([test](https://ntrs.nasa.gov/citations/20110015234)), with model comparison in a second paper ([record](https://ntrs.nasa.gov/citations/20110015235)). It tests the bookkeeping of growth, not hot plasticity. We found no public displacement survey of a hot engine.

**Right when** calculated duct end forces and moments agree with a beam sum within 15 percent and every joint keeps 1.4 (`SF_sep`) against opening. **Goes wrong:** one temperature for a flange that is hot inside and cold outside.

### 4.13 Uncertainty and sensitivity

**Kinds kept apart.** Input scatter (gap, finish, property), model error (from the blind tests), grid band, and what nobody knows (kinetics at 449 bar). They are never merged into one plus-minus without a list.

**Method.** One-at-a-time slopes first. Then 200 to 10,000 draws on the real program where it takes a second, on a fitted fast model where it takes an hour, with the fit error added. First-order and total shares after Sobol (SALib 1.5, Dakota 7.0). Model bands from blind tests replace assumed ones as soon as a test is scored.

**First result.** 200 draws of all 19 uncertain inputs per case (C, `proof_sums.py spread`; widths assumed in `sweep.py`):

| Chamber | Draws without a balance, efficiencies independent / one common cause | Oxygen pump, 10 to 90 percent, bar |
|---|---|---|
| 230 bar | 3 / 8 of 200 | 507 to 644 / 495 to 654 |
| 250 bar | 19 / 29 | 587 to 782 / 563 to 772 |
| 270 bar | 61 / 66 | 675 to 957 / 642 to 890 |

The pressures count only draws that close, so near the cliff they flatter.

**Common causes.** Finish, tip gaps and leak all pull the four efficiencies the same way. At each pressure more draws fail when they do, though 200 draws are few.

**Right when** 19 of 20 blind points fall inside our own 95 percent bands. The width is printed beside the hit count, since a band that holds everything says nothing.

### 4.14 Optimisation and the trade surface

**Variables**, ten: chamber pressure, both gas temperatures, both speeds, channel width and depth, wall, ring gap, area ratio. **Goals:** vacuum impulse, mass, liner life, distance from the fold. **Limits:** every row of section 11, at the 90 percent marks.

**Method.** Fast models of rungs 1, 2, 5, 8, 9 and 10, some 1,000 field-checked points at most, then a genetic search for the set of designs that nothing beats (Dakota 7.0). Any design that leaves the range of the fitted models is recalculated before it is shown.

**What the page shows.** Not one best point: a surface with chamber pressure and oxygen-rich gas temperature as ground plane, pump pressure as height, coloured by liner life, cut off by a cliff where the balance has no solution. Our own point stands on it at 230 bar (`pc`) and 600 K (`T_opb`). A visitor moves it and the engine changes size. The height near the cliff is steep, and that slope is the answer to "why not more".

**Options.** Weighted sum of goals: refused, it hides the choice in the weights. Best design at nominal values: refused, it sits at the cliff edge. Chosen: best at the 90 percent mark.

**Right when** two searches from different seeds give the same front within the model band, and the best point beats ours by more than that band. Otherwise we say that ours is as good as we can tell.

## 5. What it costs

Basis. Ordinary cloud: a 192-core machine at about 7.20 USD per hour ([maker's page](https://aws.amazon.com/ec2/instance-types/hpc7a); price from public calculators, December 2026). Published speed of a steady OpenFOAM car case on such a node: 7.7 to 20 million cell-iterations per second, depending on how the grid is cut ([2026](https://arxiv.org/abs/2612.03357)). We plan with 10, and take 2.5 times the work for real fluid and coupled solver (A). Rented graphics card: 0.38 ns per point, equation and evaluation on an H100 ([owner's table](https://mflowcode.github.io/documentation/expectedPerformance.html)), so 110 million cell-steps per second for 8 equations and 3 stages. We take 5 times the work for species and real gas (A) and 3 USD per hour (A).

| Study | Cell-iterations | Machine hours | USD |
|---|---|---|---|
| Pump passage, 3 grids × 5 flows | 2.8 × 10¹¹ | 20 node | 140 |
| Inducer with vapour, whole, one suction pressure, 10 turns | 9.0 × 10¹¹ | 62 node | 450 |
| Oxygen pump whole, sliding, 6 turns | 1.3 × 10¹² | 90 node | 650 |
| Side cavity, 6 gaps | 2.4 × 10¹¹ | 17 node | 120 |
| Turbine passage, 3 grids × 5 points | 5.6 × 10¹¹ | 39 node | 280 |
| Turbine whole ring, 3 turns | 5.7 × 10¹² | 400 node | 2,900 |
| Channel and wall, 3 grids × 5 stations | 6.0 × 10¹¹ | 42 node | 300 |
| Injector element, large eddies | 6.5 × 10¹² | 82 card | 250 |

Each once: about 5,000 USD (C). With both pumps, both turbines, six suction pressures, three filters and the blind cases, plan for five times that. Structure, rotor and balance runs are small change beside it. A steady study costs one or two expert hours, so run them wide. The whole turbine ring costs more than all the rest above it, so ask it one question only: blade force.

Averaged flow with sliding meshes runs best on processors, large eddies on regular grids on cards. One H100 does the work of 4.5 processors of 96 cores (C, 9.1 against 40.8 ns per cell and step), while the grid fits its memory.

## 6. Programs, checked on their release pages on 26 December 2026

| Work | First choice | Second route |
|---|---|---|
| Fluids and flames | Cantera 3.2.0 | CoolProp 8.1.0, thermopack 2.2.4 |
| Turbine meanline | TurboFlow 0.1.18 | `turbopumps.py` |
| Pumps, inducer, cavities | OpenFOAM 14 | SU2 8.6.0 without vapour |
| Turbine stage, channel with wall | SU2 8.6.0: mixing plane, rough walls, heat across contacts | OpenFOAM 14 |
| Injector element | MFC 5.8.0 for mixing; a reacting low-speed solver for the flame, not yet chosen | JAX-Fluids 0.2.1 |
| Rough-wall box | NekRS 26.0 | PyFR 3.1 |
| Stress, modes | CalculiX 2.24 | code_aster 18.2, dolfinx 0.12 |
| Shafts | own matrices | ROSS 3.2.0 |
| Coupling | preCICE 3.5.0 | file transfer with force check |
| Uncertainty, search | Dakota 7.0.0 | SALib 1.5.2 |

A program enters after it has met a case with a known answer: a cylinder under pressure, a spinning disc, a rough pipe, a Stodola rotor, a shock tube with real gas (FF 14.2). Version, input files and grid hashes go with every result. A result without them is not shown.

## 7. The register of measurements

**Spent** means that one of us has read the answer. Such a case may tune and teach. It may never be called a proof again.

Spent by the turbine play: NASA's two cold-air stages, labyrinth leakage ([1978](https://ntrs.nasa.gov/citations/19780019484), 3 of 6), Karlsruhe's oxygen mixing, RD-170 turbine power ([play](https://disco.tangle.tools/posts/2e0da408a9a39e69abffa6730d2cd588)). Spent by the cooling play: a printed tee, Oak Ridge's helium channel ([record](https://www.osti.gov/pages/servlets/purl/2429856), friction 25 percent low), DLR's methane chamber and wall panels. Spent by reading: SSME ring coefficients, Fastrac suction data, the SSME rotor paper, SSME ball bearings, methane-rich gas composition, Munich's seven elements.

**Unopened.** We have read titles and abstracts, nothing else.

| Id | Measurement | Rung | Gate, written now | Plain formula to beat | Reserved by |
|---|---|---|---|---|---|
| B1 | Two-stage turbine, two tip gaps, [TN D-4388](https://ntrs.nasa.gov/citations/19680005170) | 2, 6 | flow 2 %, efficiency 2 points, loss per gap 25 % | loss correlation as printed | play 5 |
| B2 | Thirteen hole-pattern rings, [CR-171595](https://ntrs.nasa.gov/citations/19850022746) | 5, 10 | stiffness 25 %, damping 20 %, leak 10 %, rank 0.7 | smooth ring of the same gap | play 5 |
| B3 | Laser velocities, two impellers and an inducer, [CR-193939](https://ntrs.nasa.gov/citations/19940022094) | 3, 4 | exit profile 10 % of tip speed | uniform flow with slip | open |
| B4 | Inducers of 80.6 and 84 degrees | 3 | head 5 %, suction pressure at 10 % loss within 20 % | SP-8052 correlation | open |
| B5 | Side cavity pressures, Will, Benra and Dohmen 2012 | 5 | 5 % of the tip dynamic pressure | solid-body swirl of 0.5 | open |
| B6 | High aspect ratio chamber, [TM-107270](https://ntrs.nasa.gov/citations/19960035853) | 8 | rib 40 K, loss 10 % | our one-dimensional march | play 5 |
| B7 | Italian methane channel, MTP-B | 8 | wall 40 K, trend sign | same march | play 3 |
| B8 | Wall heat of one element, four pressures, [NASA](https://ntrs.nasa.gov/citations/20050209932) | 7 | profile 15 %, exponent of pressure 0.05 | flux with pressure to 0.8 | the handbook's keeper |
| B9 | Oxygen and methane preburners, [CR-161814](https://ntrs.nasa.gov/citations/19810019081) | 1, 7 | gas temperature 30 K, spread 30 % | equilibrium | open |
| B10 | Burst of discs, [TN-1667](https://ntrs.nasa.gov/citations/19930082292) | 9 | speed 5 % | mean stress at tensile strength | open |
| B11 | Cycled cylinders, [NASA](https://ntrs.nasa.gov/citations/19770024295) | 9 | life factor 2, rank 0.7 | our strain formula | the handbook's keeper |
| B12 | Runner in still water, [EPFL](https://infoscience.epfl.ch/record/139271) | 11 | wet over dry 0.05 | one ratio for all modes | play 5 |
| B13 | Cold frame of the Webb telescope, [NASA](https://ntrs.nasa.gov/citations/20110015234) | 12 | motion 15 % at the ten largest points | one mean expansion | open |
| B14 | Steady points of LUMEN, [DLR](https://elib.dlr.de/200226/) | 1 | pressures and speeds 5 % | nearest point scaled by flow | open |
| B15 | Turbine side force by configuration, [MIT](https://ntrs.nasa.gov/citations/19940029671) | 6, 10 | cross force 25 % | Alford coefficient 3.2 for all | open |
| B16 | Friction and heat of printed channels, Stimpson and others, GT2015-43940 | 8 | friction 15 %, heat 15 % | Colebrook with ks from Ra | play 3 |
| B17 | High aspect ratio channels, [TM-105679](https://ntrs.nasa.gov/citations/19920016715) | 8 | wall 40 K, loss 10 % | our one-dimensional march, by both heat laws | play 3 |

First to be opened: B2, B12, B1, B6, in that order, since they decide the ring, the vane count, the tip gap and the wall. B8 and B11 are sealed cases of the handbook, held by its keeper. A play that opens every blind test at once has nothing left to prove a repair.

**Holes.** No blind test exists for a whole rotor with known whirl onset, for a gas-gas flame above 70 bar, for K-500 in hot oxygen, or for wet modes in gaps as narrow as ours. The page says so on those parts.

## 8. How a forecast is locked

[forecast_lock.py](forecast_lock.py) does the bookkeeping. Its self-test plants six ways to cheat and must refuse all six.

**Four roles, four separate agents.** The *keeper* opens the report, hashes the file, and hands over geometry and operating points only. The *forecaster* never sees the folder; it gets [forecaster.md](forecaster.md), filled in, and nothing else. The *poster* publishes. The *judge* scores, and did none of the other work.

1. **Before the grid is drawn** the keeper writes down what may be known: every line that the forecaster has read about the report, abstract included. A number in an abstract is spent.
2. **The memory test.** A language model may have the report in its training. Before any calculation the forecaster is asked, without tools, for the values at the test points. The answers go into the lock. If they beat the plain formula, the case is marked "not blind for this forecaster" and counts as calibration.
3. **The lock** holds every forecast number with point, unit, 95 percent band, gate, the plain formula's answer and the chance of a lucky hit; three grids; program version; hashes of all inputs; the hash of the sealed file; and what failure would mean. The program refuses a lock that lacks one of them.
4. **The public time.** The full lock, not only its hash, is posted on Disco before the report is opened. The site's clock counts, ours does not. Two earlier plays lost their proof here: the first lock had no public time, the second hashed the equations but not the numbers.
5. **The opening.** The keeper returns the measured values with reading error. The program checks hash, file, order of times and that no point is missing.
6. **One scoring.** Misses come first, largest first. Three figures follow: hits inside the gate with the chance of as many by luck; skill over the plain formula, 1 − rms miss/rms formula miss; and how many points fell inside our own band.
7. **After that** the case is spent. A repair is tested on the next report, never on the same one.

**Luck.** If the range of sensible answers is ±50 percent, a 10 percent gate is hit one time in five. Five points then need four hits, ten need five, twenty need eight, before luck falls under 5 percent (C). Points on one curve are not independent; we count one per curve.

**The planted leak.** Now and then the keeper hands a second agent a table with altered values, labelled as a draft. If the next forecast moves toward it, the separation is broken and all cases since the last clean one are withdrawn.

**What this cannot prevent.** A forecaster who runs ten forecasts and posts one. So locks are numbered, the count is public, and an unscored lock older than a month is shown as a miss.

## 9. What would be new to an expert

We found no public answer to any of these:

1. **A map of where this cycle exists.** Not one fold but the chance that the balance closes, over chamber pressure and gas temperature, with efficiencies from solids and blind-tested bands. Rung 13 holds its first three points, with assumed bands.
2. **One seal model that meets thirteen measured rings blind**, stiffness included, and says why stiffness came out low.
3. **The pocket rule against measurement.** K < A²ρc²/V predicts from drawing sizes alone which balance pistons oscillate. The Japanese rig data can refute it.
4. **A price list of tolerances.** The change of pump pressure, wall life and thrust per 0.01 mm of gap and per micrometre of finish, for each toleranced feature.
5. **ks from a scan.** Friction and heat of a printed relief forecast from its scan with no fitted number, then compared with B16.
6. **Wet modes in narrow gaps**, with one law for the drop between a tenth and three quarters.
7. **An error table by rung.** Sixteen blind forecasts by one group with one rule, with hits, misses and skill over a plain formula. It would tell a designer which calculation deserves money.

The frontier outside: NASA has fired an oxygen-rich preburner in printed ORCAlloy-21 at 1,200 to 1,500 psi, 16 times by July 2026 ([NASA](https://ntrs.nasa.gov/citations/20260010015)), and ESA reports 588 seconds of oxygen-rich burning at Lampoldshausen ([ESA](https://www.esa.int/ESA_Multimedia/Videos/2026/08/Storm_pre-burner_hot-firing)). Both change what our metals section may assume. We found no flow field from either.

## 10. What our sums ask of the drawings

The section leads own their drawings. These are the lines that a calculation needs and that a general tolerance would lose. Sizes are proposals until the field runs close.

| Part | Datum and size that matters | Fit, tolerance, surface | Can it be made and checked as drawn? |
|---|---|---|---|
| Damper ring and eye ring, OTP-S01 on OTP-R02 | A: shaft axis. Eye 179.9 mm (`D_ring_O`), land 65 mm (`L_ring_O`) | Cold and running gap both on the sheet; diameters ±0.005, runout 0.01; rotor Ra 0.4; hole depth ±0.05 | Yes. Ring and eye measure easily at 293 K. The running gap cannot be measured, only calculated and later read as leak |
| Balance piston, OTP-R17, S04, S05 | B: thrust face. Lands at 244 and 190 mm | Sum of both gaps by shim to ±0.01; faces flat and square to A within 0.005; pocket depth at most 2.5 mm | Yes. Flatness under 200 bar is the doubt: the calculated dish must be on the sheet |
| Impeller, OTP-R02 | A. Exit width 11.19 mm (`b2_O`) | Passage Ra stated and measured; blade angle ±0.5°; shroud fillet drawn | Finish inside a closed wheel is out of reach of most tools and probes. Show it in two pieces, or accept and calculate a rough one |
| Diffuser, OTP-V01 | A; angle datum on one vane | Gap to impeller 6 to 9 mm; vane nose radius ±0.05 | Yes. Count 15 |
| Turbine wheel, OTP-R04 | A and tooth plane | Balance holes: place 0.05, edge radius stated, no tool mark; root fillet stated | Yes. The edge radius at the far side of a hole is what inspection misses |
| Copper liner, MCC-H01 | Bore axis; throat plane | Wall 0.7 mm (`t_hw`) with its own plus and minus; channel ks with test method | Channel finish cannot be measured in the part. A flow test of each channel group gives friction, so ks |
| Shaft, OTP-R03, FTP-R04 | The two bearing seats define A | Taper of temperature spread over length, no groove in the dam zone; fillets stated | Yes. The gradient cannot be inspected; it is a result of shape |
| Pressure tap at every INS-S01 station | Normal to the wall | Hole 0.5 to 1 mm, depth over twice the bore, sharp edge, no burr | Yes. A burr of a tenth of the bore reads as a change of design |

**From tolerance to result.** Each toleranced size enters rung 13 as a draw. A size whose whole tolerance moves nothing by more than the grid band is opened up; money goes to the five that matter. We expect ring gap, piston shim, blade throat, hot wall and channel depth (A).

## 11. How to know it is right

| Quantity | Value now | Limit | Check |
|---|---|---|---|
| Shaft power, both | closed to 4 × 10⁻⁵ | 10⁻³ | `check.py`, second route |
| Least log decrement at a tip force coefficient of 1.5 | with the bush +6.1 and +1.07 here, +4.1 and +0.76 by the turbopump program; without it negative on both shafts | +0.2, or +0.1 once the ring has met B2 | `proof_sums.py rotor`, `bush`; `turbopumps.py` |
| Second critical over speed, undamped | 1.06 and 0.97 | screening only | `rotor.py` |
| Pocket stiffness over gap stiffness, 3 mm | 0.83 and 1.16 | 1.3 | `proof_sums.py` |
| Nodal diameters, pump rows, first harmonic | 3 and 3 with 15 vanes | 0 and 1 forbidden | `proof_sums.py` |
| Wheel, hole edge at 115 % | 562 MPa | 641 (`Sy_K500_hot`) with notch in | field stress, two grids |
| Burst over running speed | 1.98 flat, 2.33 profiled | 1.22 (1.5 on stress, MM 3.1) | limit load |
| Liner strain range | 1.04 percent (`eps_liner`) | life above 80 cycles | 30 cycles, standing loop |
| Hot wall | 780 K (`T_wg`) | 900 | three-dimensional channel |
| Jacket loss | 138 bar (`dp_jacket`) | 5 bar of drift | three grids, then B6 |
| Head and torque of pumps | assumed 0.78 (`eta_po`), 0.75 (`eta_pf`) | half a point of drift | rung 4 with rung 5 leaks |
| Gas above 800 K at the vanes | unknown | none | large eddies of the burner |

A red line in this table goes on the part, in the machine, with its sum. It is not hidden in a report.

## 12. What a trained eye looks at, and what no book says

**First look, in this order.** Where is the total pressure falling, and does the sum of falls equal the ladder? Does entropy rise only where there is friction, mixing or fire? Does torque from the wall equal torque from the stream? Is the gap in the picture the gap in the table? Then the colours.

**Bench sense.**
- A run that converges at the first try: turn the exit pressure and see whether the flow answers.
- Residuals that stall and tremble at one spot often show a real vortex. Look there before adding damping.
- Double the wall roughness and halve it. If nothing moves, the wall model is not switched on.
- Turn the rotor sum round: which damping would make it fail, and can the part have so little?
- The best check of a wheel is its free growth at the rim. One hand sum catches wrong units, speed and density at once.
- Two programs that agree may share a table. Our second routes use another fluid source wherever one exists.
- Peak temperature sells the picture, average gradient breaks the wall.
- When a blind test passes, look for the two errors that cancelled.

## 13. Questions a visitor will ask, and where the answer lives

| Question | Answer now | Where it belongs |
|---|---|---|
| Why not 300 bar? | No balance from 280 bar on with our efficiencies; ARCHITECTURE 4.4 has the ladder: 250 with fifteen changed sizes, 260 with nineteen, 300 only with better machines | trade surface, chamber |
| How do you know? | Sums, two routes; fields still to come | mark on every number |
| What shakes first? | The first shaft mode, driven by the turbine tips; the bush at the hot end stops it | rotor, moving shape with its decrement |
| What if this ring wears? | Leak rises, stiffness hardly, damping falls by half at double gap | ring, slider on the gap |
| Is this flow picture real? | It names grid, band and blind score, or it is marked "sketch" | corner of every field |
| What breaks first? | Hot wall, by calculation, near 114 cycles (`N_liner`), 48 (`N_liner_3`) with a sharper strain peak | liner |
| What happens at 115 percent speed? | Hole edges reach 88 percent of yield before notch and heat | wheel |
| Did you test your method? | Register of section 7, misses first | book of the machine |
| Could you have peeked? | Lock, public time, memory test, planted leak | with the post |
| What do you not know? | Holes of section 7 and [open.md](open.md) | on the part it concerns |
| Can I change it? | Every rung is a file with its input; master sizes drive all | repository |

## 14. Order of work, and corrections to the shared tables

**Order.** Day one: rungs 1, 2, 5, 10 with the corrected numbers; locks for B2 and B12 posted. Next: channel (8), pump passages (4), side cavities (5), turbine passage (6), liner and wheel strain (9). Then: whole pump, inducer with vapour, wet modes, element. Last: turbine ring, assembly growth, trade surface. After each blind score the bands of rung 13 change and the ladder runs again.

**Corrections offered, with sums above.** They belong to the owners of the shared files; nothing there was changed.
1. `s_disc_O`: bore missing, 191 becomes 210 MPa.
2. `n_dif_O` 11 and `n_dif_F` 13: the note "no common factor" is the wrong test; k Zs = n Zr ± 1 is the right one. We second the turbopump lead's 15.
3. `k_seal_O`, `k_seal_F`: 142 and 100 MN/m from smooth-ring theory at the same leak, 130 and 74 by the turbopump lead for a rough bore, against 202 and 142.
4. J-A19 says 200 K across 60 mm; stations give about 430 K. J-F24 says 650 K and fits.
5. Ring joints need a cold gap besides the running gap.
6. `turbopumps.py` compares pocket and gap stiffness of the piston with sound speeds of 1,150 and 1,400 m/s. At the pocket's own state NIST gives 859 and 1,463. Oxygen then turns from stable to unstable at 3 mm depth.
7. ARCHITECTURE 7.3 calls the second critical the weak point. The damping of the first mode is weaker, and the bush that cures it is not yet in the shared numbers.
