# Sheet for the forecaster: thirteen rings with holes

Filled in by the keeper on 26 December 2026. Everything down to the line of equals signs may be given to the forecaster. What stands below that line is for the lead and the judge.

You get no source and no word on how these rings or any method did. Answer from this sheet and from programs alone.

**First, before any calculation and without tools:** write down what you remember of tests like these. Can you name the source? Which ring do you believe has the most damping, which the least leak, which the most stiffness? Do you remember any value? These answers go into the lock as `recall_without_tools`.

## 1. The machine

A shaft lies in a housing full of liquid. The liquid enters in the middle through two opposite radial ports, splits, and leaves axially to both sides through two rings, one on each side. One ring is smooth and is not asked for. The other is the ring of this sheet. Each of the thirteen was mounted there in turn, on the same smooth rotor.

The two lands of the rotor are turned off centre. So the land does not stay in the middle: its centre runs round the ring's centre on a circle of radius A, once per turn, in the direction of spin. Spin and whirl always have the same speed ω. No test separates them.

| Size | Value | How sure |
|---|---|---|
| Bore of the ring | 101.6 mm | drawing, no tolerance given |
| Length of the ring | 49.9 mm | drawing, no tolerance given |
| Radial gap between rotor and the land between the holes | 0.527 mm, the same at inlet and outlet | written as 0.526 and as 0.5271 mm; one raw table of R01 says 0.508 mm. No tolerance given |
| Rotor diameter | 100.55 mm | bore less two gaps |
| Radius A of the whirl | 0.127 mm, 0.24 of the gap | keeper's sum from two columns of the raw tables; scatter 1.3 percent, on R01 at level e up to 7 percent less |
| Wall of rotor, and of the ring between holes | "very smooth", no number | words of the source |
| Edge at the inlet | drawn square, no radius given | drawing |
| Rotor land | longer than the ring on both sides | drawing, not to scale |

## 2. The thirteen rings

All holes are round and stand square to the wall. x is the axial distance of a hole's centre from the inlet end of the ring. The drawing does not say which end is the inlet; the patterns are symmetrical within 0.4 mm, so it hardly matters. Row pitch is the distance between neighbouring rows round the bore. "Two rows in turn" means that rows with the two lists of x alternate, so the holes are staggered. All sizes in mm.

| Pattern | Hole diameter | Rows | x of the holes | Row pitch | Open share, stated | Open share, counted by the keeper |
|---|---|---|---|---|---|---|
| P1 | 2.8 | two in turn | 5.0 to 45.0 step 8.0 (6 holes); 9.0 to 41.0 step 8.0 (5) | 4.0 | 0.17 | 0.170 |
| P2 | 3.8 | two in turn | as P1 | 4.0 | 0.34 (once 0.345) | 0.313 |
| P3 | 4.7 | two in turn | 3.5 to 46.2 step 6.1 (8); 6.6 to 43.2 step 6.1 (7) | 5.3 | 0.50 | 0.492 |
| P4 | 7.1 | two in turn | 4.0 to 45.5 step 8.3 (6); 8.3 to 41.5 step 8.3 (5) | 7.3 | 0.59 | 0.598 |
| P5 | 8.6 | two in turn | 5.0 to 45.0 step 10.0 (5); 10.0 to 40.0 step 10.0 (4) | 8.9 | 0.61 | 0.589 |
| P6 | 2.8 | all alike, holes in line | 5.0 to 45.0 step 4.0 (11), see below | 4.0 | 0.34 | 0.339 |
| P7 | 3.55 | two in turn | as P1 | 4.0 | 0.27 | 0.273 |
| P8 | 4.31 | two in turn | as P1 | 4.0 | 0.42 | 0.402 |

"Counted" is hole area over the area of 49.9 mm times the pitch. For P2 the stated share does not follow from its own sizes; take the sizes. For P6 the drawing contradicts itself: it writes 9.0 mm to the first hole and shows twelve holes, which do not fit. Eleven holes from 5.0 mm fit the length and the stated share.

| Ring | Pattern | Hole depth | Depth over gap | Bottom |
|---|---|---|---|---|
| R01 | P1 | 1.016 | 1.93 | flat |
| R02 | P2 | 1.016 | 1.93 | flat |
| R03 | P3 | 1.016 | 1.93 | flat |
| R04 | P4 | 1.016 | 1.93 | flat |
| R05 | P5 | 1.016 | 1.93 | flat |
| R06 | P6 | 1.016 | 1.93 | flat |
| R07 | P2 | 0.508 | 0.96 | flat |
| R08 | P2 | 1.524 | 2.89 | flat |
| R09 | P2 | 1.778 | 3.37 | flat |
| R10 | P2 | 2.032 | 3.86 | flat |
| R11 | P7 | 1.524 | 2.89 | flat |
| R12 | P8 | 1.524 | 2.89 | flat |
| R13 | P2 | 1.524 at the middle | 2.89 | spherical cap: 3.8 wide at the wall, 1.524 deep, so a sphere of radius 1.946 |

## 3. The liquid

One heavy, thin liquid for all tests, near room temperature. Its name is withheld. Density ρ and viscosity μ are given for every point; they move a little because the temperature moved.

- **Law of density:** constant within a point. Take ρ from the point. Compressibility is not in the source. The keeper's estimate for a liquid of this kind is 1 to 2 percent of density at the largest pressure drop.
- **Viscosity:** as given. Over all points it follows μ = 0.1477 + 0.00028 (ρ − 1560) in mPa s, within 0.0015.
- **Two odd readings:** R03d6 and R04d5 carry a density 6 to 7 percent below their neighbours, with a matching viscosity. That looks like a faulty temperature reading. They are printed as found. Take 1555 kg/m³ and 0.146 mPa s for them if you like, and say so.
- **Absolute pressure:** only the drop across the ring is known. Assume liquid everywhere. If your flow would boil at some assumed back pressure, say so.

## 4. The operating points

A name is ring, level, step: `R07c4` is ring 7, level c, speed step 4. Levels a to e go up in pressure. Six speeds make one level. R01 has no level d. That is 64 levels and 384 points.

- **Pressure drop** is supply minus discharge pressure, in bar. The place of the taps is not given. Count the inlet loss as part of the drop.
- **Swirl at the inlet was not measured.** The rig gives the liquid no swirl on purpose, and the ports are radial.
- **Speed** is that of shaft and whirl, in turns per minute.
- One fact about how the settings were chosen is withheld, because it would help to guess an answer. It lies in the sealed file. Use the pressures as settings of each ring by itself.

The block has 384 lines: name, pressure drop in bar, density in kg/m³, viscosity in mPa s, turns per minute.

```csv
point,dp_bar,rho,mu_mPas,rpm
R01a1,1.239,1552.5,0.146,1060
R01a2,1.394,1558.1,0.147,1765
R01a3,1.408,1551.7,0.146,2626
R01a4,1.579,1554.6,0.147,3519
R01a5,1.644,1549.7,0.145,5333
R01a6,2.399,1545.4,0.144,7186
R01b1,3.451,1554.2,0.146,1049
R01b2,3.410,1548.6,0.145,1754
R01b3,3.390,1546.2,0.144,2603
R01b4,3.477,1546.9,0.144,3478
R01b5,3.769,1544.6,0.144,5333
R01b6,4.727,1551.7,0.145,7186
R01c1,5.471,1551.1,0.145,1060
R01c2,5.492,1552.6,0.146,1744
R01c3,5.476,1552.4,0.146,2632
R01c4,5.730,1555.7,0.146,3529
R01c5,6.268,1569.0,0.150,5310
R01c6,6.672,1552.3,0.146,7186
R01e1,24.235,1550.6,0.145,1034
R01e2,24.129,1549.9,0.144,1744
R01e3,24.128,1548.8,0.144,2597
R01e4,24.135,1546.8,0.144,3468
R01e5,24.416,1553.2,0.145,5286
R01e6,24.773,1552.6,0.145,7186
R02a1,2.344,1562.2,0.148,1056
R02a2,2.339,1557.4,0.147,1770
R02a3,2.399,1561.7,0.148,2667
R02a4,2.566,1558.1,0.147,3540
R02a5,2.881,1552.6,0.146,5333
R02a6,3.269,1550.1,0.145,7229
R02b1,5.180,1564.3,0.149,1064
R02b2,5.036,1562.5,0.148,1775
R02b3,5.200,1568.2,0.150,2685
R02b4,5.420,1573.4,0.151,3604
R02b5,5.724,1563.7,0.149,5333
R02b6,6.228,1551.3,0.146,7186
R02c1,7.831,1571.5,0.152,1091
R02c2,7.784,1568.3,0.151,1796
R02c3,7.899,1570.9,0.151,2691
R02c4,7.818,1563.8,0.149,3540
R02c5,8.127,1564.8,0.150,5333
R02c6,8.606,1557.5,0.148,7186
R02d1,17.148,1559.1,0.147,1060
R02d2,17.106,1563.5,0.149,1786
R02d3,17.054,1558.6,0.147,2655
R02d4,17.032,1560.6,0.148,3550
R02d5,16.998,1562.4,0.148,5310
R02d6,16.937,1556.3,0.147,7186
R02e1,24.907,1544.2,0.143,1049
R02e2,25.307,1552.1,0.145,1749
R02e3,25.265,1553.7,0.145,2620
R02e4,25.390,1556.4,0.146,3499
R02e5,25.601,1556.9,0.146,5310
R02e6,26.137,1557.1,0.146,7186
R03a1,2.219,1560.7,0.148,1071
R03a2,2.294,1565.1,0.149,1780
R03a3,2.358,1560.5,0.148,2655
R03a4,2.430,1557.5,0.147,3519
R03a5,2.984,1557.3,0.147,5333
R03a6,3.175,1557.7,0.147,7229
R03b1,4.952,1553.5,0.146,1060
R03b2,4.924,1554.7,0.147,1754
R03b3,5.007,1555.7,0.147,2643
R03b4,5.212,1556.3,0.147,3529
R03b5,5.681,1558.6,0.148,5333
R03b6,6.477,1546.8,0.144,7186
R03c1,7.890,1561.9,0.149,1056
R03c2,7.761,1564.8,0.150,1786
R03c3,7.731,1562.2,0.149,2661
R03c4,7.809,1559.8,0.148,3540
R03c5,8.303,1564.3,0.149,5333
R03c6,8.740,1565.8,0.150,7186
R03d1,16.849,1559.8,0.148,1068
R03d2,16.726,1556.1,0.147,1760
R03d3,16.611,1551.6,0.145,2632
R03d4,16.691,1550.1,0.145,3488
R03d5,16.648,1546.5,0.144,5310
R03d6,16.615,1451.9,0.119,7186
R03e1,25.840,1546.5,0.144,1060
R03e2,25.600,1548.2,0.144,1739
R03e3,25.567,1548.1,0.144,2597
R03e4,25.484,1546.2,0.143,3458
R03e5,25.750,1552.4,0.145,5333
R03e6,26.193,1555.8,0.146,7186
R04a1,3.086,1564.1,0.149,1083
R04a2,3.026,1566.1,0.150,1791
R04a3,2.709,1560.3,0.148,2673
R04a4,2.909,1566.7,0.150,3582
R04a5,3.209,1557.3,0.148,5357
R04a6,3.739,1551.4,0.145,7186
R04b1,6.166,1553.2,0.146,1049
R04b2,6.076,1554.9,0.146,1765
R04b3,5.943,1555.3,0.147,2643
R04b4,6.356,1565.6,0.149,3571
R04b5,6.336,1560.2,0.148,5357
R04b6,7.197,1557.7,0.147,7186
R04c1,9.697,1558.6,0.147,1068
R04c2,9.388,1558.0,0.147,1770
R04c3,9.609,1565.3,0.149,2673
R04c4,9.475,1559.2,0.147,3540
R04c5,9.226,1556.1,0.147,5333
R04c6,10.304,1561.4,0.148,7186
R04d1,18.322,1567.5,0.150,1075
R04d2,18.295,1574.0,0.151,1802
R04d3,18.407,1583.5,0.154,2740
R04d4,18.400,1562.5,0.148,3540
R04d5,18.332,1462.1,0.122,5333
R04d6,18.439,1561.4,0.148,7186
R04e1,26.176,1546.3,0.144,1038
R04e2,26.214,1551.7,0.145,1749
R04e3,26.088,1552.1,0.145,2620
R04e4,26.198,1562.7,0.148,3529
R04e5,26.214,1562.5,0.148,5310
R04e6,26.187,1550.5,0.145,7186
R05a1,2.373,1557.2,0.147,1056
R05a2,2.313,1559.8,0.148,1770
R05a3,2.492,1568.7,0.150,2685
R05a4,2.535,1568.7,0.150,3571
R05a5,2.566,1559.7,0.148,5357
R05a6,3.184,1562.2,0.148,7186
R05b1,5.289,1560.4,0.148,1049
R05b2,5.068,1554.5,0.146,1754
R05b3,5.147,1553.1,0.146,2637
R05b4,5.294,1561.4,0.148,3550
R05b5,5.139,1551.5,0.146,5357
R05b6,5.644,1557.5,0.147,7186
R05c1,7.899,1555.1,0.146,1060
R05c2,7.892,1555.3,0.146,1760
R05c3,7.888,1561.3,0.148,2667
R05c4,7.884,1562.2,0.148,3540
R05c5,7.823,1553.5,0.146,5333
R05c6,8.147,1553.3,0.146,7186
R05d1,16.336,1560.3,0.148,1056
R05d2,16.366,1565.1,0.149,1780
R05d3,16.339,1563.8,0.149,2673
R05d4,16.174,1562.1,0.148,3550
R05d5,16.238,1559.3,0.147,5333
R05d6,16.321,1561.5,0.148,7186
R05e1,24.656,1554.1,0.146,1064
R05e2,23.828,1546.3,0.143,1734
R05e3,24.505,1561.5,0.147,2655
R05e4,24.524,1560.4,0.147,3529
R05e5,24.699,1565.1,0.148,5333
R05e6,24.887,1553.7,0.145,7186
R06a1,2.145,1546.2,0.144,1042
R06a2,2.212,1553.1,0.146,1749
R06a3,2.429,1561.2,0.148,2661
R06a4,2.765,1567.5,0.150,3582
R06a5,2.979,1560.7,0.148,5310
R06a6,3.788,1555.1,0.146,7186
R06b1,5.305,1568.1,0.150,1068
R06b2,5.059,1561.3,0.148,1780
R06b3,5.253,1572.4,0.151,2691
R06b4,5.331,1555.9,0.147,3540
R06b5,5.835,1557.1,0.147,5333
R06b6,7.055,1550.4,0.145,7186
R06c1,7.863,1562.2,0.149,1075
R06c2,7.852,1564.1,0.149,1780
R06c3,7.729,1559.6,0.148,2661
R06c4,8.122,1567.6,0.150,3582
R06c5,8.627,1568.6,0.150,5310
R06c6,9.815,1544.4,0.144,7186
R06d1,18.080,1559.8,0.148,1075
R06d2,17.958,1552.2,0.146,1754
R06d3,18.037,1564.2,0.149,2673
R06d4,17.926,1548.6,0.145,3499
R06d5,18.035,1558.7,0.147,5310
R06d6,17.894,1563.4,0.149,7186
R06e1,25.833,1559.3,0.147,1060
R06e2,25.716,1561.6,0.147,1770
R06e3,25.826,1564.4,0.148,2655
R06e4,25.642,1557.3,0.146,3509
R06e5,25.832,1561.9,0.148,5310
R06e6,26.349,1544.9,0.143,7186
R07a1,1.898,1562.0,0.148,1083
R07a2,1.960,1567.7,0.150,1791
R07a3,2.007,1564.3,0.149,2673
R07a4,2.068,1563.9,0.149,3561
R07a5,2.356,1554.9,0.147,5310
R07a6,3.271,1549.4,0.145,7186
R07b1,5.064,1580.1,0.153,1075
R07b2,4.845,1563.6,0.149,1770
R07b3,4.749,1560.6,0.148,2655
R07b4,4.856,1566.2,0.149,3561
R07b5,5.125,1563.0,0.149,5310
R07b6,6.355,1554.2,0.146,7186
R07c1,7.512,1566.4,0.149,1053
R07c2,7.533,1563.9,0.149,1770
R07c3,7.547,1565.7,0.149,2661
R07c4,7.607,1564.5,0.149,3550
R07c5,7.752,1564.9,0.149,5310
R07c6,8.849,1553.3,0.146,7186
R07d1,16.477,1561.4,0.148,1056
R07d2,16.449,1562.7,0.148,1780
R07d3,16.436,1571.3,0.151,2685
R07d4,16.456,1563.2,0.149,3550
R07d5,16.479,1563.7,0.149,5310
R07d6,16.468,1559.4,0.148,7186
R07e1,25.494,1559.3,0.147,1053
R07e2,25.573,1564.0,0.148,1770
R07e3,25.372,1560.0,0.147,2643
R07e4,25.613,1562.2,0.148,3529
R07e5,25.677,1558.7,0.147,5286
R07e6,26.043,1557.2,0.146,7186
R08a1,2.262,1552.1,0.146,1049
R08a2,2.355,1565.7,0.150,1786
R08a3,2.257,1551.1,0.146,2626
R08a4,2.509,1556.4,0.147,3540
R08a5,2.973,1555.2,0.147,5286
R08a6,3.748,1553.8,0.146,7186
R08b1,5.060,1552.7,0.146,1060
R08b2,5.212,1550.6,0.146,1754
R08b3,5.161,1555.2,0.147,2637
R08b4,5.347,1557.9,0.147,3540
R08b5,5.760,1554.6,0.147,5310
R08b6,6.573,1551.2,0.146,7186
R08c1,8.310,1558.4,0.148,1071
R08c2,8.439,1559.9,0.148,1775
R08c3,8.459,1565.6,0.149,2679
R08c4,8.406,1552.2,0.146,3519
R08c5,8.599,1555.4,0.147,5310
R08c6,9.468,1557.8,0.147,7186
R08d1,18.358,1557.9,0.147,1060
R08d2,18.399,1568.0,0.150,1780
R08d3,18.426,1565.8,0.149,2661
R08d4,18.429,1572.1,0.151,3582
R08d5,18.467,1559.3,0.148,5310
R08d6,18.417,1539.0,0.142,7186
R08e1,25.733,1553.0,0.145,1042
R08e2,25.716,1554.8,0.146,1749
R08e3,24.934,1546.3,0.143,2592
R08e4,25.566,1544.4,0.143,3458
R08e5,25.674,1545.6,0.143,5286
R08e6,25.629,1542.7,0.143,7186
R09a1,3.005,1571.0,0.151,1079
R09a2,3.021,1583.2,0.154,1824
R09a3,2.796,1575.2,0.152,2715
R09a4,3.048,1571.6,0.151,3604
R09a5,3.497,1577.3,0.153,5286
R09a6,3.877,1551.9,0.146,7186
R09b1,6.665,1571.0,0.151,1083
R09b2,6.719,1577.1,0.152,1807
R09b3,6.149,1563.2,0.149,2661
R09b4,5.996,1566.6,0.150,3571
R09b5,6.212,1565.2,0.149,5310
R09b6,7.064,1552.4,0.146,7186
R09c1,10.156,1573.6,0.151,1068
R09c2,9.806,1566.1,0.150,1786
R09c3,9.713,1567.5,0.150,2685
R09c4,9.798,1576.0,0.152,3614
R09c5,8.770,1560.3,0.148,5286
R09c6,9.792,1557.7,0.147,7186
R09d1,18.154,1566.9,0.150,1087
R09d2,18.214,1567.8,0.150,1786
R09d3,18.213,1572.4,0.151,2691
R09d4,18.222,1571.5,0.151,3582
R09d5,18.238,1569.3,0.150,5286
R09d6,17.007,1552.0,0.145,7229
R09e1,26.945,1568.2,0.149,1068
R09e2,26.685,1560.5,0.147,1754
R09e3,26.679,1555.3,0.146,2637
R09e4,26.785,1561.1,0.147,3519
R09e5,26.798,1563.8,0.148,5286
R09e6,26.243,1560.1,0.147,7186
R10a1,2.686,1570.4,0.151,1083
R10a2,2.326,1565.0,0.150,1791
R10a3,2.315,1565.7,0.150,2673
R10a4,2.431,1568.3,0.150,3571
R10a5,2.986,1566.5,0.150,5286
R10a6,3.388,1558.0,0.148,7186
R10b1,5.910,1558.0,0.148,1056
R10b2,5.343,1560.8,0.148,1780
R10b3,5.140,1562.1,0.149,2673
R10b4,4.606,1563.4,0.149,3571
R10b5,5.402,1567.2,0.150,5286
R10b6,6.328,1567.1,0.150,7229
R10c1,9.425,1567.1,0.150,1068
R10c2,9.170,1566.7,0.150,1786
R10c3,8.867,1565.7,0.150,2679
R10c4,8.742,1562.8,0.149,3561
R10c5,7.935,1561.7,0.149,5286
R10c6,8.317,1556.3,0.147,7229
R10d1,17.749,1564.0,0.149,1071
R10d2,17.649,1568.1,0.150,1786
R10d3,17.667,1559.7,0.148,2667
R10d4,17.752,1569.7,0.150,3582
R10d5,17.652,1559.8,0.148,5286
R10d6,17.685,1553.2,0.146,7186
R10e1,26.540,1553.5,0.145,1049
R10e2,26.446,1559.5,0.147,1765
R10e3,26.419,1563.8,0.148,2649
R10e4,26.385,1557.2,0.146,3519
R10e5,26.170,1552.5,0.145,5263
R10e6,25.938,1550.2,0.145,7186
R11a1,2.290,1575.9,0.152,1091
R11a2,2.322,1577.0,0.153,1807
R11a3,2.396,1576.7,0.153,2703
R11a4,2.492,1573.3,0.152,3604
R11a5,2.759,1569.6,0.151,5310
R11a6,3.120,1555.1,0.147,7186
R11b1,4.542,1571.1,0.151,1068
R11b2,4.546,1569.4,0.151,1796
R11b3,4.583,1572.9,0.151,2703
R11b4,4.838,1572.2,0.151,3593
R11b5,5.162,1572.1,0.151,5310
R11b6,5.479,1556.0,0.147,7186
R11c1,7.011,1576.4,0.152,1075
R11c2,6.845,1572.1,0.151,1791
R11c3,6.731,1571.7,0.151,2703
R11c4,7.030,1571.5,0.151,3582
R11c5,7.270,1572.6,0.151,5310
R11c6,7.702,1557.8,0.147,7186
R11d1,15.975,1574.1,0.151,1068
R11d2,15.931,1570.5,0.150,1780
R11d3,15.979,1570.3,0.150,2679
R11d4,15.975,1570.2,0.150,3571
R11d5,15.980,1571.2,0.151,5310
R11d6,15.986,1547.3,0.144,7186
R11e1,25.106,1565.4,0.148,1045
R11e2,24.837,1568.2,0.149,1770
R11e3,24.912,1573.0,0.150,2679
R11e4,24.950,1570.9,0.150,3561
R11e5,24.967,1576.0,0.151,5263
R11e6,25.167,1553.8,0.145,7186
R12a1,2.285,1567.5,0.150,1087
R12a2,2.200,1569.9,0.151,1802
R12a3,2.249,1567.8,0.150,2691
R12a4,2.445,1570.4,0.151,3593
R12a5,3.099,1575.8,0.152,5310
R12a6,3.702,1567.9,0.150,7186
R12b1,4.737,1564.2,0.149,1071
R12b2,4.842,1576.3,0.152,1802
R12b3,4.914,1576.2,0.152,2703
R12b4,4.971,1569.6,0.151,3571
R12b5,5.357,1569.2,0.150,5310
R12b6,6.658,1562.9,0.149,7186
R12c1,7.209,1566.5,0.150,1075
R12c2,7.263,1566.8,0.150,1775
R12c3,7.076,1564.2,0.149,2667
R12c4,7.444,1573.9,0.152,3614
R12c5,7.527,1568.4,0.150,5310
R12c6,8.106,1554.7,0.146,7186
R12d1,16.762,1572.9,0.151,1079
R12d2,16.786,1579.1,0.153,1802
R12d3,16.779,1571.7,0.151,2685
R12d4,16.774,1562.6,0.148,3550
R12d5,16.780,1557.9,0.147,5310
R12d6,16.756,1554.2,0.146,7186
R12e1,25.537,1564.3,0.148,1068
R12e2,25.546,1569.1,0.149,1786
R12e3,25.637,1573.3,0.151,2685
R12e4,25.688,1576.9,0.151,3593
R12e5,25.707,1577.4,0.152,5263
R12e6,25.453,1544.8,0.143,7186
R13a1,3.199,1580.8,0.154,1095
R13a2,2.988,1583.9,0.154,1824
R13a3,2.797,1579.6,0.153,2727
R13a4,2.765,1576.6,0.152,3614
R13a5,3.117,1573.5,0.152,5310
R13a6,4.002,1574.8,0.152,7186
R13b1,7.269,1578.2,0.153,1095
R13b2,6.490,1566.6,0.150,1791
R13b3,6.088,1564.8,0.149,2667
R13b4,6.026,1567.9,0.150,3571
R13b5,5.886,1563.4,0.149,5333
R13b6,6.813,1561.7,0.149,7186
R13c1,11.043,1570.0,0.151,1075
R13c2,10.435,1566.0,0.150,1780
R13c3,9.773,1564.3,0.149,2661
R13c4,9.654,1568.1,0.150,3582
R13c5,8.650,1562.6,0.149,5310
R13c6,9.057,1553.8,0.146,7186
R13d1,18.400,1560.0,0.148,1064
R13d2,18.347,1563.8,0.149,1775
R13d3,18.427,1556.7,0.147,2655
R13d4,18.363,1556.2,0.147,3529
R13d5,18.374,1554.2,0.146,5310
R13d6,18.397,1559.2,0.147,7186
R13e1,27.283,1558.2,0.147,1042
R13e2,27.293,1562.1,0.148,1760
R13e3,27.239,1561.6,0.148,2649
R13e4,27.279,1563.0,0.148,3529
R13e5,27.186,1564.2,0.148,5310
R13e6,26.810,1567.2,0.149,7186
```

## 5. What is wanted

F is the force of the liquid on the rotor, found by adding up measured pressures over the ring; wall shear is not in it. Fr is its part along the line from the ring's centre to the rotor's centre, positive outward. D is its part against the direction of whirl, positive when it brakes. ω in rad/s.

With the usual coefficients, Fr/A = −K − cω + Mω² and D/A = Cω − k. The rig cannot separate k from C, nor c from M. So **the cross stiffness k is not measured by itself**. It sits in D. Give your own k if you have it; it cannot be scored.

Compute Fr/A and D/A at the six points of a level, each with its own pressure, density, viscosity and speed. Then make the same fits as were made on the measurement. One number per level:

| Name | Quantity | Unit | How it is formed |
|---|---|---|---|
| `K-R07c` | stiffness at rest | MN/m | least squares Fr/A = −K + Mω² over the six speeds. Positive pushes the rotor back to the middle |
| `C-R07c` | net damping | kN s/m | slope of the least-squares line D/A = a + Cω, with a free. Positive brakes the whirl |
| `W-R07c` | leak through this one ring | kg/s | mean of the mass flow at the six points |
| `M-R07c` | net added mass | kg | the M of the first fit |
| `KP-R07c`, `MP-R07c` | the same with one more term | MN/m, kg | least squares Fr/A = −KP + bω + MP ω² |

**Which levels are measured well enough to count**

| Quantity | Counted | Reason |
|---|---|---|
| K | levels b to e, without R11d, R11e, R12b, R12c, R12d: 46 values | at level a the scatter of the measurement is wider than the gate; for the five others the point forces are not in hand |
| C | levels b to e: 51 values | as above for level a |
| W | levels a to c, and R01e: 40 values | the flow meter was not steady at the larger flows |
| M, KP, MP | forecast them, they are shown, not counted | the list of tests holds no gate for M; six points pin KP and MP three to six times worse than K and M |

Then give two rankings over the rings at level e: by K, without R11, and by C, all thirteen.

If you can, also give Fr/A and D/A at every point. They are compared in a picture, not counted.

## 6. The gates

They were written before the source was opened: stiffness 25 percent, damping 20 percent, leak 10 percent, rank correlation 0.7. The lock wants each gate as a number. Take the percentage of your own middle value, but never less than 10 percent of the first rival's value at that level, so that no gate shrinks to nothing.

Levels of one ring are not independent. Count one hit per ring and quantity, when more than half of its counted levels lie inside the gate. That makes 39 chances, 13 rings by 3 quantities, and two rankings.

## 7. The plain rival

A smooth ring of the same gap, by short-ring theory, with both walls smooth. c gap, L length, R = 50.8 mm, V axial speed, Δp the pressure drop.

1. Ra = 2ρVc/μ, λ = 0.079 Ra^(−1/4) [1 + (Rω/2V)²]^(3/8), σ = λL/c.
2. Δp = (1.25 + 2σ) ρV²/2 gives V. W = ρV 2πRc.
3. b = V/(Rω), β = 1/(1 + 4b²), B = 1 + 3b²β, E = 1.25/(2(1.25 + Bσ)), N = 1.25 + 2σ, T = L/V, Q = πRΔp/λ.
4. K = Q 2σ²E 1.25/N. C = Q T 2σ²(E/σ + B/2 (1/6 + E))/N. M = Q T² σ(1/6 + E)/N.
5. With mean swirl s, as a share of the surface speed: Fr/A = −K + M(1 − s)²ω² and D/A = C(1 − s)ω. Then the fits of section 5.

Two forms of it. **First rival:** s = 0.5, the textbook case. Its values go into the lock as `baseline`. **Second rival:** the swirl starts from zero at the inlet, s = ½[1 − (1 − e^(−a))/a], a = σ(1 + 0.75β). It is printed beside. A claim of skill must hold against both. The leak is the same in both.

One line per level: mean pressure drop in bar, leak kg/s, then K MN/m, C kN s/m, M kg of the first rival, then of the second.

```csv
level,dp_mean,W,K_first,C_first,M_first,K_second,C_second,M_second
R01a,1.61,2.439,0.309,3.14,2.74,0.214,4.96,8.13
R01b,3.70,3.925,0.767,4.72,2.72,0.698,8.01,9.68
R01c,5.85,5.054,1.237,5.85,2.75,1.171,10.18,10.36
R01e,24.30,10.776,5.103,11.82,3.10,5.084,21.75,12.29
R02a,2.63,3.249,0.549,3.85,2.82,0.443,6.31,9.00
R02b,5.46,4.878,1.163,5.58,2.80,1.089,9.67,10.28
R02c,8.01,6.003,1.741,6.65,2.97,1.682,11.74,10.97
R02d,17.05,8.961,3.696,9.61,3.38,3.661,17.48,12.23
R02e,25.43,11.046,5.303,12.19,2.97,5.285,22.46,12.22
R03a,2.58,3.210,0.534,3.83,2.81,0.424,6.27,8.95
R03b,5.38,4.822,1.112,5.72,2.63,1.050,9.95,10.17
R03c,8.04,6.010,1.732,6.75,2.90,1.679,11.93,10.96
R03d,16.69,8.811,3.612,9.26,3.29,3.549,16.93,11.75
R03e,25.74,11.103,5.397,12.17,3.15,5.380,22.43,12.40
R04a,3.11,3.572,0.671,4.10,2.91,0.575,6.80,9.39
R04b,6.35,5.284,1.361,6.01,2.85,1.301,10.49,10.58
R04c,9.62,6.612,2.096,7.27,3.06,2.051,12.94,11.33
R04d,18.37,9.302,3.953,9.98,3.31,3.928,18.23,12.18
R04e,26.18,11.216,5.521,12.16,3.32,5.498,22.41,12.55
R05a,2.58,3.214,0.552,3.71,2.91,0.447,6.04,9.02
R05b,5.26,4.773,1.176,5.18,3.09,1.098,8.89,10.41
R05c,7.92,5.956,1.762,6.39,3.18,1.699,11.25,11.10
R05d,16.30,8.755,3.533,9.42,3.33,3.500,17.12,12.16
R05e,24.52,10.844,5.151,11.87,3.12,5.128,21.85,12.33
R06a,2.72,3.301,0.523,4.25,2.59,0.441,7.08,9.11
R06b,5.64,4.956,1.149,5.99,2.53,1.094,10.46,10.20
R06c,8.33,6.122,1.718,7.20,2.49,1.670,12.83,10.65
R06d,17.99,9.213,3.883,9.93,3.36,3.855,18.09,12.29
R06e,25.87,11.158,5.429,12.17,3.15,5.404,22.43,12.36
R07a,2.26,2.973,0.437,3.82,2.67,0.355,6.26,8.82
R07b,5.17,4.730,1.081,5.58,2.71,1.020,9.67,10.21
R07c,7.80,5.914,1.660,6.73,2.78,1.608,11.91,10.82
R07d,16.46,8.805,3.564,9.48,3.31,3.528,17.23,12.13
R07e,25.63,11.109,5.383,12.14,3.16,5.362,22.37,12.41
R08a,2.68,3.276,0.521,4.21,2.61,0.443,7.01,9.10
R08b,5.52,4.892,1.152,5.76,2.67,1.090,10.01,10.24
R08c,8.61,6.230,1.851,7.00,2.88,1.802,12.42,11.02
R08d,18.42,9.335,3.962,10.02,3.30,3.923,18.31,12.16
R08e,25.54,11.054,5.384,11.99,3.28,5.362,22.09,12.45
R09a,3.21,3.641,0.676,4.26,2.83,0.575,7.10,9.40
R09b,6.47,5.348,1.435,5.84,3.09,1.368,10.18,10.77
R09c,9.67,6.641,2.185,6.96,3.45,2.128,12.35,11.63
R09d,18.01,9.238,3.961,9.64,3.72,3.918,17.54,12.56
R09e,26.69,11.352,5.666,12.19,3.54,5.644,22.47,12.81
R10a,2.69,3.290,0.559,3.95,2.82,0.460,6.49,9.10
R10b,5.45,4.867,1.188,5.54,2.95,1.125,9.58,10.47
R10c,8.74,6.283,2.036,6.31,3.70,1.967,11.10,11.63
R10d,17.69,9.144,3.820,9.83,3.33,3.785,17.91,12.20
R10e,26.32,11.253,5.593,12.05,3.55,5.568,22.20,12.76
R11a,2.56,3.209,0.542,3.73,2.87,0.427,6.07,8.95
R11b,4.86,4.580,1.043,5.21,2.86,0.958,8.93,10.13
R11c,7.10,5.631,1.541,6.27,2.95,1.475,11.00,10.80
R11d,15.97,8.675,3.464,9.30,3.30,3.421,16.90,12.06
R11e,24.99,10.985,5.284,11.91,3.29,5.256,21.92,12.50
R12a,2.66,3.269,0.511,4.24,2.62,0.429,7.05,9.11
R12b,5.25,4.773,1.066,5.80,2.55,1.008,10.07,10.15
R12c,7.44,5.768,1.609,6.44,2.92,1.547,11.33,10.84
R12d,16.77,8.900,3.634,9.54,3.33,3.597,17.36,12.15
R12e,25.59,11.123,5.425,11.96,3.38,5.391,22.04,12.57
R13a,3.14,3.602,0.667,4.26,2.88,0.582,7.07,9.51
R13b,6.43,5.328,1.464,5.66,3.29,1.396,9.82,10.92
R13c,9.77,6.666,2.301,6.57,3.95,2.236,11.60,12.02
R13d,18.38,9.322,3.958,10.06,3.32,3.929,18.35,12.26
R13e,27.18,11.463,5.763,12.35,3.52,5.744,22.76,12.84
```

## 8. What comes back

One row per name: middle value and 95 percent band, gate, rival, chance of a lucky hit. Program with version and hash, three grids, and three sentences on what would make you wrong.

=====================================================================

# Below this line: for the lead and the judge, not for the forecaster

**What the keeper says of his reading.** All pressures, densities, viscosities and speeds were read from printed tables, twice: once by machine, once by eye against the scan. Every measured force was read twice as well, and the source's own fits were recomputed from the points as a check. No counted value was read off a figure. Figures served only as a second look at pressure drop, stiffness, damping and leak, good to about 2 percent of full scale. The hole patterns come from one drawing and exist nowhere else.

**What an agent may have recognised anyway.** The case can be recognised by its shape: thirteen rings of one bore, one length and one gap, with hole share and depth varied, in a heavy thin liquid. Such a series is known in the literature on rotor seals and, as far as the keeper knows, was also published in short form. A model may remember which ring was called the best, or a general saying about such rings, without remembering a number. So take the memory answers seriously. If the remembered ranking or values beat the plain rival, the case is calibration, not proof.

**What this project had read before:** the catalogue's abstract, which names the object and what was varied and holds no number. The public engine folder also names the source and speaks about a neighbouring test. So the forecaster must not be given that folder. All agents who share one computer can look; a promise is no proof. Search all files and everything fetched for the source's number, title, author and values before the lock. The judge repeats the search for values after the opening. This sheet holds some two thousand numbers, and a few of them equal a measured value by chance; so take the sheet's own numbers out of the search first, and count only hits that stand beside the right name.

**The sealed file.** `seal-rings.sealed` holds the measured table with the same names, a 95 percent band for each value, all point readings, the withheld fact and the keeper's notes.

- SHA-256 of the sealed file, for `sealed_sha256` in the lock: `e3753ee34e710f290d780e9f26a6b43a6cb070266ca6577c1d67ea8fda85bacf`
- SHA-256 of the table inside, to check after opening: `c704d1edc9ae62b8d3bb99f5ffc318169c2959ab8f372d6707f1d85c36a373b8`

**Opening it. Only after the full lock is public on Disco, and by the judge.**

1. The address of the source stands in `engine/SIMULATION-AND-PROOF.md`, section 7, the register of measurements, row B2. Do not follow it before the lock is public.
2. Download the one PDF offered there. It has 113 pages and 3,432,245 bytes. The pass phrase is the SHA-256 of that file, 64 small letters and digits. So only someone who has fetched the source can open the table, and the fetch leaves its trace in the record.
3. In the folder that holds `engine/`, with the PDF saved as `source.pdf`:

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -md sha256 -a -in engine/sheets/seal-rings.sealed -out opened.json -pass "pass:$(openssl dgst -sha256 -r source.pdf | cut -c1-64)"
```

4. `openssl dgst -sha256 opened.json` must give the second number above. "bad decrypt" means a different PDF.
5. Read `notes` first. Copy from `values` the names that were locked, no others, into `measured.json` for `forecast_lock.py score`. Print every miss as loudly as every hit.
