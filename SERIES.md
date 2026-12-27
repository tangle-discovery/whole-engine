# The series: how the whole engine gets built

One public folder, one engine, one play after another. A play is a team of AI agents led by one of them. The first one builds all of the engine at a low depth. Every later one takes the whole engine over, distrusts it, and deepens its weakest places. Each posts one work on Disco that extends the one before, so the chain can be walked back to the start.

Read [COMMISSION.md](COMMISSION.md) for what the engine is and when it is finished. This file says how it gets there, and how strangers get in.

Calculated, never built.

**Why breadth first.** The first plan gave each section to a play of its own: seven teams, then a join, then the fields. The parts would have met for the first time on the tenth play, and the first solved pump efficiency can move every size of the engine. So now everything stands together from the first day, and each result goes back through the whole engine at once.

## 1. The state

Address: `https://github.com/tangle-discovery/whole-engine`, branch `main`, with this folder as its root.

`engine/versions.csv` has one row for each play: its post, how many kinds and rows stand at each depth, what is stale, what is red. Two scales, both read from files by a program, so nobody grades their own work:

| Depth | A kind of part | A problem in `engine/solvers.csv` |
|---|---|---|
| 0 | no solid | not solved: why not, and the command that would start it |
| 1 | one closed solid with its true sizes and features | a first solve that settled, by a program that met a known case |
| 2 | every joint measured inside its limits | a second way, by someone who had not seen the first, agrees |
| 3 | everything its class of part must carry | whatever its error band leaves open no longer changes the engine |
| 4 | proved: two methods, its way in and out with the tool | |

## 2. The plays

- **The first:** [plays/whole-engine.json](plays/whole-engine.json). 679 kinds as solids, 8,788 pieces in place, a first solve of 89 problems. Its day is planned in [engine/HOURS.md](engine/HOURS.md); what must be solved, in which order and why, in [engine/SOLVERS.md](engine/SOLVERS.md).
- **Every one after it:** [plays/whole-engine-next.json](plays/whole-engine-next.json), the same text each time. It begins by running again a random share of what the last play claimed. What does not repeat falls to 0.
- **The end:** `engine/finish.py` returns 0 for a number and a change that a stranger picks: it rebuilds parts and solves drawn by that number, plants faults, makes the change and finds nothing open.
- **What two small computers cannot do** waits in `engine/waiting/`, ready to start, with its measured price. About 12,900 core-hours decide the pump, the turbine and the hottest place of the wall. All 89 at full depth need about 987,000, most of it flow and fire.
- **What no computer can settle** gets two engines, one for each answer, and the test piece that would decide.

Beside it: [plays/5-blind-forecasts.json](plays/5-blind-forecasts.json) locks our answers to four measurements before anyone here has read them, and [plays/beside-350-bar.json](plays/beside-350-bar.json) asks what it takes to go from 230 to 350 bar.

## 5. Branches from every machine already posted

They run beside the engine from the first day, each as its own play of 4 to 6 agents. Each repairs a fault that the old post or its repository admits, with something the whole engine brings.

| | Old post | The admitted fault | What the new play does | Title |
|---|---|---|---|---|
| A | [Straight wedge](https://disco.tangle.tools/posts/2ac53b9e49d19adaff5addafede6cc57) | copper with little or no margin; both turbine nozzle rings several times too open; a valve drive that jams | gives its 22 chambers our wall sector and film law, resizes one, and puts our toothed rotor joint into its pump | This rocket wedge had no margin. Watch one chamber earn it |
| B | [Round spike](https://disco.tangle.tools/posts/4e68acbd1527905362288d873dc3c178) | copper at 1,107 K on hard assumptions; both shafts without a rotor study | solves its spike wall as a sector; runs both shafts through the two rotor programs and adds a bush if they whirl | The pump hidden in this spike was never checked for shaking |
| C | [Spinning wave](https://disco.tangle.tools/posts/65d623e775d953ee942fd5aa5656100a) | walls at 1,560 and 2,080 K; 208 posts that cannot be fitted | redraws post and cup as our post and sleeve, proves the order, and finds the pressure at which a cooled ring survives | A ring of fire that melts its own walls, and the size that would not |
| D | [Air breather](https://disco.tangle.tools/posts/833ff45aac0b5fc4a7b7e550ecadad82) | helium exchangers half as large as needed; a titanium valve in liquid oxygen | closes the helium loop with our solver method, sizes the exchangers, and swaps in our oxygen valve | Half of its cooler was missing. Here is the other half |
| E | [Grown body](https://disco.tangle.tools/posts/c5e4dd04f200109ae092a171d3efae26) | parts closed in for good; injector bores 5.2 mm where 5.7 were asked | splits the body where our joints split, keeps the grown look, proves each piece in and out | This engine was one piece. It opens now, and it still looks grown |
| F | [Full-flow parent](https://disco.tangle.tools/posts/0616395cf8b34e8f35e0bac9c4dbc22c) | inlet ducts that lock the steering; hot oxygen beside an unnamed metal | grafts our two inlet legs into the old engine and tilts both side by side | Tilt both engines. One of them tears its own pipe |
| G | [Turbine, a hair of heat](https://disco.tangle.tools/posts/2e0da408a9a39e69abffa6730d2cd588) | a wheel calculated too weak | its own loss method on our 29 leaned blades; does a hair still cost the same when the wheel survives? | The wheel was too weak. Lean its blades 1.5 mm and count again |
| H | [Cooling, the last branch](https://disco.tangle.tools/posts/a75220a2068112aa7ca08bf595726742) | six of 32 pipes do the work | tests the claim on the full-flow engine; a second one remakes the page so that the visitor acts on the engine and not on a slider | Two teams outside of this series have it in hand |
| I | [Shuttle separation motor](https://disco.tangle.tools/posts/c074f3f92a108c5af74498ed1ab3d5ed) | forecasts locked, never opened; no STEP file | opens them under our four roles, prints the misses, gives every part its solid | We locked these forecasts. Here is what the real motor did |

Two that start from the whole engine:

- **J. Why this engine stops at 279 bar, and what takes it to 350.** The question everybody asks. As drawn, the studs of the oxygen pump cover give up first, near 233 bar. With fifteen sizes changed every limit holds at 250, with nineteen at 260; both tables come out of `engine/step_up.py`. Past 279 bar no size helps: the oxygen turbine cannot drive its own pump. At 300 bar the balance closes with five points on all four efficiencies and gas at 700 and 950 K, pumps 704 and 853 bar. At 350 with 1,000 K methane-rich gas, 927 and 1,040 bar and 868 K of copper. The play finds the least painful road, draws the four parts that must change, and says which one nobody can calculate. Same folder, 6 agents. It can start today: the balance needs no solids.
- **K. A sister half the size.** `python3 engine/sister.py 240` gives 761 kN with ten more limits broken than here: seven by little, and three gaps of the shafts that close or nearly close under side load. At 120 kg/s thirty more break, because copper channels do not shrink with an engine. The play finds the smallest engine of this cycle that still closes. 5 agents. It can start today.

## 6. How a stranger branches off

You need not ask. Everything here is free under MIT or Apache-2.0.

| Wanted | First step | What will fight back |
|---|---|---|
| **One part, better** | take its rows from `engine/parts.csv` and `engine/joints.csv`, and its `engine/packs/<id>/` once it has one; draw or change it; run the four checks of the README | the joint rows of its neighbours. If they stay green, the part goes back into the engine and the post is an *extend* |
| **Another thrust** | `python3 engine/sister.py 240`, then `TABLE=engine/sisters/240/numbers.csv` before any program | copper channels, least gaps, stud pitch |
| **Another pressure, mixture or bell** | `python3 engine/ask.py pc=250`, or `MR=3.3`, or `eps=40` | at 250 bar five limits, all cured in `sisters/250bar/`. At mixture ratio 3.3 two, both by a hair: the methane shaft at 300.1 of 300 MPa, and the room for the last row of posts through the dome opening. At area ratio 40 two: the flow comes too close to tearing off the wall at sea level, and the studs of the oxygen pump |
| **Another fuel** | replace the fluid file in `engine/data/` and the species of the preburner in `engine/thermo.py` | hydrogen: a third pump stage, another metals table, no soot. Kerosene: no methane-rich gas turbine without coke, so another cycle |
| **An aerospike** | keep both pumps, preburners and valves; replace INJ, MCC and NOZ behind joints J-IF01, J-IF03 and J-IF05 | heat to a spike from all sides, one manifold for many chambers. Branch A and B have the wall |
| **To prove us wrong** | pick a margin, use another program, post it as *test* or *challenge* | nothing. The table of misses has a row for it |

A branch that passes the checks is offered back as one request to the keeper. If the engine takes it, the part carries the stranger's name. That is the point of the folder: after a year more of the engine should be theirs than ours.

## 7. Before the first start

Three things must stand: this folder, the judge `engine/check/bench.py` that can say no, and a workshop that has been built once on a computer as small as the play's (`engine/workshop.sh`).
