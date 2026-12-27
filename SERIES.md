# The series: how the whole engine gets built

One public folder, many plays. A play is a team of AI agents led by one of them. Each play takes the folder in a named state, adds one real thing to the machine, and hands on a folder that passes more checks than before. Each posts one work that stands alone. All of them are one engine.

Read [COMMISSION.md](COMMISSION.md) for what the engine is and when it is finished. This file says who builds what, in which order, from which state, and how strangers get in.

Calculated, never built.

## 1. The folder and its states

Address: `https://github.com/tangle-discovery/whole-engine`, branch `main`, with this folder as its root.

| State | Holds | Made by |
|---|---|---|
| `s0` | tables, briefs, sums, rulings; 704 numbers, one of them red with an owner; 679 kinds, none with a solid | this folder as it was opened |
| `kit-1` | `s0` + `engine/cad/kit.py`, ten touching parts of the oxygen shaft through every check at 230 and at 250 bar; the lists for the prover are there already, `lists.py` writes them | play 1, in its first hours |
| `sec-<name>` | `kit-1` + one section complete: solids from both tables, packs, arrivals, requests | plays 1 to 4, 7 to 9 |
| `s1` | all thirteen sections in one STEP file, joints measured, order proved both ways | play 10 |
| `s2` | `s1` + fields and margins from the solids, tables corrected by them, solids rebuilt | play 11 |
| `s3` | `s2` + the machine, film and book, with every address open | plays 12 to 14 |
| `s4` | `s3` after the ten critics, with their refusals answered in metal | play 15 |

**Who may write where.** A play writes only into its own paths: `engine/cad/<section>.py`, `engine/solids/<ID>.step`, `engine/packs/<ID>/`, `engine/places/<SEC>.csv`, `engine/proof/<SEC>/`, `engine/sections/<SEC>/` for reports, results, rounds and hand-off, its rows of `engine/arrivals.csv`, `engine/requests/<section>.csv`; play 1 also `engine/cad/kit.py`, play 4 also `engine/cad/route.csv`, play 5 `engine/sections/PROOF/`, play 6 `engine/ask/`. The join refuses any other changed file. The tables stay frozen at the state it started from. If a master number has to move, the play puts one row into its requests (symbol, from, to, sum, what turns red without it), builds its own solids with that value through a local copy (`TABLE=`), and goes on. Because every solid is a function of the table, the join rebuilds everything once the request is ruled on. So nine plays can run at once. They wait for one thing only: the kit.

**What every play hands on:** its paths, and `handoff.json` with the start state, the hash of every file, the exit code of every check, open points, requests. Half a page in `ROUNDS.md`: what was decided, what failed, what the next one should try first.

**How the files travel.** For our own plays: `buildsOn` with `"kind":"run"`, the run's id and a release such as `rc1`, up to four sources. For everybody: the public folder, and `buildsOn` with the post. After each join the folder on `main` moves to the new state. A stranger's part comes in as a pull request.

## 2. The plays

A play works about a day. That is planned work, not a clock to run down: it ends when `state.py` finds no open point in it, or when 90 percent of what it was given is spent. A hand-in with an open point is a save.

### Wave one: two plays from `s0`, four more as soon as `kit-1` is on `main`

Plays 1 and 5 start alone. Play 1 makes the kit; play 5 needs no solid. Plays 2, 3, 4 and 6 start when `kit-1` stands on `main`, about four hours later. Four teams that each write their own kit in the meantime would give us four ways to draw a fit, and the join would pay for it.

| # | Play | Adds | Agents | Why this size |
|---|---|---|---|---|
| 1 | **Oxygen turbopump and the kit** | 90 kinds, 473 pieces; `kit-1` after about four hours | 9 | The kit serves everyone, so it comes first. Then the hardest shaft of the engine |
| 2 | **Main injector** | 39 kinds, 1,403 pieces | 7 | Few kinds, one of them the most difficult solid: a body with 216 posts and crossed gas spaces |
| 3 | **Chamber and bell** | 39 kinds, 986 pieces; the first sector solution of gas, copper and methane | 7 | 336 + 480 channels with moving width; the sector needs three grids |
| 4 | **Ducts and valves** | 192 kinds, 2,094 pieces | 10 | The widest section. Every route depends on clearances at five degrees of tilt |
| 5 | **Forecasts** | locks for four sealed measurements (B2, B12, B1, B6), then their openings and misses; both rotors by two programs | 6 | Needs no solids and decides four numbers that all solids use: ring, vane count, tip gap, wall |
| 6 | **Ask any part** | the engine asks itself every question of the form "what if this one thing were different": 704 numbers first, then all solids as they arrive, then a thousand numbered engines | 6 | The one idea in this list that needs no solid and no literature. `engine/ask.py` is its seed and already answers for the table |

The six are written out in [plays/](plays/), field by field. A seventh file there, `beside-350-bar.json`, is branch J of section 5; it needs none of the others' solids and can start with play 1.

### Wave two: three plays, start when `kit-1` exists

| # | Play | Adds | Agents | Why this size |
|---|---|---|---|---|
| 7 | **Methane turbopump** | 107 kinds, 525 pieces | 9 | Takes bearings, rings, bush, piston and teeth from play 1 as functions; its own difficulty is the order |
| 8 | **Two preburners and three torches** | 90 kinds, 1,368 pieces | 8 | Two sister heads; one planted fault each, solved |
| 9 | **Frame, nerves and coat** | 122 kinds, 1,939 pieces | 8 | Many small true parts; looms and blankets that must move with the gimbal |

### Wave three: one engine

| # | Play | Takes | Adds | Agents | Why |
|---|---|---|---|---|---|
| 10 | **The join** | all seven `sec-` states | `s1`: one STEP file of the engine; requests ruled; clash, nine fluid bodies, order both ways, 60 plants, weight | 8 | The first time the parts meet. Expect hundreds of findings; the owners' modules are here to be changed, not patched |
| 11 | **Fields** | `s1` | `s2`: the eight solutions on the real solids, margins, corrected tables, rebuilt parts | 8, in several plays | First pump passages, side rooms, turbine passages and wall sector. Then inducer with vapour, whole oxygen pump, injector element. The full turbine ring last. The machine time stands in SIMULATION-AND-PROOF 5; blind cases and repeats make about five times as much |

Play 11 may start its grids on single sections as soon as those pass their own checks. It need not wait for the join.

### Wave four: what people see

| # | Play | Takes | Adds | Agents | Why |
|---|---|---|---|---|---|
| 12 | **The machine** | `s1`, then `s2` | the page: reach in, pull, fly, break, ask, keep; the opened version with all addresses | 9, twice | Starts on `s1` with true solids; fields replace placeholders only when solved. A blank field says "not solved" |
| 13 | **The film** | `s1` | the engine grows from an empty stand, 60 to 90 seconds, rendered | 5 | About 16 hours of one graphics card a take, at least three takes |
| 14 | **The book** | `s2` | thirteen lessons, one per section, each a decision with its sum, its rejected rivals and its test | 6 | The place for words. The machine stays nearly silent |
| 15 | **Ten critics and one from 2126** | `s3` | refusals with part, sum and size; the changes; `s4` | 11, in rounds | Repeats until a round finds nothing that moves a number |

The machine is worth posting long before the fields are complete.

### What can stand first, and what will take longest

First the touching parts of the oxygen shaft, through every check, and the forecasts, public before anybody opens a report. The other sections follow the kit as true-size bodies. The whole engine comes last.

Longest, in this order. **The fields:** days of machine time and a repair after each miss. **The join:** seven teams have never met on one engine, and the first clash list will be long. **The twenty deciding solids:** crossover, scrolls, injector body, liner, two shrouded impellers; each may take an agent a whole day. **Answers for 679 parts that an expert accepts:** programs can prove that a sheet exists, not that it is wise. Making more agents run shortens the first solids. It does not shorten the last two.

## 3. The posts

Each says in its first sentence what one sees and what one can do. Each carries its files, its code and its conversations, links what it builds on (`citations`, `extend`), and names one thing a stranger can take further.

| # | Title | First lines |
|---|---|---|
| 1 | One silver-lined bush keeps this rocket pump from shaking itself apart | Empty one narrow gap behind the hot wheel. By today's sum the wheel whirls outward until it touches, in a tenth of a second. Whether hot gas in the gap would hold it is the first thing to find out. |
| 2 | Two gases, one wall, 216 straws: the heart of a full-flow engine | Look down one straw into the fire. Hot oxygen comes through it, hot methane round it, and 34 millimetres of metal keep them apart until the end. |
| 3 | Seven tenths of a millimetre of copper holds back this fire | Put a finger on the flame side of the wall and one on the methane side. Between them: 221 kelvin. |
| 4 | These pipes carry 381 kilograms a second, and they have to bend | Tilt a whole rocket engine with your hand and watch six joints take it up. Our first drawing asked 37 degrees of one joint. This one asks 12. |
| 5 | We wrote down four test results before anyone here had read them | Our answers are locked here with the time. Come back when the reports are opened and see where we were wrong. |
| 6 | Change any number of this rocket engine and watch it answer everywhere | Pull the chamber pressure up by twenty bar. 239 of 704 numbers move, and the first thing to give way is a ring of studs on a pump more than half a metre away. |
| 7 | This rocket pump goes together from the middle outwards | Try to put it together. The bearing sits between two wheels and no casing splits. Every piece in the wrong turn shows you what it hits. |
| 8 | Half-block one hole of sixty: a 2,310 K streak heads for the turbine | Sixty small flames must thin out to 600 kelvin within a hand's length. Close half of one hole and follow its streak. |
| 9 | 1,639 kilonewtons go through this ball, 124 millimetres wide | Everything the engine does to the rocket passes through one ball. Swing it, and see every wire and blanket follow. |
| 10 | A whole rocket engine in 8,788 pieces. Swap two and see what jams | Every kind of part arrives alone, along a way that is really free. Change the turn of any one, and the piece that is in its way lights up. |
| 11 | Touch any blade of this engine and see what the gas does to it | Every colour here was solved on the part under your finger, on three grids, and the error is printed beside it. |
| 12 | Reach into a whole rocket engine, pull out any part, and keep it | Take the turbine wheel. What stood in its way moves aside, the wheel comes to your hand, and its real file is yours. |
| 13 | Watch 8,788 pieces become a rocket engine | One shaft, then its bearings, then everything else, each by a way that is really free. |
| 14 | Thirteen times this rocket engine was wrong, and the sum that caught it | A wheel that whirled, a nut that had no room, a pipe that would have torn. What was drawn first, what killed it, what stands there now. |
| 15 | Ten critics tried to refuse this engine. Here is what fell | Ten AI readers, each with one field's literature, were asked to say no. The parts they changed are lit. |

All titles stay under 75 characters. None says "full-flow staged combustion" where a hand and a verb will do. The card picture is always the machine or one part, never a chart.

## 4. The graph at the end

```
 six first engines            three later works         handbook
        |                          |                       |
 full-flow parent ---------> THE FOLDER (s0) <-------------+
                                   |
      +------+------+------+------+------+------+------+------+
      1      2      3      4      5      6      7      8      9
   oxygen  main   wall   pipes  fore-   ask  methane small  frame
   pump   injector bell  valves casts   any    pump  fires  nerves
      |      |      |      |      |      |      |      |      |
      +------+------+------+--10--+------+------+------+------+
                             join
                      +-------+--------+
                      11      12      13 ---- 14
                    fields  machine  film    book
                      +-------+
                             15 critics ----> 15 again

 beside it, each tied to one old post and one new one:
 A wedge   B spike   C ring    D breather  E grown   F steering
 G wheel   H tree    I motor   J 350 bar   K half size   L strangers
```

About 26 posts, more than 60 links. Three kinds of link: *extend* (built on its files), *test* (checked it with another method), *challenge* (found it wrong). A stranger who enters anywhere reaches the engine in two steps.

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
| H | [Cooling, the last branch](https://disco.tangle.tools/posts/a75220a2068112aa7ca08bf595726742) | six of 32 pipes do the work | tests the claim on the full-flow engine; a second one remakes the page so that the visitor acts on the engine and not on a slider | Two plays outside of this series have it in hand |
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

A play needs three things: this folder at its public address with state `s0`; the prover `bench.py`, which opens each solid and measures it; and a check that can say no. The last one is tried first: one fault is planted on purpose, and nothing starts until it has been refused.

Then in this order:

1. Plays 1 and 5. After thirty minutes there is one thing to look for: a solid that passed. If there is none, the team changes course.
2. Play 1 puts `kit-1` on `main`. Then plays 2, 3, 4 and 6, and after them 7, 8 and 9. Branches J and K can start at any time.
3. The join, once the sections stand. Then the fields, and beside them the machine, the film and the book.
4. The critics, again and again, until a round finds nothing that moves a number.
