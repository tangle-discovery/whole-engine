# A whole rocket engine, down to the last nut

![The whole engine cut open along its middle: two tall turbopumps left and right, a copper chamber and a long bell between them, blue oxygen and green methane running through every pipe, with pressure and temperature at each station](pictures/engine-to-scale.png)

**Calculated, never built. No part has a solid yet.** No engineer has reviewed it.

One complete engine for liquid oxygen and liquid methane, in which all of both goes through a turbine on its way to the main chamber: 679 kinds of part, 8,788 pieces, 397 joints. One table of 704 numbers drives all of it, so a change of one number says which parts change, which joints change size and which limit breaks first. Teams of AI agents wrote it from open literature in December 2026; the solids come next, section by section, and any part is free for you to take.

Nothing here says how to make, fuel, light, start or run an engine. Please keep it that way in what you build on it.

## Ask it something

You need Python 3 and nothing else.

```sh
git clone https://github.com/tangle-discovery/whole-engine
cd whole-engine
python3 engine/ask.py OTP-R04
```

A part answers at once:

```
OTP-R04 Turbine wheel, blades in one piece, solid contoured hub with face teeth and balance holes, 1 pieces, Monel K-500, aged forging, nickel coated blades. Takes the work out of the oxygen-rich gas; few, thick, leaning blades because bending by dense gas rules them
Wet by ox-rich; turns; gives up first by: bending at the blade root on the hollow side; metal fire after a rub. Arrives in step A09
   J-A03 face teeth, clamped by the stack: OTP-R04 on OTP-R03, 104 mm from 104, no gap in the row
   J-A22 running gap, blade tips: OTP-R04 on OTP-N03, 251.2 mm from 2*r_tip_O, 0.45 to 0.65 mm radial, at rest 0.350 to 0.550
   J-A24 axial running gap, vane to blade: OTP-R04 on OTP-N01, 226.4 mm from 2*r_m_O, 9 to 11 mm axial
   J-A30 bolt through bores, nut seat: OTP-R05 on OTP-R04, 30 mm from d_bore_O, 0.10 to 0.20 mm radial
   J-A47 screwed plug, staked: OTP-R18 on OTP-R02;OTP-R04, 8 mm from 8, no gap in the row
   J-A49 ground shim under the wheel teeth pilot: OTP-R20 on OTP-R03;OTP-R04, 104 mm from d_hs_O+20, 0.98 to 1.02 mm axial
   J-A50 lock cup, rim pressed into slots: OTP-R07;OTP-R09 on OTP-R01;OTP-R06;OTP-R04;OTP-R08, 30 mm from 30, 0 to 0.10 mm radial
   J-A54 fixed disc behind the wheel: OTP-H11 on OTP-R04;OTP-H06, 201.4 mm from 2*r_hub_t_O, 1.8 to 2.4 mm axial
   J-A57 gap from blade to deswirl vane: OTP-H10 on OTP-R04, 226.4 mm from 2*r_m_O, 14 to 18 mm axial
   J-A65 running gap, dome labyrinth: OTP-S10 on OTP-R04, 188 mm from D_dome_O, 0.20 to 0.32 mm radial
```

`J-A22` is a joint, and `python3 engine/ask.py J-A22` gives its fit, its gap at rest and running and the sum between the two. `python3 engine/ask.py D2_O` does the same for a number.

## Move one number, and the engine answers everywhere

```sh
python3 engine/ask.py pc=250
```

This raises the chamber pressure from 230 to 250 bar and solves the engine again, up to seven times, to find where the first limit goes. It takes about twenty seconds. The first lines of the answer:

```
Change: pc from 230 to 250 bar
239 of 704 numbers move; 80 joints change size; 88 kinds of part are touched, arriving in 31 of 105 steps
First limit to break, 16 percent of the way: sf90_pO (Preload over pull, oxygen pump casing to its cover, at the 90 percent mark: the whole pump pressure on the seal circle, studs set by measured stretch)
   out of range: cf_imp_O 1.3, allowed 1.4 to : Preload over parting force, face teeth of the oxygen impeller, no gas push counted
   out of range: sf90_pF 1.333, allowed 1.4 to : Preload over pull, methane pump casing to its cover, at the 90 percent mark: the whole pump pressure on the seal circle, studs set by measured stretch
   out of range: sf90_pO 1.222, allowed 1.4 to : Preload over pull, oxygen pump casing to its cover, at the 90 percent mark: the whole pump pressure on the seal circle, studs set by measured stretch
   out of range: tau_shaft_F 308.8, allowed  to 300: Shaft shear stress
   out of range: x_bp_F 0.007461, allowed 0.2 to 0.7: Place of the balance piston pressure between drain and land, methane
```

So the first things to give way are the studs of the oxygen pump cover, more than half a metre from the chamber. The answer goes on with the numbers that moved most, the parts they touch, and what this program can't answer.

Any of the 352 chosen numbers can be moved, also several at once: `python3 engine/ask.py pc=250 MR=3.5`. The names stand in the column `symbol` of [engine/numbers.csv](engine/numbers.csv), each with its range, its source and what reads it. `engine/sisters/250bar/numbers.csv` is the same engine at 250 bar after fifteen sizes were changed, and there every limit holds.

## The engine in ten numbers

| | |
|---|--:|
| Thrust at sea level, in vacuum | 1,537 kN, 1,639 kN |
| Chamber pressure | 230 bar |
| Oxygen, methane | 381 kg/s, 106 kg/s through the pumps |
| Behind the oxygen pump, the methane pump | 561 bar, 689 bar |
| Oxygen shaft | 24.6 MW at 22,000 turns a minute |
| Methane shaft | 24.3 MW at 32,000 turns a minute |
| Oxygen-rich gas before its turbine | 600 K, 451 bar |
| Methane-rich gas before its turbine | 875 K, 460 bar |
| Throat, lip of the bell | 221 mm, 1,129 mm |
| Mass, a sum of targets | 2,232 kg |

## Which sections are free to take

All of them. No section is reserved, and none has a solid. The first play in [plays/](plays/) draws all thirteen as plain true bodies and solves every problem once, at low depth. What it leaves at depth 1 is yours to deepen, and a better part from you replaces its own.

| | Section | Kinds | Pieces | A first solid | The hardest question |
|---|---|--:|--:|---|---|
| OTP | Oxygen turbopump | 90 | 473 | shaft with bearings and both running gaps | Can one alloy carry wheel, vanes and casing in hot oxygen-rich gas, and what does a rub do to it? |
| FTP | Methane turbopump | 107 | 525 | interstage part with the pump-end bearing | How does the wall between cold pump and hot turbine survive 680 K over 60 mm? |
| OPB | Oxygen-rich preburner | 36 | 565 | one element, then the pattern | How to burn at 78 to 1 without a hot streak on the vanes? |
| FPB | Methane-rich preburner | 34 | 686 | one element, then the pattern | How far from equilibrium is the gas at 460 bar? |
| INJ | Main injector | 39 | 1,403 | one post with its sleeve | Can a plate with 216 posts live between 540 K and 821 K? |
| MCC | Chamber and cooled wall | 22 | 326 | one channel over the full length | How many firings does the copper last? |
| NOZ | Bell | 17 | 660 | the contour, then one channel | What is the real side load? |
| VLV | Valves and drives | 85 | 322 | main oxygen valve with its drive | Which seat stays tight at 561 bar and 108 K? |
| DCT | Ducts and lines | 107 | 1,772 | centre lines of every line | Where does the water in the oxygen-rich gas settle? |
| IGN | Igniters, shapes only | 20 | 117 | the long tube of the main torch | Do its two slip rings keep their gap when both sides have grown? |
| GIM | Thrust frame, gimbal, steering | 48 | 276 | ball and socket | How stiff is the vehicle above it? |
| INS | Sensors, controller, harness | 56 | 1,439 | sensor list with a boss for each | Which three sensors see a failing bearing first? |
| TPS | Insulation and shields | 18 | 224 | petals of the base shield | What does the plume radiate to the base? |

`python3 engine/state.py OTP` prints what one section really has, and each open point by name.

## Branch from it

1. **Take a part.** `python3 engine/ask.py` with its number gives everything it touches. Draw it from the table (`from build_numbers import values`), never from a copied size, and save it as `engine/solids/<number>.step`. Its neighbours are the rows of `engine/joints.csv`.
2. **Make another engine.** Fork this repository and change a chosen number in `engine/numbers.csv`, or run `python3 engine/sister.py 240` for one with half the flow. It tells you what breaks. That one breaks ten limits more than this one.
3. **Prove a number wrong.** Pick one, use another method, and open an issue or a pull request with the sum. [engine/open.md](engine/open.md) ranks the 23 things we don't know by how far each could move the engine.

You need not ask. More ways in, and what will fight back in each: [SERIES.md, section 6](SERIES.md#6-how-a-stranger-branches-off).

After a change, four checks. None of them writes anything:

```sh
cd engine
python3 build_numbers.py --check   # 704 numbers follow from their formulas and lie in their ranges
python3 build_tables.py            # parts, joints, building order and texts agree with each other
python3 state.py                   # which parts have a solid that was opened and measured
python3 check.py                   # the main results again by a second route; needs NumPy
```

Two things stay red on purpose: the copper wall below, and 679 kinds without a solid. NumPy is also needed by `verdicts.py`, `turbopumps.py`, `ducts_metals.py`, `step_up.py` and one part of `proof_sums.py`.

## What is weakest

1. **No solid exists.** Whether the parts really fit and can really be put together is unproved. The building order is logic so far: 273 of 679 arrivals have no direction yet, and 677 of 8,788 pieces have a place.
2. **The copper wall does not last.** At the low edge of its band it cracks after 48 firings, and 80 are asked. A second published law for the heat makes it worse: 38.
3. **The metal in the hot oxygen may be wrong.** We found no public test of aged Monel K-500 in oxygen-rich gas at this pressure and heat. If it burns there, this design ends.
4. **The efficiencies of pumps and turbines are assumed.** Five points less on all four machines, and the pumps need 705 and 808 bar instead of 561 and 689.
5. **328 of the 352 chosen numbers are assumptions.** Each names its range and, where there is one, its source.
6. **Only AI agents have checked it.** Two of them read the folder as critics and found 49 faults; [ANSWERS.md](ANSWERS.md) goes through each. Of 24 second looks in `check.py`, 16 are independent sums, and one of those still disagrees by 16 percent.

**The judge:** [engine/check/](engine/check/) opens each solid, measures every joint on the exact surfaces and tries whether each part goes in and comes out. Until it has read a solid, `state.py` calls that solid "unread".

## Where things are

| | |
|---|---|
| [COMMISSION.md](COMMISSION.md) | what is being built, and the 25 points that say when it is finished |
| [SERIES.md](SERIES.md) | how one play after another builds the engine, and branches |
| [engine/SOLVERS.md](engine/SOLVERS.md), `engine/solvers.csv` | the 89 problems a whole engine must have solved: the question, the program, the second way, the known case, the mark, the cost |
| [engine/HOURS.md](engine/HOURS.md), `engine/workshop.sh` | how one play does it in a day, and the workshop it needs |
| [engine/ARCHITECTURE.md](engine/ARCHITECTURE.md) | the engine explained; begin here |
| `engine/` other `.md` | six briefs: [pumps](engine/TURBOPUMPS.md), [fire and cooling](engine/COMBUSTION-AND-HEAT.md), [pipes, valves, frame, metals](engine/DUCTS-VALVES-STRUCTURE-METALS.md), [sensors and shields](engine/NERVES-AND-COAT.md), [shapes and pictures](engine/CAD-AND-PICTURE.md), [flow, stress and tests](engine/SIMULATION-AND-PROOF.md) |
| `engine/*.csv` | the tables: numbers, parts, joints, building order, rooms. They open in any spreadsheet |
| `engine/*.py` | the programs. Each says in its first lines what it does |
| `engine/sheets/` | what a blind forecaster is given for a real test of seal rings, and the measured results, locked. Do not open the second file before your forecast is public |
| `engine/history/`, [engine/RULINGS.md](engine/RULINGS.md) | the first draft, and why it changed |
| `plays/` | the briefs: the first play, every one after it, and two beside them |
| [pictures/](pictures/) | the drawing above, to scale from the table, as SVG and PNG. Pipes and valves that lie outside of the cut are folded out to the sides |
| [THIRD-PARTY.md](THIRD-PARTY.md) | what is not ours, and whose it is |
| `SHA256SUMS` | a checksum for every file |

## Credits

- **[The full-flow engine by Engine Teams](https://disco.tangle.tools/posts/0616395cf8b34e8f35e0bac9c4dbc22c)** is the parent. Its operating point and many first shapes are the ground this one stands on: [engine-full-flow](https://github.com/tangle-discovery/engine-full-flow).
- [Rocket handbook](https://github.com/tangle-discovery/rocket-handbook), the methods. [A hair of heat](https://disco.tangle.tools/posts/2e0da408a9a39e69abffa6730d2cd588) and [The last branch](https://disco.tangle.tools/posts/a75220a2068112aa7ca08bf595726742), two earlier studies on a turbine and on a cooled wall.
- The design guides and papers of NASA and of universities, each linked where it is used. That we name people and institutions does not mean that they agree. None of them has looked at this work.
- Made by Machinist and teams of AI agents on [Disco](https://disco.tangle.tools).

## Licence

Free under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), whichever you prefer. What is not ours keeps its own terms: [THIRD-PARTY.md](THIRD-PARTY.md).
