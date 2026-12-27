# Ducts, valves, structure and metals (DCT, VLV, GIM, INS, TPS)

Calculated, never built. No maker has seen or approved any of this. It gives shapes, sizes, pressures, temperatures, alloys and checks. It gives no order of valve movement, no fuelling, lighting, running or stopping, and no process settings for making a part.

How to read the numbers. A figure with its symbol, like 561 bar (`p_O2`), comes from numbers.csv and follows it. Every other figure is worked out in `ducts_metals.py`, whose sections D1 to D9, V1 to V3, S1 to S3, I1, W1, M1 are named in the text. "Published" carries a link; "assumed" says so. "90 % mark" means the pressures of ARCHITECTURE.md 4.4, 660 and 770 bar at the pumps. MM and FF are the two parts of the handbook (metal, motion and light; flow and fire); their contents are not repeated here. Look there for load factors (MM 3.1), buckling (3.5), joints (3.7), vibration (3.8), metals in general (4), making (5), drawing rules (6), assembly (7), real fluids (FF 3) and side load (FF 7.5).

Parts, joints and order are merged into the shared tables. Beside this file: [the metals table](DUCTS-VALVES-STRUCTURE-METALS.metals.csv) (all 679 kinds: metal, stream, strength, oxygen, hydrogen and methane, surface, source). No shared file is edited.

> **Editor, 26 December 2026.** Every request of this brief has been ruled on: [RULINGS.md](RULINGS.md) has the list. Where the text says "first draft" it tells what was found wrong and why, because the sum that threw a size out is worth reading. A number followed by its symbol is the value of today and is rewritten from [numbers.csv](numbers.csv). A figure without a symbol was worked out by its author on the table of that day; run the section program for the figure of today. Where the two differ, the table rules.

## 1. What this review changed

The first draft had a list of ducts. Laid in space and loaded, five of them do not work. Each line is a fault with its sum and its cure.

| No. | First draft | Sum | Now |
|---|---|---|---|
| 1 | Oxygen inlet leg straight behind the pump, largest joint angle 10.0 deg by its formula | Exact motion of three two-axis joints at the corners of the steering square: 16, 37 and 26 deg (D3). The formula leaves out the swing of the standing leg and the engine's own 5 deg | Lying leg turned 45 deg inward; standing leg at x 160, y -460: 8.2, 11.0 and 8.3 deg |
| 2 | Methane leg likewise | Even at y -480, further out than drawn: 12, 28 and 22 deg | Standing leg at x -230, y -460: 7.8, 11.8 and 9.4 deg |
| 3 | Main oxygen line climbs straight to the preburner | It must stretch 3.1 mm between fixed flanges: 1,100 kN, 1,860 MPa (D6). It also enters the cap from above, 150 mm over the vehicle plane | Wrapped 155 deg round the burner, side entry: 30 kN, 133 MPa |
| 4 | Warm methane line by the short way | 256 kN, 1,071 MPa | Wrapped 120 deg round its burner: 27 kN, 270 MPa of 638 allowed |
| 5 | Straight downcomers in alloy 625 | 693 MPa from growth alone; annealed 625 needs 7.4 mm of wall | Alloy 718, 4 mm, an arc of 30 deg above the exit ring: 96 MPa |
| 6 | Valve bodies of 105 and 90 mm radius, stems of 28 mm | The shut oxygen ball is pushed with 502 kN; a 28 mm stem would see 738 MPa of shear | 131 and 103 mm; stems 40 and 32 mm; bushes, pins, carriers and thrust washers are now parts |
| 7 | 37 degree flare joints in lines of 560 and 690 bar | The published rating is 345 bar up to 3/8 inch and falls to 207 at 3/4 inch ([maker's table, p. 3](https://s29.q4cdn.com/619069826/files/doc_downloads/2025/Jan/SAE37-FLARE-2025.pdf)) | Coned and threaded joints of the 1,379 bar class above 210 bar ([maker's catalogue](https://parker.autoclave.com/Asset/ParkerAutoclave_Fitting_Tubing_Medium_0124SE_Aug2025.pdf)) |
| 8 | Steering lug on four studs M16 | 35.1 kN m at the foot: 933 MPa on studs drawn to 670 | Truss lug with two feet 225 mm apart: 156 kN of straight pull and push |
| 9 | Struts from the injector to the inlet legs; a tie bar between the turbopumps | Three gimbal joints already fix the leg in all six directions; the tie held against 6.6 mm of growth pulls with 479 kN | Struts struck; the tie is a gauge bar for the stand |
| 10 | Mass of these five groups 527 kg | Part by part 873 kg (W1); a published breakdown, scaled by thrust, says about the same for the ducts and valves | Targets to be raised, section 11 |

## 2. What changed in the shared table

All taken; the controller box went a little further aside than asked, to x -110, y -248, so that it clears the oxygen leg.

| Symbol | First draft | Now | Sum |
|---|---|---|---|
| `ang_duct_O` | formula atan(rise/arm) | 11.0, limit 14, from `joints()` in D3; add the methane twin, 11.8 | three rigid pieces, six unknown turns, solved by Newton; two programs agree within 0.2 deg |
| `dp_duct_O`, `dp_duct_F` | 0.015, 0.020 | 0.027, 0.028 | heads 5.63 and 5.05 bar; plain mouths lose 1.38 heads. Costs 7 bar at the oxygen pump: 555.2 instead of 548.1 |
| `d_in_O`, `dp_in_O` | 200 mm, 0.40 bar | 220 mm, 0.46 bar | 200 mm loses 0.68 bar and puts the inducer at 11.99 of 12; 220 gives 11.7 |
| `dp_in_F` | 0.25 bar | 0.28 bar | 1.07 heads of 0.259 bar |
| `d_FPOV` | 30 mm | 38 mm | at 30 the line eats half the drop and the valve can add only 10 % of flow; at 38 it can add 77 % |
| `d_down` with its flange | 50 mm, 8 studs on 98 | 60 mm, seal 76, 12 studs M12 on 110 | the longer pipe takes 18.0 bar and the valve line 4.0, the balance leaves 19.6; at 60 it takes 8.3 |
| `z_MOV`, `x_MOV`, `y_MOV` | 90, 720, 320 | 205, 745, 338 | room for the tee under the valve and for a body of 131 mm |
| `z_MFV` | -20 | -300 | pump horn turned down, valve below it, downcomers start there |
| valve rooms in envelopes.csv | r 105, 90 | r 135, 106 | section 4.2 |
| `x_ECU`, `y_ECU` | 0, -400 | -35, -255, box 360 by 130 by 260 | the inlet legs now stand where the box was |
| `kg_DCT`, `kg_VLV`, `kg_GIM`, `kg_INS` | 185, 120, 140, 60 | 450, 186, 157, 59 | section 11 |
| `sf_opb`, `sf_opi` (preburner joints) | 1.66, 1.52 | more or larger studs | at the 90 % mark, tightened by stretch: 1.36 and 1.20, below 1.4 |
| `sh_K500` | assumed | published | the maker's table gives 11.2 to 13.0 um/m K below zero ([bulletin, table 3](https://www.specialmetals.com/documents/technical-bulletins/monel-alloy-k-500.pdf)); integrated 0.233 % to 90 K |
| `Sy_718_hot`, `Su_718_hot` | class value, assumed | keep the numbers, call them safe | published at 811 K: 1,020 and 1,193 MPa ([bulletin, table 19](https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-718.pdf)) |

Two interfaces changed with them. J-IF15 opens to the side of the preburner cap at z 565, not upward at 660. J-IF13 opens upward from a volute horn that turns inside the casing. The same holds for the methane burner.

## 3. Ducts

### 3.1 The two hot spools (DCT-H04, H12)

**Duty.** 362 kg/s (`m_tO`) and 124 kg/s (`m_tF`) of gas at 257 and 258 bar cross 140 mm from turbine to injector. The oxygen-rich stream runs at 80 m/s (`v_hot_O`), the methane-rich at 129 m/s (`v_hot_F`), both near Mach 0.18. SP-8123 asks for less than 0.3 ([NASA](https://ntrs.nasa.gov/citations/19780008146)).

**Options.** A bellows between turbine and injector would free the growth and put a thin wall in hot oxygen at 257 bar. A long bend would give softness and add 200 mm of engine width. A rigid short spool lets the turbopump hang from the injector and grow outward. We keep the spool. It works because everything else that touches the turbopump is soft: that is the reason for section 3.4.

**Walls.** Oxygen side K-500, bore 182, wall 12 mm: hoop 208 MPa of 348 (`Sa_K500_hot`). Shaking of ten g across on 380 kg at 295 mm adds 33 MPa. Methane side 718, bore 142, wall 8: 242 MPa of 510, shaking 56. On these spools alone the turbopumps swing at 144 and 99 Hz (rigid ends, so upper bounds). The sway struts exist to lift that, not to carry weight.

**Mouth.** A round jet that stops dead in the dome loses its whole head. Opening the last 60 mm of the spool to 1.6 times its area loses 0.67 heads instead of 1.38, that is 3.8 and 3.4 bar. It also cuts the uneven feed of the elements from 11 to 4 percent. The half angle is then 11 degrees, at the edge of separation, so a flow solution must confirm it. Until then the balance should carry the plain mouth plus the distributor of COMBUSTION-AND-HEAT.md 5.4. The Shuttle engine shows how far such a manifold can go wrong: its outer transfer ducts carried about twice the flow of the centre one, and injector posts needed shields against the cross stream ([NASA](https://ntrs.nasa.gov/citations/19850018588), [NASA](https://ntrs.nasa.gov/citations/19880010338)).

**Slip liner (H14).** The methane spool has a Haynes 230 sleeve of 1.5 mm, fixed at the turbine end, free by 0.20 to 0.45 mm at the other. It takes the first heat, so that the 718 wall warms slowly and evenly. It leaves hydrogen at the wall, which is why the wall needs the right condition of 718 (section 9.4). The oxygen spool has none: a thin gap beside hot oxygen is worse than a warm wall.

**Faces.** Both ends are ground after the gap has been measured with the turbopump in place. Parallel within 0.05 mm: that error alone moves the pump inlet by 0.10 mm. The spool is the one part of the engine that is made to fit, and its drawing says so.

### 3.2 The inlet ducts (DCT-O, DCT-F)

**Duty.** Tank liquid at about 8 and 6 bar, with the engine tilting 5 degrees in two axes under a fixed tank flange, without starving the inducer.

**Options.** (a) A pressure-balanced sliding duct takes stroke directly and needs a second bellows and a dynamic guide; Saturn stages used such ducts. (b) A hose with braid is heavy and its loss is high. (c) Three gimbal joints on a dog leg: angles only, tension in metal rings, a clean bore. We take (c). Three joints with two axes each give six turns for the six motions of the engine. The leg is then fixed and free at once, and any extra strut fights it.

**Where the legs stand decides the angles.** The top joint sits near the gimbal height, so it sees little but the engine's tilt. The lower two must swallow the sideways travel of the pump inlet, 80 mm (`dx_low_O`), and its rise, 51 mm (`dz_low_O`). A leg 425 mm behind the pump turns that into 37 degrees. A leg near the engine's own Y axis cuts the rise and gives the lying leg 296 mm of straight pipe. The table shows how sharply this works:

| Standing leg, oxygen | Straight pipe left | Upper, middle, lower joint |
|---|---|---|
| (585, -425), first draft | 25 mm, elbows overlap the joint | 16, 37, 26 |
| (585, -600) | 270 mm | 12, 26, 19 |
| (240, -480) | 261 mm | 8.1, 14.5, 10.9 |
| (160, -460), chosen | 296 mm | 8.2, 11.0, 8.3 |

The lying legs pass the throat at 430 and 460 mm from the thrust axis, clear of its shield; the standing legs are 390 mm apart. Joints are drawn for 14 degrees: 11.8 calculated, 1 for assembly, the rest margin. Published flexible joints of the Shuttle engine worked to 13.5 degrees ([NASA SP-8123, file p. 82](https://ntrs.nasa.gov/citations/19780008146)).

**Bore and loss.** Losses are one velocity head: pipe 0.09, elbows with two vanes 0.36, joints with liners 0.21, strainer 0.40 (D2). At 200 mm that is 0.68 bar. The pump has 6.5 bar (`NPSP_O`) of margin over vapour, and suction speed counts it to the power 0.75. Bore 220 mm costs 3 kg and returns the inducer to 11.7. Elbows are 0.75 of a bore in radius. SP-8123 finds that vanes pay there: a tight bend without vanes hands the inducer a swirl it was not drawn for.

**Shrinkage.** 316L loses 0.270 % to 90 K ([NIST fit](https://trc.nist.gov/cryogenics/materials/316Stainless/316Stainless_rev.htm)): 3.5 mm on the oxygen side, 3.2 on the methane side. The joints take it in 0.3 degrees. The drawing gives the warm shape and the cold shape.

### 3.3 One gimbal joint, part by part (DCT-O02 to O06, O10, O11)

- **Bellows.** 12 waves, 14 mm high, 10 mm pitch, two plies of 0.40 mm in aged 718, mean diameter 236 mm, live length 120 mm; methane 13 by 9 mm on 185 mm, 108 mm. At 12 degrees each wave opens 2.06 mm at its outer edge and bends by 845 MPa each way; pressure adds 304. SP-8123 lets the range go to twice yield, 2,068 MPa here; ours is 1,689. Two thin plies beat one thick one: the bending stress of the motion goes with the thickness of a ply, not of the stack. The factors of the bellows formulas (1.5, 1.7, 0.62) are assumed from memory of the maker's standard and must be read from it.
- **Column.** A bellows under inner pressure bows like a loaded strut. Ours lets go at 19 bar, against 8 in service and 16 for design. More waves would lower stress and lose this.
- **Gimbal ring.** The joint pulls with 70 kN at 16 bar. It enters the ring at two pins and leaves at two others 90 degrees on, so the ring bends with F R / 4 = 2.54 kN m. A section of 14 by 42 mm sees 616 MPa of 1,034. Its bend centre must lie at mid length of the live bellows within 1 mm. A centre 5 mm off adds a shear of 1 mm that the waves were never given.
- **Pins.** 24 mm in double shear, 39 MPa of shear and 81 of bearing. Published dry film liners take 140 to 200 MPa. The pins are far too strong on purpose: they are what holds the engine to the tank when a bellows fails.
- **Flow liner.** Two half liners with a spherical lap at the bend centre. One long liner fixed at one end would swing its free end 14 mm sideways at 14 degrees and hit the waves. Without liners the waves shed at 176 to 527 Hz, across three tones of the bellows (158, 314, 470) and the shaft at 367. SP-8123 covers this mechanism; TM-82556 gives the strength of the excitation and admits spring errors up to 52 percent ([NASA](https://ntrs.nasa.gov/citations/19840014844)).
- **Metal of the liner.** A cracked liner goes into the inducer. NASA found fatigue cracks at the drain slots of Shuttle feed line liners, two rows of 38 slots just upstream of a pump, driven by the inducer's own back flow ([NASA](https://ntrs.nasa.gov/citations/20050181998), [NASA](https://ntrs.nasa.gov/citations/20060020274)). So: slots with polished round ends, none in line with a weld, and Monel K-500 on the oxygen side, because the fragment will be rubbed.
- **Shield and drain.** A sheet over the waves keeps ice and tools out. SP-8123 asks for drain holes; water that freezes between waves splits a ply.

### 3.4 The high pressure pipes are springs

A turbopump on a hot spool moves. The pipe between it and the injector must follow: 3.1 mm upward beside the oxygen machine, 4.4 mm (`grow_F`) and 3.1 mm beside the methane one. Force goes with stiffness, and stiffness with the cube of length. D6 is a beam model with elbow softening after ASME B31.3 (within 4 percent of two textbook frames); the allowed range is 483 MPa for K-500 and 638 for 718.

| Pipe | Bore by wall, metal | Route | Length, mass | Force, moment | Peak | First tone |
|---|---|---|---|---|---|---|
| Main oxygen, straight | 100 by 9, K-500 | up beside the pump | 717 mm | 1,100 kN, 141 kN m | 1,860 | 428 Hz |
| **Main oxygen, chosen** | 100 by 9, K-500 | riser, then round the burner from 65 to -90 deg, radius 374, z 565 | 1,548 mm, 40 kg | 30 kN, 6.3 kN m | 133 | 142 Hz |
| the same in 718 | 100 by 5.5 | as above | 23 kg | 16 kN, 3.3 kN m | 161 | 126 Hz |
| Warm methane, short | 95 by 5.5, 718 | past the pump | 1,041 mm | 256 kN, 44 kN m | 1,071 | 518 Hz |
| **Warm methane, chosen** | 95 by 5.5, 718 | out to (-575, -330), up, round the burner by 120 deg at z 530 | 1,738 mm, 25 kg | 27 kN, 6.4 kN m | 270 | 183 Hz |
| Downcomer, straight | 50 by 4, 718 | down the bell | 1,446 mm | 48 kN, 5.9 kN m | 693 | 263 Hz |
| **Downcomer A** | 50 by 4, 718 | arc of 30 deg above the ring | 1,785 mm, 10 kg | 2.2 kN | 96 | 120 Hz |
| **Downcomer B** | 50 by 4, 718 | round +Y to the far side | 2,819 mm, 16 kg | 1.0 kN | 66 | 86 Hz |
| Oxygen branch to its valve | 38 by 4, K-500 | over the +Y side | 1,639 mm, 7 kg | 2.3 kN | 134 | 118 Hz |
| Oxygen branch after the valve | 38 by 4, K-500 | loop beside the burner | 954 mm | 8.2 kN | 297 | 168 Hz |
| the same, short | | | 643 mm | 35 kN | 779 | 372 Hz |
| Methane branch, two parts | 22 by 2.5, 718 | with loop | 2,183 mm, 3 kg | 0.6 and 2.7 kN | 288 | 204 Hz |

**The price of softness** is width and pressure. The wrapped oxygen line reaches 1,021 mm from the thrust axis; it is the widest point of the engine. It loses 17.5 bar with its valve and side entry, and the balance leaves 21.1. A 718 pipe would weigh 17 kg less and pull half as hard. It would also put half a square metre of an alloy that burns from 69 bar beside oxygen at 548, just behind a valve that can shed a chip. K-500 stays. **Cold offset** halves the moments: the spacer is ground so that the pipe is sprung half of its growth the other way when it is closed. The drawing gives that offset as a dimension.

**Walls.** At the 90 % mark, with the shared factors: main oxygen 6.9 mm, drawn 9; oxygen branch 2.6, drawn 4; main methane 4.1, drawn 5.5; downcomer 2.8, drawn 4; warm methane 4.0, drawn 5.5 (D5). The rest is for bending, bends that thin, and a scratch.

**Tones.** 86 to 204 Hz lie below shaft speed and above the 20 Hz at which the engine rocks on its actuators. Clamps shift them; each clamp is drawn to slide along the pipe and hold across it. Nothing may sit at 367 or 533 Hz, the two shafts, within 15 percent.

**No flange half way.** J-D30 becomes a butt weld. A pair of flanges for 531 bar (`p_F5`) in the middle of the warm line weighs 11 kg, adds a joint, and made fitting no easier than a spacer at the end does.

### 3.5 Even filling

One rule covers every ring and dome: uneven flow is about half the ratio of the stream's head to the drop of what it feeds.

| Volume | Head of the feed | Drop it feeds | Uneven by |
|---|---|---|---|
| Exit ring, two feet nearly opposite, four arms of 25 kg/s | 1.9 bar in a 50 mm arm | 138 bar (`dp_jacket`) | 0.7 % |
| Cap of the oxygen-rich burner, side jet | 8.9 bar | 76 bar | 6 % until the distributor plate OPB-H06 |
| Injector oxygen dome | 5.6 bar, 2.2 after the opening neck | about 25 bar | 11 %, 4 % |
| Injector methane ring | 5.1 bar, 2.0 | about 25 bar | 10 %, 4 % |

The two downcomers differ in length: 1.90 against 2.38 heads, so the short one would carry 6 percent more. The ring evens most of it. An orifice in the foot of the short one evens the rest and gives the test stand a place to measure flow.

### 3.6 Small lines

Forty-two metres of tube of 6 to 20 mm. Three rules sort them. Oxygen side Monel 400, methane side 316L, never a shared clamp or block. Above 210 bar a coned and threaded joint, below it a flare, with different threads so that they cannot be mixed. Every tube has a bend between two fixed ends: a straight 12 mm tube of 600 mm between a cold and a warm boss sees its whole shrinkage as stress, 0.27 % of 195 GPa or 530 MPa. The return lines of both pumps grow from 12 to 18 mm by the pump lead's sum. Drains of the two sides end on opposite sides of the bell, oxygen on +X, methane on -X, so that the two never meet at the lip.

### 3.7 Tank gas and the coil (DCT-X01 to X08)

**Duty.** 1.8 kg/s (`m_press_O`) of oxygen and 0.8 kg/s (`m_press_F`) of methane keep the tanks full of gas as liquid leaves. At 4.2 bar and 300 K the oxygen fills 333 litres each second and the pump draws 334; methane at 5.8 bar fills 250 of 251 (D7).

**The coil** takes 0.60 MW (`Q_hex`) from the exhaust and cools it by 1.5 K. Options were a plate exchanger (many joints between two streams), gas tapped from the preburner exhaust (wet: 5 % water by moles would freeze in the tank lines) and one plain tube. One tube: 20 mm outside, 3 mm wall, 9.1 m, in Monel 400. An exchanger failure ended a Shuttle engine test in December 1978 ([NASA TM-82424](https://ntrs.nasa.gov/citations/19810018654)); from 1995 that engine flew with a coil of one single tube ([NASA](https://ntrs.nasa.gov/citations/20020046693)). Ours is kinder in one way: oxygen outside, oxygen inside, so a hole mixes nothing that burns. It is still a jet of 548 bar on a hot wall.

- **Pressure side.** The metering orifice sits behind the coil, so the coil stays above the 257 bar round it and any leak goes outward into gas. The hose to the tank lies behind the orifice and sees 10 bar, not 548.
- **Wall.** Annealed Monel 400 would need 4.7 mm. Cold drawn and stress relieved it yields at 379 MPa or more ([bulletin](https://www.specialmetals.com/documents/technical-bulletins/monel-alloy-400.pdf)) and needs 1.9; drawn 3. At the cold end 159 K stand across that wall and add 283 MPa of heat stress to 187 of pressure. That is more than yield at the skin, once; it shakes down.
- **Water.** The gas is only 71 K (`dT_dew_O`) above its dew point of 465 K. The skin at the cold end is 396 K, so a film of water runs there, no ice in the stream. The drain in the lowest point of the exhaust casing is there for this film.
- **Shaking.** The stream sheds at 891 Hz from the tube. Combs every 230 mm hold its first tone at twice that. Combs are two halves welded round the tube outside its wall, hung in a groove: no screw or rivet upstream of the injector.
- **Bosses.** A tube at 108 K meets a casing at 540 K. A thermal sleeve (DCT-X08), welded to the tube at one end and to the boss at the other, spreads that step over 40 mm.

## 4. Valves as machines

Nothing here says when a valve moves. It says what each one must be to move at all, to seal, and to stay where it is.

### 4.1 Which kind

| Kind | For | Against | Here |
|---|---|---|---|
| Ball, full bore | loss of 0.05 heads, short, quarter turn | seat load grows with the square of the bore; torque from seats and trunnions; no fine control | two main valves |
| Sleeve over windows | pressure balanced; window shape sets flow against stroke; metering edge apart from the seat | two sliding seals; dirt | two branch valves |
| Poppet | tight, clean, few parts | two turns of the stream, 2 to 4 heads: 18 to 35 bar at our 39 m/s | small gas valves only |
| Butterfly | lightest | disc in the stream, shaft bending; poor at 500 bar | none |
| Blade | smallest force of all large valves | long slot seal; no flight record at this pressure that we found | none |

[SP-8097](https://ntrs.nasa.gov/citations/19740018866) puts the best bore of a ball valve between 1 and 3 inches at 17 to 100 bar. Ours are 100 and 75 mm at 561 and 689 bar: outside published practice in both directions. It also says that no valve in service used metal seats rubbing on the ball, does not recommend them, and asks for a soft seat held on every side but the one that touches.

### 4.2 Main oxygen valve (VLV-A)

**Forces.** Shut, 548 bar act on the seat circle of 108 mm: 502 kN push the ball downstream. Two journals of 56 by 40 mm carry it at 112 MPa on a lined bush; root bending is 335 MPa of 827. The seat must not carry it, or it is crushed. So the ball is fixed in bushes and the seat moves: that is the first decision, trunnion ball and floating seat.

**Turning it.** Bushes 1,406 N m, stem seals and thrust washer 118, seat 66: 1,590 N m with a friction of 0.10 (assumed). Drawn for twice that, 3,180. The stem of 40 mm then sees 253 MPa of shear. At 28 mm it saw 738.

**The parts and why each exists.**

- **Body (A01)**, 262 mm across its cover flange, wall 16, K-500. The spherical room of 164 mm gives p r / 2t = 140 MPa at nominal pressure. The necks see more: they carry up to 6.3 kN m from the pipe and the hole for the stem.
- **Ball (A02).** Sphere of 156 mm; 153 is the least that still covers the seat when open. One journal is part of the ball, the other is a pin in the cover (A10), so the ball goes in from one side and no joint of the pressure wall is split along the stream. Bore edges carry 1.5 mm radius: that edge cuts seats. Hard nickel plate, polished to 0.05 um, form 0.005 mm. Chromium was turned down: nothing we read clears its flakes in oxygen, and nickel is known to resist.
- **Stem (A03).** Drives the ball by a tongue with 0.2 mm of side play. Without that play the stem becomes a third bearing and takes seat load in bending. It is blown outward with 69 kN: a shoulder inside the body and two thrust washers hold it, so it cannot leave even with the drive removed.
- **Seat (A04) and carrier (A14).** PCTFE in a groove that holds three sides of it. A free polymer ring of 108 mm bore shrinks 1.95 mm to 108 K (PTFE, [NIST fit](https://trc.nist.gov/cryogenics/materials/Teflon/Teflon_rev.htm)); its carrier 0.23. Unheld, it leaves the groove. Behind it stands a lip of silver plated K-500 that takes over with more leak if the polymer goes.
- **Seat bellows (A06).** Pushes the carrier onto the ball with 1 to 2 kN and lets it follow 0.3 mm. It also seals the back. Its mean diameter sets how much line pressure adds: 111 mm against a seat of 108 gives 28 kN, on 540 mm2 of contact 52 MPa.
- **Flow tube.** The carrier's inner lip bridges the gap to the ball bore when open. An open cavity beside a stream of 39 m/s rings, here near 3.1 kHz, and warms.
- **Stem seals (A07).** Two sprung lips with a vented room between. The second lip sees 1 bar, so a leak of the first is measured and carried away. The heater patch keeps that room dry; ice under a lip cuts it.
- **Cover (A05), 16 screws M20** on 215 mm: seal circle 178, pull 1.36 MN, preload over pull 1.93.

**What killed such a valve.** On 27 December 1978 a Shuttle engine's main oxygen valve burned on the stand. The stream rang near 7,200 Hz, an A-286 screw loosened, its thread fretted on thin steel shims and lit them; the fire went on through an inlet sleeve and a bellows of 718. Closing a small gap at the inlet flange ended the tone. In February 1979 a Kel-F ball seal melted from inside under 7,400 Hz ([NASA TM-82424, pp. 15 to 19](https://ntrs.nasa.gov/citations/19810018654)). Five rules of this valve come from there: no screw, no shim, no steel in the stream; every loose thing held by its shape; cavities closed; an accelerometer on the body; and a polymer seat only as thick as it must be, 2 mm, so that it cannot heat inside.

### 4.3 Main methane valve (VLV-B)

Same machine, smaller bore, more pressure: 356 kN, bushes of 42 by 38 mm at 111 MPa, 865 N m to turn, stem 32 mm, 14 screws M18 on 165 mm, body 206 mm across. Alloy 718 throughout, chromium plated ball; methane forgives both. It hangs below the pump horn and feeds the two downcomers from its tee. The seat is colder in service than on the bench by 150 K, so its load is set cold.

### 4.4 The two branch valves (VLV-C, D)

These two small streams set the temperature of both turbine gases. Six percent of the oxygen and four of the methane are the engine's reins.

**Oxygen, to the methane-rich burner.** 21 bar lie between pump and dome. At the 30 mm bore of the first draft the line took 10.6 of them; the valve could open wholly and gain only 10 % of flow. At 38 mm (`d_FPOV`) the line takes 4.1. The valve then works at 443 mm2 of 1,134, with 77 % in reserve and four fifths of the drop in its own hands. Authority over the stream is the whole point of this part.

**Methane, to the oxygen-rich burner.** 153 bar in one step means a hole of 7.9 mm and a jet of 265 m/s. The stream loses 161 kW there, some of it as noise on the pipe wall. Five shells with offset holes take 31 bar and 119 m/s each. Process valves have used such cages for decades; none is published for this duty in an engine.

**Balance.** An unbalanced sleeve would need 125 kN. Holes through its head leave 3 percent of the area, 3.8 kN plus seals. The stem of 16 mm is pushed out by 11 kN, the largest force left. The nut that turns rotation into stroke stands outside the oxygen (C10): no thread, no bearing and no wear chip inside.

**Guide.** The cage guides the sleeve, the pin between sleeve and stem has 0.1 mm of play. If both guided, they would jam at the first degree of misalignment.

**Curve.** Windows are cut so that equal strokes give equal ratios of flow, about 1.35 for each tenth of travel (assumed until the engine model asks for its own). The window edge is sharp and replaceable; it wears first.

### 4.5 Drives (VLV-E)

**Why electric.** A hydraulic drive is smaller for the torque and needs a pump, oil and lines next to oxygen. A pneumatic one is spongy. Brushless motors with two windings, gear and brake need only wires. The brake holds the last position without current.

**Gear.** 3,180 N m at the stem through 100 to 1 at 70 percent is 46 N m at the motor. A strain wave gear is lighter; its thin cup winds up and fatigues under a hammer load. A two-stage planetary with four planets sees 179 MPa in the last ring. The housing carries 6061 aluminium, dry and warm, behind a spacer of glass laminate that lets through less than 20 W.

**Knowing the position.** Two resolvers on the output shaft, not on the motor. Between them and the ball lie the spline (0.02 to 0.06 mm) and the tongue (0.2 mm): 0.5 degrees of play at the ball. Flow near the closed end changes fast with angle, so the drawing calls out that play as a number.

### 4.6 Small valves and the gas pack (VLV-P)

The pack is two drilled blocks and never one. The oxygen side is Monel 400 and serves four purge lines, the methane side is 316L and serves three and the lift-off seal; each has its own filter, regulator, relief valve and feed hose. One shared block was drawn before. It joined an oxygen dome at 253 bar and a methane manifold at 253 bar through two check seats and a few centimetres of drilled hole, in aluminium: two leaking seats would have mixed the propellants in a metal that burns. A drilled block still beats twenty fittings. Every line carries two check valves in series with a vented space between them, so one leaking seat is read at the vent and harms nothing; those on the oxygen side are Monel with a PCTFE seat. Every length of pipe that can be shut at both ends while cold has a relief valve and a disc: liquid that warms in a closed pipe rises by about 10 bar for each kelvin (class value, assumed; the [NIST tables](https://webbook.nist.gov/chemistry/fluid/) give it for each state). The set points belong to operation and are not given.

## 5. Structure

### 5.1 Thrust cone (GIM-S01)

1,639 kN (`F_vac`) go from the dome lid to a ball of 124 mm. A truss is a little lighter and puts its feet on six points of a lid that hates point loads; a solid pillar leaves no way to the igniter. The cone spreads the load on 24 studs and lets the igniter pass through one of four windows. Mean diameter 280 mm, wall 10: 261 MPa plain and 363 between windows at 1.4 times thrust. Wall 8 gives 454. Buckling is far off, 5,200 MPa. **718, not titanium.** Ti-6Al-4V saves a third of the mass and burns in oxygen from 0.07 bar ([NASA](https://ntrs.nasa.gov/citations/19920013202)); this cone stands over an oxygen dome with a flange, a torch and drain lines.

### 5.2 Gimbal (GIM-G)

A lined ball in a socket. The alternative is a cross with four needle bearings: less friction, two axes that are truly apart, more height and four small lines of contact. The ball has one large face and no part that can fall out of place.

- **Pressure on the liner.** The projected ring from the pole to 65 degrees carries 231 MPa (`s_ball`). At 55 degrees it is 283, above the 260 we allow. Makers list static limits of 410 to 550 MPa for woven liners ([maker's sheet](https://www.rbcbearings.com/literature/pdfs/TD_RBC_Plain_Bearings_Liner_Information.pdf)); NASA's gimbal lubricant study designed for 138 ([NASA](https://ntrs.nasa.gov/citations/19760011413)). We stand between the two, and that is a question for a test. The socket must therefore reach at least 59 degrees, which is also why the retainer ring below is a separate part.
- **Friction.** 0.08 (`mu_gim`) on 62 mm at full thrust resists with 8.1 kN m: 17 kN at each actuator, in every motion however slow. Inertia at 12 rad/s2 (`acc_gim`) of an engine of 2,359 kg m2 (`J_eng`) about the ball asks 59 more, the ducts 8.
- **Metal.** 15-5PH in its tough condition, hard faced. 300M is far stronger and known for cracking under steady stress in salt air. For a part whose loss is the vehicle, margin comes from size.
- **Vehicle plate (G06).** 7075-T7351, the condition that resists stress corrosion. It touches nothing wet.

### 5.3 Steering actuators and their lugs (GIM-A)

Two electric roller screws at 480 mm (`arm_act`). Inertia and friction ask 84 kN (`F_act`), a bell side load of 40 kN asks 160 kN (`F_act_side`). Column of 50 mm rod: 124 kN per mm. The engine then rocks on its locked actuators at 20 Hz; the vehicle's own mounts lower that. Stroke 84 mm for 5 degrees, 118 with corner and end stops. The rod buckles at 7.7 times its load.

**The lug** is where a sketch fails. The pin stands 208 mm outside the body. A bracket on four studs turns 160 kN into a lever and pulls 146 kN on each stud. The truss lug has two bars to two feet 225 mm apart; each foot sees 156 kN straight, on four studs M16 (preload over pull 2.7). Pin of 30 mm: 113 MPa of shear, 253 of bearing on the ball of the rod end.

### 5.4 What holds what

The turbopump hangs on one spool and is steadied by two struts. The controller stands on four rope mounts, tuned near 40 Hz (assumed). Large pipes sit in clamps that slide lengthwise. Small lines sit in cushioned clamps every 200 to 300 mm. Rule: every part has exactly six constraints, and the drawing of the assembly lists them. A seventh one shows up as a cracked bracket.

## 6. Flanges, studs, static seals

**The flange type.** Metal to metal outside the seal, pressure-opened metal C-ring in a groove, studs close in. SP-8119 shows the next step, taken by the Shuttle engine: the faces touch on a narrow land just on the pressure side of the seal, with 0.030 inch of gap outside. The flange then pivots at the seal and does not open it when it rolls; the source credits it with more than 1,200 lb of engine mass, at 10,000 psi in service and 18,000 in test ([NASA](https://ntrs.nasa.gov/citations/19770017247)).

Our flanges are 42 to 48 mm thick, so the sum decides. The main oxygen flange rolls by 4.2 mrad: 12 um at the seal if it pivots 3 mm from it, 100 um if it pivots at the studs. The methane hot flange 28 and 225 um. A silver plated ring springs back by about 100 um (assumed). **So all joints above 200 bar get the inner land.**

**Preload is the design.** The table draws studs to 670 MPa (`S_pre`) and asks 1.4 (`SF_sep`) over the pressure pull. At the 90 % mark, with NASA's scatter for torque of 25 percent ([NASA-STD-5020](https://standards.nasa.gov/standard/NASA/NASA-STD-5020)):

| Joint | Studs | At the middle pressure | At the 90 % mark by torque | By measured stretch |
|---|---|---|---|---|
| Oxygen-rich duct | 24 M14 | 2.14 | 1.64 | 2.01 |
| Methane-rich duct | 20 M12 | 2.06 | 1.38 | 1.75 |
| Main oxygen line, with 3.5 kN m from the pipe | 12 M16 | 2.06 | 1.26 | 1.61, then 1.43 |
| Main methane line | 12 M14 | 2.03 | 1.36 | 1.72 |
| Warm methane line, with 3.2 kN m | 12 M16 | 2.41 | 1.62 | 2.05, then 1.79 |
| Dome lid | 28 M20 | 1.80 | 1.35 | 1.71 |
| Preburner to oxygen turbine | 24 M22 | 2.01 | 1.28 | 1.62 |
| its cap | 24 M22 | 1.84 | 1.13 | **1.44** |
| Pump casings | 22 and 20 M27 | 2.28, 2.23 | 1.40, 1.50 | 1.78, 1.90 |
| Chamber flange | 40 M16 | 1.64 | 1.23 | 1.56 |

Every stud over M10 therefore has ground ends, and its length before and after is written on the sheet. A stud of 200 mm grip grows 0.67 mm; 5 um of reading error is one percent. Torque alone is not accepted on any pressure joint. With M20 the preburner and its cap fell to 1.36 and 1.20. They have M22 now, and the cap at 1.44 is the least of all. The pump covers are judged once more with the whole pump pressure on the seal circle, as if the casing had filled behind the volute: 1.43 (`sf90_pO`) and 1.52 (`sf90_pF`) by measured stretch. With M24 the oxygen cover stood below 1.4. This is the first joint to give up when the chamber pressure rises.

**Heat and cold.** 718 studs in K-500 at 108 K lose 19 MPa: the flange shrinks 0.216 percent, the stud 0.204. Studs of the hot spools stand cooler than the flange and gain. Studs are never in oxygen.

**Count.** The first draft had 24 studs for four main oxygen flanges of twelve. The count is now 48, methane 36, small branches 48, rings of the oxygen lines 7 instead of 6, lock plates 108.

**Faces.** Across the ring's path 0.4 um for gas, 0.8 for liquid, lay in circles about the axis. SP-8119 asks 16 to 32 micro-inch with circular lay. A scratch across the lay leaks at any preload. Groove depth +-0.025 mm, squeeze 0.35 +-0.05. A protecting cover belongs to each face; NASA's own practice sheet on cryogenic seals names handling scratches as a main cause of leaks and prefers rings that are opened by deflection and pressed by pressure ([PD-ED-1208](https://extapps.ksc.nasa.gov/Reliability/Documents/Preferred_Practices/1208.pdf)).

**Two rings and a groove.** Hot joints have a second ring now on both sides (new: DCT-K06). Between them runs a groove with a port (DCT-L21). It lets a person read the first ring alone, and tells which of the two failed.

## 7. Instruments, controller, harness

**Pressure.** 28 static cells and 7 fast ones. A static cell sits on a block away from the heat, at the end of a sense tube. That tube is an organ pipe: 0.4 m full of liquid oxygen rings at 688 Hz, with warm methane at 438, with oxygen-rich gas at 274 (I1). Everything above a third of these is lost. So: slow control pressures by tube, anything about stability by a fast cell flush with the wall, cooled, not in a tube. Taps are 0.8 mm, square to the wall, edge sharp and without burr.

**Temperature.** Gas probes have a 6 mm sheath that stands 22 mm into the stream. In the oxygen-rich gas it sheds at 2,971 Hz and rings at 7,856, a ratio of 0.38. In the methane-rich gas it is 0.60. The thermowell rule of ASME PTC 19.3 TW lets 0.8 pass, and only 0.4 where shaking along the stream is not proved harmless. Shorten that probe to 18 mm: 0.40. The oxygen probe's sheath is nickel, not platinum: a broken tip then meets the injector as nickel. The probe reads the stream total minus conduction; its true error is the uneven stream. Three probes at 120 degrees show it, one hides it.

**Speed and place of the shaft.** Four radial and two axial eddy probes, two speed pickups each. The teeth are of magnetic steel sealed in nickel on the oxygen side.

**Flow meters** at the inlets are for a test article only.

**Controller (INS-H).** Two channels in one box, each on its own power, with 14 circular connectors. A flat box of 360 by 130 by 260 mm between cone and inlet legs, on rope mounts, with a shield toward the preburners. Alternatives were a box on the vehicle (long looms, no heat) and electronics in each drive. Sixty watts (assumed) leave through its painted faces, not through the bracket: rope mounts and straps carry almost no heat (NERVES-AND-COAT 1). Faces that carry current to ground are nickel plated, not painted.

**Harness.** 66 sensor connectors, 14 at the box, two looms that never share a clamp: a cut finds one. Signal and power run apart by 50 mm and cross square. Bend radius at least ten times the loom. Every branch has a drip loop below its connector, because frost turns to water. Clamps every 150 mm beside the turbopumps, 200 elsewhere; a slack of 10 mm at each joint that moves, and a loop that gives 34 mm where the bundle crosses to the vehicle (NERVES-AND-COAT 1). Within 100 mm of hot metal the sleeve is silica. Every connector has its own key position, so that no two neighbours can be swapped.

## 8. Shields and insulation

- **No liquid air forms on these ducts.** Air at one bar gives its first drop at 81.7 K and is all liquid at 78.9 ([Lemmon and others, table A1](https://srd.nist.gov/jpcrdreprint/1.1285884.pdf)). Oxygen at 90 K and methane at 112 K leave no skin that cold. What forms is frost and later ice. The texts of the parts now say so. If a vehicle cools its oxygen below about 80 K, the answer turns round, and drip shields become a safety part.
- **Cold foam (K01, K02)** is there for hands and against thick ice; at 20 mm its skin still frosts, at 265 K. The bare oxygen duct would warm its stream by 4 mK, nothing for the pump. Foam near oxygen must be a grade cleared for it; water inside foam turns to ice and tears it, so the film skin is the real part.
- **Hot blankets (H01 to H05)** keep 823 to 875 K surfaces away from looms, and heat in the wall. Oxygen side: Monel foil, no organic binder. The blanket must come off at every flange without cutting: laced, not welded.
- **Base shield (B01 to B04).** Twelve petals close the gap between the moving bell and the fixed vehicle plane against recirculating hot gas. The heat flux at this base is unknown to us (it depends on the vehicle), so its thickness is a placeholder and says so.

## 9. Metals

### 9.1 The rule before the table

A metal in this engine is chosen in this order: what gas or liquid touches it, at what pressure; what it may rub on; how it cracks; how strong it is at its temperature; how it shrinks beside its neighbour; whether it can be joined; what it weighs. Strength is fourth. `DUCTS-VALVES-STRUCTURE-METALS.metals.csv` applies this to every kind of the register. It is written by section T1 of the program from the register, so a changed alloy changes its verdict. The 63 alloys that stood open are now named; those of other sections carry the words "section owner to confirm".

### 9.2 Alloy by condition

Yield and strength in MPa. "Low end" is the lowest figure of a maker's range, not a design allowable. An A-basis for our forms exists for almost none of them in public.

| Alloy and condition | Cold | Room | Hot | Kind | Used for |
|---|---|---|---|---|---|
| Monel K-500, aged | 827 / 1,262 at 77 K, sheet | 690 / 965, low end | 641 / 965 at 600 K | published, [bulletin](https://www.specialmetals.com/documents/technical-bulletins/monel-alloy-k-500.pdf) tables 8, 9, fig. 9 | all strength in oxygen |
| K-500 butt weld, aged after | 1,172, 93 % of sheet | 972, 92 % | | published, table 9 | pipe welds |
| K-500, printed, pressed hot, aged | | 517 / 724 | 481 / 724 | assumed, 0.75 (`k_print`) of bar | casings, injector |
| Monel 400, annealed | | 172 / 482 | about 180 / 550 at 560 K | published, [bulletin](https://www.specialmetals.com/documents/technical-bulletins/monel-alloy-400.pdf) | small oxygen lines |
| Monel 400, cold drawn, stress relieved | | 379 / 586, low end | open at 540 K | published | the coil |
| Nickel 200, annealed | | 103 / 379 | | assumed class value | liner, probe sheath, washers |
| Alloy 718, aged | 1,196 / 1,634 at 77 K | 1,034 / 1,276 | 1,020 / 1,193 at 811 K | cold and hot published, [bulletin](https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-718.pdf) tables 19 (the high condition), 20; room is the class minimum, assumed | methane side, studs, structure |
| Alloy 625, annealed | | 414 / 827 | 430 / 910 at 811 K, bar curve | published, [bulletin](https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-625.pdf) fig. 3 | sheet, bell, brackets |
| Haynes 282, aged once | | 733 / 1,170 | 618 / 1,018 at 922 K | published, [maker](https://haynesintl.com/wp-content/uploads/2025/09/282-Brochure-Single-Step-Aged.pdf) | methane wheels, exhaust casing |
| Haynes 230 | | 365 / 827 | read the maker's table | published in the [hydrogen survey](https://ntrs.nasa.gov/citations/20160005654) | liners |
| 316L, annealed | stronger when cold | 170 / 485 | | class minimum, assumed | inlet ducts, methane small lines |
| 15-5PH, H1025 | | 1,000 / 1,069 | | class value, assumed | gimbal, dry pins |
| A286, aged | | 847 / 1,089 | | published, survey above | dry screws |
| MP35N, drawn and aged | | 1,586 / 1,793 | | class value, assumed | gimbal ring pins |
| 7075-T7351; 6061-T651 | | 372 / 476; 241 / 290 | | first figure published, rest class values | dry plates and boxes |

**What this decides.** The methane spool in Haynes 282 would need 5.0 mm of wall where 718 needs 3.7, at 823 K: 718 wins up to about 900 K, above that it overages and 282 takes over. The turbine housing and wheels, at 875 K and in creep, stay with 282. Downcomers in 718 weigh half of 625.

### 9.3 Oxygen

The number to read is the lowest pressure at which a rod, lit at its lower end, keeps burning ([NASA, table 2](https://ntrs.nasa.gov/citations/19920013202)):

| Metal | Bar | At our pressures |
|---|---|---|
| Monel K-500, Monel 400, Haynes 214, MA754 | above 689, the end of the test | K-500 is the only one of them that is strong and forgeable; 548 is 0.8 of the highest test |
| Nickel 200 | above 552 | level with our pump discharge; used at 527 and below |
| Alloys 600, 625 | 207 | not in hot oxygen; methane side only |
| 718, 304 steel class | 69 | inlet duct at 8 bar, yes; never beyond the pump |
| Aluminium, 6061 | 1.7, 6.8 | dry side only, no rub near a leak |
| Ti-6Al-4V | 0.07 | nowhere on the oxygen half |

Four warnings. **One:** those tests were cold gas, thick rods, no flow. Nobody has published a value at 440 bar and 600 K, printed or cast. That is question 1 of open.md and it stays open. **Two:** particles light metal above about 30 m/s when they strike at 45 to 90 degrees; the worst place is just behind a valve or orifice ([NASA/TM-2007-213740](https://ntrs.nasa.gov/citations/20070016582)). Our main line runs at 39 m/s. So: long radius bends, a chamfer of 15 degrees behind each orifice, no blind drilled end, and a strainer before the pump. **Three:** thin things burn first. Shims, wires, 0.4 mm bellows plies, seal lips: each thin part in oxygen is K-500, silver or nickel. The two plies of the inlet joints are 718, at 8 bar against 69. **Four:** cleanliness is part of the alloy. A finger mark is fuel.

**Polymers** (PTFE, PCTFE) burn at our pressures if they are heated by a shock of gas, by rubbing or by shaking. They sit in liquid, thin, held in metal that carries heat away, with metal behind them. In the hot gas there are none. PEEK is not used in oxygen. The cage metals and liners of the pumps are in TURBOPUMPS.md 10.

### 9.4 Methane, hydrogen, soot

**Cold methane** harms no metal of ours in the sources we read. **Methane-rich turbine gas** is a different thing: by moles 80 % methane, 8 water, 5 hydrogen, 5 carbon dioxide, 2 carbon monoxide (M1). That is 23 bar of hydrogen at 875 K before the turbine and 13 after.

Hydrogen lowers the strength of notched metal most near room temperature. The public numbers are for 345 to 690 bar at room temperature ([NASA/TM-2016-218602](https://ntrs.nasa.gov/citations/20160005654)): 718 in its usual condition keeps 0.53 and 0.46 of its notched strength, in the condition taken above the delta phase 0.92; 625 and Haynes 230 keep 0.76; Waspaloy 0.95; A286 0.97; 316 all of it; K-500 0.45; Haynes 282 is not listed. Our hydrogen pressure is 15 to 50 times lower and the metal is hot, so the loss is smaller. How much smaller is not published. **Decision:** the methane spool is 718 in the high condition (AMS 5664 class), at the cost of some strength; fillets in this gas have at least 3 mm radius; the studs outside are Waspaloy.

**A finding for the combustion lead.** The injector body (INJ-H01), the posts and the torch tube are K-500 and touch this gas on one side. K-500 is the best metal of the engine in oxygen and among the worst listed in hydrogen. At 13 bar and 820 K it may be harmless; there is no public test. The methane side of the interpropellant plate should carry a skin of nickel or copper, or the question should be stated on the part.

**Soot and carbon.** NASA burned liquid oxygen and methane in preburner mixtures and found no carbon deposit ([NASA](https://ntrs.nasa.gov/citations/19900009152)). Metal dusting, the slow crumbling of nickel alloys in gas with carbon monoxide, belongs to 700 to 1,100 K and long times; 4.6 bar of carbon monoxide for an hour is a question, not a known danger.

### 9.5 Coatings and surfaces

| Coating | Where | Thickness | Why not something else |
|---|---|---|---|
| Hard nickel, polished | ball and sleeve in oxygen | 25 um | chromium flakes; carbide layers have binders we cannot clear |
| Silver | C-rings, nuts, cage bores | 25 to 50 um, 8 on threads | soft, does not light, keeps threads from seizing; never near sulphur |
| Chromium | methane ball, push rods | 25 um | hard and smooth; kept out of oxygen |
| Tungsten carbide, sprayed | methane sleeve | 100 um, ground | wears least against sand-like particles |
| Molybdenum disulphide film | gimbal ring pins, dry gears | 10 um | works in vacuum and cold; not wet by oxygen |
| Anodised, sealed | aluminium | 20 um | bare spots for bonding are nickel plated |

Hydrogen left in a plated ring or stud can crack it, so the drawing asks for proof that it is gone. A drawing that says "plate" without a thickness and a place to stop is wrong.

### 9.6 Welds and other lasting joints

- **K-500 to K-500, 718 to 718:** butt welds, full depth, root inside flush within 0.2 mm, in the aged condition. A lap or fillet weld in oxygen leaves a crevice and is not used. K-500 butt welds keep 92 to 93 percent (table above).
- **Never by fusion:** aluminium or titanium to anything here; K-500 to 718 in thick sections until proved (FPB-H05). One transition exists, Monel 400 to 316L above the gimbal in the tank line; none on the pressure lines.
- **Bellows to collar:** the plies end in a sleeve, and the joint sits on the pipe side of the wave, where the bending is least.
- **What the solid must show:** a crown of 0.5 to 1 mm, a colour band on nickel, a ground root where oxygen runs, and the weld number. A weld is a feature with a name, a place and a length.
- **Brazes:** silver on K-500 (OTP-N03). Silver between two propellants never.

## 10. Tolerance stacks

Worst is the plain sum, RSS the root of squares (S3).

| Stack | Worst | RSS | What it does, and what takes it out |
|---|---|---|---|
| Gimbal centre off the throat axis | 0.47 mm | 0.19 | 770 N m, 1.6 kN on an actuator; nothing takes it out. The throat to its spigot (0.15) is the largest part |
| Tilt of the thrust line | 0.45 mm/m, 0.026 deg | 0.21 | shim under the vehicle plate, ground once |
| Gap for the oxygen spool | 0.65 mm | 0.34 | both faces of the spool ground to the measured gap |
| Last flange of the main oxygen line, each axis | 1.7 mm | 0.98 | spigots take 0.05 to 0.1; rotation of the pipe on its spigots and the ground rim of the trim orifice take the rest. What remains is spring: 10 kN per mm on this route, 350 on the straight one |
| Seat to ball along the pipe | 0.22 mm | 0.11 | the seat bellows, 0.3 mm |
| Actuator, pin to pin | 1.7 mm | 1.08 | thread of the rod end, 6 mm each way; 1 mm is 0.12 deg |
| Downcomer foot | 3.1 mm | 1.9 | the arc, 0.4 kN per mm |

**Reading them.** Two chains in this engine have no adjustment: the thrust line inside the injector, and the ring grooves. There the tolerance must be bought at the machine. Every other chain ends in one part that is ground or turned at fitting; the drawing names it and leaves it 1.5 mm of stock.

## 11. Mass

W1 adds the parts from their sizes. The yardstick is NASA's 1983 study of an oxygen and methane staged combustion engine of 2,980 kN ([NASA, report pp. 18, 20](https://ntrs.nasa.gov/citations/19830008111)), taken by thrust, factor 0.55.

| Group | Main items, kg | Sum, now the target | First target | Study, scaled |
|---|---|---|---|---|
| DCT | oxygen inlet 66, methane inlet 45, main oxygen line 70, main methane line 26, warm methane 49, downcomers 33, branches 22, hot spools with rings and studs 35, cold studs 29, coil and tank lines 21, small lines and fittings 37, brackets 12, seals and plates 5 | 450 | 185 | 388 |
| VLV | main oxygen valve 68, methane 36, branches 16, drives 46, gas pack 19 | 186 | 120 | 159 |
| GIM | cone 32, gimbal 38, actuators 56, lugs 19, sway struts 11 | 157 | 140 | 45, without cone and actuators |
| INS | box 21, harness 26, sensors 12 | 59 | 60 | 54 |
| TPS | 22 | 22 | 22 | not listed |

The five groups weigh 873 kg, not 527. With them and the combustion lead's 105 kg more the engine is 2,232 kg (`kg_all`), and thrust at sea level over weight is 70 (`TW`), not the 88 of the first draft. The study engine had 78 in vacuum; ours has 75. **The first mass target was a hope.** It can come down through inner-land flanges and manifolds printed in one piece with their flanges. Removing safety factors is not on the list.

## 12. Drawings and whether the parts can be made

Datum A is the axis of the part's own main bore, B its sealing face, C a dowel hole or keyway for angle. Fits are rows of the joints file. Ra in um. "Yes" means with machines on the market, not that anyone tried.

| Part | Datums, fits, tolerances that matter | Surface | Can it be made as drawn? |
|---|---|---|---|
| DCT-H04, H12 hot spool | A bore, B one face; faces parallel 0.05, flat 0.01; spigots H7/f7; length "to suit, stamped" | groove 0.4, bore 1.6, no step at the liner | Yes. A turned forging. Stops it: nobody measured the gap |
| DCT-H02 main line | A at the valve end; far flange within 0.8 true position; ovality of bends 5 %, thinning 12 %; cold offset 1.5 mm stated | bore 1.6, polished at bends | Yes. The wrap at 374 mm is bent pipe, 16 % of stretch outside; the turns of 110 mm would stretch by half and are bored elbows, welded in |
| DCT-O02 bellows | mean diameter +-0.3; wave height +-0.2; ply 0.40 -0.02; spring rate measured, not calculated | no mark deeper than 0.01 | Yes, a specialist's part. Stops it: scratches from tools |
| DCT-O04 ring | four bores in one plane 0.05, square 0.05, H7 | bores 0.8 | Yes |
| DCT-O08 elbow | two halves with vanes, welds on the neutral line; mouth true to flange 0.3 | weld root flush | Yes. A 0.75 D elbow of 220 bore cannot be bent from pipe |
| DCT-X01 coil | outline +-1.5 on a frame; wall never below 2.6; one tube, heat number on it | inside clean and dry; outside no die mark | Yes; 9.1 m in one length is a common mill length. Getting it into the casing decides the casing's joint |
| VLV-A01 body | trunnion bores in line 0.02 through A; seat bore square 0.02 to them | 0.8; ball room 1.6 | Yes. A 40 kg forging with one deep room; reach of the tool from the cover side is 170 mm |
| VLV-A02 ball | form 0.005 on the sphere, centre on the journal axis 0.01 | 0.05 | Yes. Stops it: the plating's edge at the bore |
| VLV-A04, A14 seat and carrier | seat stands 0.4 proud; groove closes on the third side by its shape | contact 0.1 | Yes. A ring that has been fitted once is not used again |
| VLV-D09 five-shell cage | shells fit 0.02; holes 2.5 mm, 23 a step, offset by half a pitch | edges sharp, no burr | Yes; a burr changes the flow. Flow measured, not calculated |
| GIM-S01 cone | faces parallel 0.03, spigots coaxial 0.04; windows with 12 mm corner radius | 1.6; no tool mark across a corner | Yes |
| GIM-G01, G03 ball and socket | sphere form 0.02; gap 0.03 to 0.08 with liner; centre to spigot 0.025 | ball 0.1 | Yes. An even liner over 65 deg of sphere is the hard part |
| GIM-A11 truss lug | pin bore true to both feet 0.1; feet in one plane 0.05 | bore 0.8 | Yes |
| DCT-F studs | rolled thread, ends ground parallel 0.01, length engraved | thread 0.8 | Yes; stock with ground ends |
| INS-H01 box | lid face flat 0.05; bonding faces bare | 1.6, black outside | Yes |

Four parts carry no "yes" because the metal behind them is unknown: the exhaust casing with the coil bosses, the injector necks, and both preburner caps with a side entry, all in printed or thick K-500.

## 13. What goes wrong, what the eye catches, what the bench teaches

**Usual failures, in the order I expect them here:** a small tube cracks beside its fitting; a liner or ply of an inlet joint cracks from flow; a stem or seat leaks after grit; a connector goes wet; a flange weeps after its first cold; a comb wears through the coil; a bracket holds a seventh time what six points already held. The rare one is fire behind a valve.

**A trained eye looks first** at whether the pipes could move: a line drawn straight between two hot things says that nobody loaded it. Then: is there room for a spanner and for the nut to come off its stud; do the bellows have rings and a shield; do bolts stand close to the seal; does a tube leave its fitting straight for two diameters before it bends; do elbows thin on the outside; are oxygen lines apart from methane lines all the way down; does a valve have a cover the ball fits through; is anything held by a clamp that also has to slide.

**What that asks of the solids**

- Both ends of every stud are flat and in reach, so that its length can be read.
- The last flange of a long pipe meets its partner without force; where it does not, the offset stands on the drawing.
- Every bellows has a place for its shipping bars and nothing that invites a hand to lift it by its waves.
- Every C-ring shows its contact line, so that a visitor sees where the seal is.
- Looms get their length from the engine tilted into the far corner, not from the straight one.
- The outer end of each valve stem carries a mark that shows how the ball stands.

## 14. How to know it is right

| Claim | Number | Check that can prove it wrong |
|---|---|---|
| Inlet joints follow the engine | 11.0 and 11.8 deg, limit 14 | solid model turned to 36 points on the edge of the steering square; no liner, ring or shield touches |
| Bellows live | range 1,689 of 2,068 MPa; column 19 bar against 8 | shell model with plies; measured spring rate within 30 %; bend cycles to 4 times life |
| No flow tone in the joints | liner; shaft tones 367, 533 Hz clear by 15 % | water flow with a microphone; excitation of TM-82556 |
| Pipes do not bend flanges | peaks 133, 270, 297 MPa of 483 and 638 | shell and beam model from the solids; force on a real pipe with a scale at its free end |
| Hot mouths lose what the balance says | 6.8 and 7.1 bar | averaged flow in the solid, real gas, three grids; model in air at equal Mach number |
| Even filling | 4 % | mass flow of each element from the same flow solution |
| Studs hold | 1.4 at 660 and 770 bar | contact model with roll; length of every stud before and after pressure |
| Valve turns | 1,590 and 865 N m, drawn for twice | torque at full pressure on a cold bench |
| Branch valve steers | drop share 0.80, reserve 77 % | flow against stroke in water |
| Coil | 460 to 540 K gas, skin 396 to 460 K, ice free | conjugate heat sum with real oxygen; steady test in warm air first |
| Cone, lug, gimbal | 363, 248 on studs, 231 MPa | solid model at 1.4 times load; proof pull |
| Mass | 873 kg | volume of each STEP times density, against W1, part by part within 10 % |
| Metals | one row for each kind, no part inside its burning range | `ducts_metals.py T1` prints any that is |

## 15. Questions a visitor will ask, and where the answer lives

| Question | Part | Answer in |
|---|---|---|
| How does a pipe bend while the engine swings? | DCT-O04 | 3.2, 3.3; moving the engine shows the three angles |
| Why does that pipe make such a detour? | DCT-H02 | 3.4, both routes with their forces |
| What stops the bellows from blowing out like a balloon? | DCT-O02, O04 | 3.3: ring and pins carry 70 kN |
| Why a ball and not a tap? | VLV-A02 | 4.1 |
| How hard is it to turn? | VLV-A03 | 3,180 N m: a grown man at the end of a four metre bar |
| Why five sleeves with holes? | VLV-D09 | 153 bar in five steps, 4.4 |
| What carries the whole engine? | GIM-G01 | 1,639 kN through 124 mm, 5.2 |
| Why nickel and copper alloys, not steel? | any oxygen part | 9.3, and the row in metals.csv |
| Why so many bolts, and why wired? | DCT-F24, F28 | section 6 |
| What is the coil in the exhaust for? | DCT-X01 | it keeps the oxygen tank full as it empties, 3.7 |
| What happens if this seal leaks? | DCT-K01 | groove, port, second ring; one propellant and air, never both |
| Does the cold pipe drip liquid air? | TPS-K03 | no, 81.7 K against 90 |
| How heavy is it and is that good? | whole engine | 11, with the honest 70 |

## 16. The edge of what is known

1. K-500, printed or thick, in oxygen-rich gas at 440 bar and 600 K: no public ignition figure, no hot life of a C-ring in it.
2. K-500 and 718 in gas with 13 to 23 bar of hydrogen above 800 K: no public notched strength.
3. A ball valve of 100 mm at 561 bar: published practice ends well below. The force on its bushes is the design; the liner's wear in liquid oxygen at 112 MPa is not public.
4. The branch valve cage in cold methane: noise and erosion at 31 bar a step are taken over from process plant.
5. Side load of the bell and base heating of the vehicle: two assumed inputs under the lugs and the shield.
6. The better answer may be no pipe at all: valve, volute and preburner cap as one printed body would save two flanges and 60 kg, and could not be parted. I looked at it and stayed with joints that open, because every proof above needs to look inside.

**What is weakest here.** No solid exists. The pipe forces come from a beam, not a shell. The bellows factors were not read from the standard. The inner-land flange is argued, not drawn. The mouth of the hot spool is one paragraph of loss coefficients standing where a flow field must be. The gas pack and the controller are boxes with counts, not yet machines with insides.
