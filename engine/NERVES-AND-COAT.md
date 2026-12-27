# Nerves and coat: sections INS and TPS, and what the four small sections owe

Two sections that a model usually forgets and a mechanic sees first. 74 kinds, 1,663 pieces. The basic rules stand in [DUCTS-VALVES-STRUCTURE-METALS.md](DUCTS-VALVES-STRUCTURE-METALS.md) 7 and 8, wire and cloth as shapes in [CAD-AND-PICTURE.md](CAD-AND-PICTURE.md) 4.7. This brief adds the sums those chapters did not have, from [small_sums.py](small_sums.py) (N1 to N6), and what they overturned. Calculated, never built.

## 1. What the sums overturned

| Written before | What the sum says | Now |
|---|---|---|
| Sixty watts leave the controller by conduction into its bracket | four rope mounts and four copper straps carry 0.29 W/K: the box would stand 212 K over its bracket (N2) | it cools through its painted faces: 322 K with nothing but radiation to a room of 293 K, 351 K among shields at 330. The -Y face stays free; no blanket, no loom over it |
| 20 mm of foam keeps ice off the inlet ducts | its skin stands at 265 K in still air of 293: frost (N3) | 20 mm keeps the skin safe for hands and thins the frost. 30 mm would stay above freezing, and 7 mm of room at the oxygen scroll forbid it. The part says frost, and the drip shields count as parts of that decision |
| A loom needs 10 mm of slack at each joint that moves | the bundle that crosses to the vehicle at radius 250 mm must give 34 mm, both axes at 5 degrees (N1) | a hanging loop there, bend radius ten bundles, clamped on both sides; 10 mm elsewhere |
| Clamps every 150 to 200 mm | at 200 mm a 25 mm bundle rings near 355 Hz, beside the oxygen shaft at 367 (N6; the stiffness of the bundle is assumed) | 150 mm or less on and beside the turbopumps; measure one real bundle before trusting either figure |
| Petals on two hinges with 0.03 to 0.09 mm of play | a petal under 900 K grows 2.7 mm between hinges 300 mm apart (N5) | one hinge holds, the other rides in a slot of 3 mm. Petals overlap by at least 4 mm more than the drawing would need cold |

## 2. INS, the nerves: 56 kinds, 1,439 pieces

**What is felt.** 94 sensors: 35 for pressure (16 of the 700 bar class, 8 of 350, 4 low, 7 fast), 30 for temperature (6 cold, 6 in hot gas, 14 on skins, 4 round the outlet ring), 7 for shaking, 6 for the place of a shaft, 4 for its speed, 8 strain pairs, 2 for leaks, 2 flow meters that belong to a test article only. Each has a boss that some other section owns. **The first drawing is therefore a list of 94 bosses with place, direction, thread and the wall that is left behind the tap**, handed to the owners before they close their castings.

**Hard places.** Shaft probes look through the bearing housing at a rotor that moves 0.09 mm: gap 0.90 to 1.10 mm radial, set by shims, behind a sealed ceramic. Gas probes stand 22 mm into the stream; the methane one is cut to 18. A fast cell sits flush with a wall at 820 K and has its own cooled mount. Two looms never share a clamp, so a cut finds one of them. Signal and power stay 50 mm apart and cross square.

**A loom is a solid with a length.** Its centre line comes from the engine tilted into the far corner. It runs over standoffs with a screw, a washer, a nut and a cushioned clamp, 150 of each. Bundle, overbraid, boot, backshell, plug with its key way, tag, drip loop, lock wire: a photograph shows every one of these, and an empty engine shows none.

**First ten touching parts.** One pressure cell with its crush washer in a boss of the pump casing, lock wire, plug, backshell, 300 mm of loom, two clamps with standoff, screw, washer and nut.

**Ends when** every sensor has boss, lead, clip and plug as solids; every loom keeps ten bundles of bend radius at nine tilts and touches nothing it is not clamped to; every clamp nut is reached; pulling one loom leaves each of the four mean pressures still read by the other.

**What betrays a drawn harness.** Straight wires. Clamps without a foot. All plugs alike. No slack at the gimbal. No tags.

## 3. TPS, the coat: 18 kinds, 224 pieces

**Base shield.** Twelve petals of alloy 625 over silica felt on the lowest hat rings, curtain between them and the vehicle. The lip swings 302 mm on its path from one end of the steering square to the middle, the outer edge of the shield goes up and down by 101 mm (N1). So the shield moves with the bell, and the curtain takes all of it. The heat is not ours to know: it depends on the vehicle and its neighbours. With a plume that looks like 900 K (assumed), 30 kW/m2 fall on the face and the inner sheet stands at 563 K behind 10 mm of felt.

**Blankets.** 20 mm of felt leaves 464 K on the outside of the methane-rich turbine, 383 K on the oxygen-rich one (N4). A PTFE loom may lie near it, a hand may not. On the oxygen side the foil is Monel and nothing in the blanket can burn: no binder, no thread but wire. Each blanket opens by its lacing; every flange, stud and leak port under it can be reached without a cut. A blanket has quilting, hooks, a seam that never lies on a port, and a scorched edge.

**Cold side.** Foam 20 mm in a sealed film, straps, drip shields that lead the water of the frost past controller and turbopumps. No liquid air forms at 90 K.

**First ten touching parts.** One petal with both hinges and pins on 30 degrees of hat ring, the slot, a piece of curtain, one shield standoff with its screw, one half blanket with foil, felt, hooks and wire.

**Ends when** petals and curtain move through nine tilts without touching bell, downcomers or ducts; no blanket hides a nut or a port that the order of assembly still needs; mass within 22 kg (`kg_TPS`) or explained.

## 4. What four other small sections owe

**IGN, three torches.** Hardware only: body, two plugs, exciter, lead, two feed tubes, flange, seals, screws; 20 kinds, 117 pieces. No operating value is given or asked for. The hard one is the torch of the main chamber: its tube passes the cold lid, the oxygen-rich dome and the methane-rich manifold, steadied by two nickel slip rings that throttle a gap and are no barrier. Owed: the gap at both rings when dome and manifold have grown by different amounts; the proof that no path leads along the tube from one gas to the other that the joints do not name; a plug that comes out with the engine on its stand.

**GIM, thrust frame.** 1,639 kN (`F_vac`) through one ball of 124 mm. Owed: contact pressure over the lined bowl at 5 degrees and not only at zero; the cone solved together with the lid it stands on, which the gas lifts while the thrust presses; the lock's load path when an actuator is off; the tilt of the thrust line found by weighing, and one shim that takes it out.

**FPB, methane-rich preburner.** 96 elements in rings of 6, 12, 18, 24 and 36. The turbine under it rings at 14.75 (`npt_bl1_F`) beats a turn: 12 and 18 lie 19 and 22 percent away, and any change of blade or pressure must look at these two rings again. Owed: composition with a kinetic scheme at our pressure, for it sets turbine work and the hydrogen every metal downstream breathes; a cold spot is soot, a hot one a vane.

**VLV, valves.** 85 kinds, 322 pieces. The shut oxygen ball carries 502 kN; bushes and journals are the design. Two purge blocks, one for each side, that share no line, no filter and no relief valve. Owed: seat contact at 108 K, the sleeve's force at small opening, one drive with its gears as true solids, and every rubbing pair in oxygen with its burn figure or the words "no data".
