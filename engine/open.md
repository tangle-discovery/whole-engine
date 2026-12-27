# What nobody outside the makers knows

Calculated, never built. This list ranks the unknowns of [ARCHITECTURE.md](ARCHITECTURE.md) by how far each could move the engine. "Moves" says what would change. "Settles" says what evidence would close it. The size of a move comes from `sweep.py` or from a sum in numbers.csv unless the line says otherwise. We looked for public answers to every line and name the closest one we found.

## Could end this design

1. **Does aged Monel K-500 survive hot oxygen-rich gas at 451 bar (`p_O5`) and 600 K, with particles in the stream and a rub on the wheel?**
   Closest public evidence: rods above 689 bar (`pO2_K500`) in promoted combustion, cold gas ([NASA](https://ntrs.nasa.gov/citations/20100021068)); friction ignition near 1,550 K (`T_rub_K500`) in the contact, tested to 242 bar at a sliding speed of 22 m/s, where our blade tips pass at 287 m/s ([par.nsf.gov](https://par.nsf.gov/servlets/purl/10647813)); one NASA oxygen turbine in K-500 at 478 K ([NASA](https://ntrs.nasa.gov/citations/19930021850)). None covers our gas.
   Moves: alloy of 131 kinds of part; gas temperature, wheel speed, the existence of the cycle at this pressure.
   Settles: particle impact and friction tests at 400 bar and 600 K on aged and on printed K-500, and on the nickel-cobalt-chromium patent alloys.

2. **Can a body of this size be made whole in K-500, with 216 posts in one piece, and be inspected at the post roots?**
   Public work prints K-500 as coupons and small parts ([NASA](https://ntrs.nasa.gov/citations/20230010243)). We take 0.75 (`k_print`) of bar strength as an assumption.
   Moves: injector, both preburner bodies, exhaust casing, scroll. With 0.6 the walls grow by a quarter.
   Settles: allowables for printed, pressed and aged K-500 at 90, 293 and 600 K, and a sectioned plate with posts.

3. **How long does the copper wall last?**
   Our figure is 114 cycles (`N_liner`) from fatigue data of a sister alloy, GRCop-84, worst sheet curve ([NASA](https://ntrs.nasa.gov/citations/20060005216), slide 10), with an assumed strain concentration of 2 (`k_eps`). Fatigue life goes with strain to the power -2.1: a concentration of 3 leaves 48 cycles (`N_liner_3`), below the need of 80; with the full heat of Bartz and a concentration of 2 it is 87. The low edge stays red until the chamber play has cured or measured it. Creep and thinning, which end most real liners, are not in it.
   Moves: channel shape, wall, chamber pressure, flights between overhauls.
   Settles: fatigue and creep curves of GRCop-42 near 850 K, and a plastic strain calculation over many cycles on our solid.

4. **Do the damper rings carry the rotors as we say?**
   Both shafts need the damping of a bush at the hot end and the liquid stiffness of their front wear rings: 93 MN/m (`k_seal_O`) and 76 MN/m (`k_seal_F`). The coefficient behind it comes from two seals of one engine, 0.17 and 0.09. Bulk-flow theory for our longer, rougher ring gives 0.043 (`Ck_ring`) ([NASA](https://ntrs.nasa.gov/citations/19850018583)).
   The largest published figure we found for a pump-end liquid bearing of this kind is a design target of 175 MN/m for the SSME oxygen pump ([NASA](https://ntrs.nasa.gov/citations/19940029690)). Ours is below it and leans on damping.
   Moves: without the bush both wheel modes grow, by -0.28 and -0.37 of log decrement. With it they die out: 0.76 (`ld_F`) on the methane shaft, 0.44 (`ld2_F`) when wear has doubled every gap. The methane rotor has least to spare. If the bush damps half of what theory says, that rotor needs a shorter overhang.
   Settles: a seal calculation tested on published hole-pattern data, then the rotor with new and worn gaps on the solids.

## Could move pressures by a hundred bar

5. **What are the real efficiencies of the four machines?** We assume 0.75 to 0.78. Five points less on all four: 705 and 808 bar. Three points more: 522 and 652 bar, and 300 bar of chamber pressure becomes possible at 946 and 1,010. DLR calculates 0.86 for one pump of a smaller hydrogen engine ([DLR](https://elib.dlr.de/206596)); we found none from makers of this class. Settles: flow calculation on our solids with their true gaps, tested on a published pump and a published turbine.

6. **How far below equilibrium is methane-rich gas at 460 bar (`p_F7`)?** NASA measured about 30 percent below equilibrium at mixture ratios under 0.3, between 5 and 11 MPa ([NASA](https://ntrs.nasa.gov/citations/19900009152), page 133). We take 80 K (`dT_fpb`). At equilibrium the pumps need 23 bar more, at 150 K they need 14 to 24 bar less. The composition also sets the turbine work, soot and the main flame. Settles: a kinetic model tested on those runs, then taken to 460 bar.

7. **Where is the fold in reality?** Our balance ends between 278 and 280 bar. Statements by makers name higher chamber pressures without station, efficiency or gas temperature. Settles: any published pressure ladder of such an engine.

8. **What does the jacket really cost?** 138 bar (`dp_jacket`), of which 18 bar (`dp_ring`) are assumed for rings and turns. The roughness of printed channels (15 um (`ks_ch`)) and the heat peak at the throat (99 MW/m2 (`q_t`)) are the two guesses inside the rest. Forty bar more cost 37 bar at the oxygen pump and 77 at the methane pump. Settles: conjugate flow and heat on one channel, tested on a published methane-cooled chamber.

## Could break a part or shake the engine

9. **Does the axial balance hold over the whole range?** It rests on two assumed ratios: static share of the impeller rise 0.67 (`R_imp`) and swirl 0.5 (`k_sw`), the same in front and behind. We found nothing public that gives them for such an impeller. We found the first layout impossible by this sum alone. Settles: flow calculation of both side cavities, including the holes in the wheels.

10. **Is combustion stable in three chambers?** We found no public data for gas-gas elements of this size at 230 bar. The first transverse tone lies at 2,091 Hz (`f_1T`), the first tone of an element post at 3,904 Hz (`f_post`), 5 percent under the first radial tone of 4,352 Hz (`f_1R`) until the guide pads move 14 mm above the lip, which lifts it to 5,480. Settles: single-element tests or a calculation that has met such tests.

11. **How even is the gas behind the oxygen-rich preburner?** 60 flames near 3,000 K must thin out to 600 K within 170 mm (`L_opb`). One streak on a vane is an ignition source. Settles: mixing calculation on the solid, tested on a public oxygen-rich preburner.

12. **What side load does this bell see?** 40 kN (`F_side`) is an assumption. It sizes actuators, thrust cone and chamber flange. Settles: a measured or calculated value for a bell with area ratio 26 at one bar.

13. **How do cold bearings and hot wheels share one shaft?** About 500 K on the oxygen side and 650 K on the methane side fall over some 60 mm, each time. We found no published stresses for such a thermal dam. Settles: a transient heat and strain calculation on the shaft solid.

14. **Do both turbopumps stay in line when the ducts are hot?** They move by 2.1 mm (`grow_O`) and 4.4 mm (`grow_F`). The inlet and discharge pipes push back with forces that nobody has summed yet.

22. **Does the K-500 injector body live beside gas with hydrogen in it?** The methane side holds 13 to 23 bar of hydrogen at 820 K. Nickel-copper alloys lose toughness in hydrogen. Choices: a copper or nickel skin on that side of the plate, or a printed oxygen-safe alloy such as ORCAlloy-21, which NASA has run in an oxygen-rich preburner at 1,200 to 1,500 psi ([NASA](https://ntrs.nasa.gov/citations/20260010015)). Settles: open data on either at 250 bar.

23. **Can the plate between the two gases carry the difference of its two sides?** It is drawn for 90 bar (`dp_ipp_max`), 34 mm thick. The controller must keep the two manifolds closer than that at every moment. We say the limit and not the way it is kept.

## Could spoil a mission, not the design

15. **Where do water and ice collect in the oxygen-rich gas?** The stream stays 71 K (`dT_dew_O`) above the dew point. The coil, the dam of the shaft and dead pockets do not. We found nothing public on what engines of this cycle do about it.

16. **Do metal rings keep sealing after many heat cycles at 460 bar?** K-500 rings lose spring in heat. We found no published spring-back for this alloy. The vented groove tells of a leak; it does not stop one.

17. **Which cages and coatings live in methane and in oxygen at 1.6 to 1.7 million bore times speed?** The one flown reference near it ran in oxygen, with silicon nitride balls ([NASA](https://ntrs.nasa.gov/citations/20100023061)).

18. **Which coating stays on vanes and blades in oxygen-rich gas?** The RD-170 literature mentions nickel ([lpre.de](http://www.lpre.de/energomash/RD-170/index.htm)). Thickness, method and life are not public.

19. **Can one electric drive close a valve at 560 bar and hold it?** Torque of a ball seat at 108 K is measured by valve makers, not published.

20. **What does the plume radiate to the base** at sea level and in vacuum, beside other engines? It sizes blankets and harness.

21. **What does the engine weigh?** 2,232 kg (`kg_all`) is a sum of parts by their sizes. The first target, 1,780, was a hope. Bolted modules in K-500, 8.4 kg per litre, are heavier than a fused engine. The solids will say.

## Shape unknown to the public

141 of 679 kinds in [parts.csv](parts.csv) carry "no" under `shape_published`: we found no drawing, photograph or table of that part for this cycle. 160 have a class drawing in a design guide, 266 are standard items, 112 have a first shape in the parent. The largest blanks are the interpropellant plate with its posts, the oxygen-rich preburner injector, both thermal dams, the hot duct joints and the exhaust casing with its coil. Our shapes there are inventions, reasoned but untested.

## Not answered here, by choice

How such an engine is fuelled, lit, started, throttled or shut down, and how its parts are processed. Those questions stay out of this folder.
