# CAD, assembly and the picture

**Calculated, never built.** This brief says how a team of agents builds the engine of [ARCHITECTURE.md](ARCHITECTURE.md) as one parametric machine of exact solids, proves that it goes together, and shows it so that a person who has stood beside a real one believes it. No maker has seen or approved it. It holds sizes, fits, surfaces and judgements on whether a part can be made. It holds no process settings, no shop release, and nothing on fuelling, lighting, starting or running an engine.

Marks: **P** published, link in section 17. **C** calculated, repeat it with `python3 cad_sums.py`, block number behind the mark. **M** measured on a posted machine or a package file. **A** assumed here, with what would settle it. Handbook means [metal-motion-and-light.md](https://github.com/tangle-discovery/rocket-handbook); its sections are pointed to and not repeated.

> **Editor, 26 December 2026.** Every request of this brief has been ruled on: [RULINGS.md](RULINGS.md) has the list. Where the text says "first draft" it tells what was found wrong and why, because the sum that threw a size out is worth reading. A number followed by its symbol is the value of today and is rewritten from [numbers.csv](numbers.csv). A figure without a symbol was worked out by its author on the table of that day; run the section program for the figure of today. Where the two differ, the table rules.

## 1. What this section owes, and the state today

The register holds 679 kinds and 8,788 pieces, 397 joint rows and 679 arrivals in 105 steps of assembly. Today it holds no solid. The posted parent has 444 kinds as triangle shells, no STEP file, no drawing, and 143 parts with a fitting fault (M). Its model weighs 29.6 MB with 1.30 million different triangles, yet each injector post has 384 (M): detail was spent where nobody looks.

A part counts when it carries three things: its own exact file, its drawing, and its calculation or one line that says why it needs none. The share of kinds with all three is the only progress number this section reports.

Three works come from one set of solids:

1. **The machine.** Almost no words. You look, cut, open, turn and take apart.
2. **The book.** Drawings, sums, misses, sources, on the part when somebody asks for it.
3. **The files.** Public repository, STEP, drawings, code that rebuilds all of it. Everything of ours under MIT or Apache-2.0, whichever the reader prefers.

## 2. Decisions

| # | Question | Options weighed | Decision and reason | What would change it |
|---|---|---|---|---|
| D1 | Kernel | (a) build123d on OpenCascade; (b) CadQuery, same kernel; (c) signed distance fields; (d) manifold meshes, as the parent; (e) a closed CAD system | **(a), pinned to build123d 0.13.0 with kernel 8.0.1.2**, the pair that has already carried other machines of this kind. (c) and (d) cannot write the exact faces that a drawing and a measuring machine need. (e) cannot be rebuilt by a stranger | The newest pair on 26 December 2026 is 0.15.0 with 8.0.1.2.0. Move only as a whole: rebuild every kind, compare every volume to 0.01 % |
| D2 | Where the web mesh comes from | separate light model; the solids | **The solids.** One tessellation of the exact faces with exact normals, then reduction by a stated error. | |
| D3 | Unit of work | one file per section; one function per kind | **One function per kind, one module per section, one STEP per kind.** A change rebuilds what it touches | |
| D4 | Threads | cosmetic; full helix everywhere; two forms | **Two forms from one function.** In the part file the real helix. In the assembly a cylinder at pitch diameter less 0.1 mm for the male and plus 0.1 mm for the female. Otherwise some 2,700 fastener pieces give false overlaps and hide the true ones | a check that aligns thread phase for every pair; section 4.5 gives the phase, so it can be switched on ring by ring |
| D5 | Weld beads | texture; own part; faces of the welded unit | **Faces of the unit**, named `weld`. A bead without a joint row is a loose piece, and a painted bead vanishes in the section where it matters | |
| D6 | Blades | arcs and plates; loft through many wires; one surface through a point grid | **One closed smooth section, same parameter on every station, one lofted surface** (4.1) | |
| D7 | Coolant channels | 300 free surfaces each; planes and one turned floor | **Planes and turned surfaces** (4.3). Exact, small, and true to how a groove is bounded | a channel that twists |
| D8 | Tessellation | one tolerance for all; tolerance by role | **By role** (6.2). A gap is only visible if the facets on both sides are finer than a quarter of it | |
| D9 | Page renderer | WebGL2; WebGPU; both | **One WebGL2 path on three.js 0.188.0** with our own terms for tint, lay and fields. Two paths give two different metals | frame time on one named phone |
| D10 | Stills and film | Cycles; Mitsuba 3; both | **Cycles for every picture, Mitsuba 3.10.0 as the judge of colour**: the same twelve metal patches in both, difference under 2 % | |
| D11 | Shape of tint | painted gradient; film thickness | **A film thickness in nanometres per surface point**, turned into colour by one table that both renderers and the page read (handbook 10.1) | measured coupons of Monel and 718 |
| D12 | Section caps | stencil passes; mesh cutting; inside faces | **Inside faces** (8.1). It costs nothing, and a wrong cap betrays a bad solid | |
| D13 | Expanded view | every piece on its own ray; along the assembly way | **Along the assembly way, unit by unit** (8.2). The posted turbine scattered hundreds of specks that nobody can touch (M) | |
| D14 | A visitor changes a size | faked slider; saved variants; solver plus shape laws; the real kernel in the browser | **Solver plus shape laws in the page, saved exact variants beside it, the kernel as the next rung** (10) | a tested browser build of our recipes |
| D15 | Where it lives | page only; page, opened version and repository | **Three tiers** (11). The sealed page cannot hand out a file | a door in the page that opens a file |
| D16 | Ground equipment | register rows; stage | **Stage.** Solids in `stage/`, never counted as engine | |
| D17 | Which engine you see | spotless; painted dirt; states | **Three states: as assembled, after one run, after 20 runs** (9.4). Each mark is placed by a calculated temperature, wetting or touch | photographs that disagree |
| D18 | One plane for the great cut | many; y = 0 | **y = 0.** Both turbopump axes and the chamber axis lie in it (X_O, X_F and 0 with y = 0). One cut opens inducers, pumps, bearings, turbines, preburners, injector, liner and bell at once. Remove the −Y half and look from −Y | |

## 3. The code

### 3.1 Folder

```
numbers.csv parts.csv joints.csv order.csv envelopes.csv    the table, owned by the chief
cad/kit.py          frame, checked fillet, sector pattern, thread, bead, mark, export
cad/blade.py volute.py channel.py tube.py fastener.py seal.py    the hard surfaces, one owner each
cad/otp.py ftp.py opb.py fpb.py inj.py mcc.py noz.py ign.py vlv.py dct.py gim.py ins.py tps.py
cad/route.csv       centre lines of every line and loom: points, bend radii, clamps
cad/look.csv        finish of every face class
build.py            what changed, solids, checks, meshes, drawings, page
solids/<id>.step    one kind, exact, in its own frame: its axis on +Z, its seat at z = 0
places/<SEC>.csv    where every piece stands, in the engine's one frame (places.py)
proof/<SEC>/        the prover's lists, written by lists.py; placed solids; parts.checked.json; files.json with the SHA-256 of each solid that was read
packs/<id>/         part.step, sheet.svg, sheet.pdf, calc.md, load files, verdict.json
whole/              one STEP per section, one for the engine, the nine fluid bodies
stage/              stand, sling, tool envelopes, hall, lights
```

### 3.2 A part is a function that reads the table

```python
from kit import part, V

@part('INJ-J03', look='turned')            # id must stand in parts.csv, name and metal come from there
def fuel_sleeve(v):                         # v notes every symbol it hands out
    bore = v.d_sl                           # never a literal for a shared size
    ...
    return solid                            # exactly one closed solid, in the part's own frame

@part.places('INJ-J03')                     # where its 216 pieces stand
def _(v): return hexagonal_field(v)         # rows of places/INJ.csv: x, y, z, axis, turn, in the engine's frame
```

- `v` records what was read. That record is the key of the cache: hash of the function's source, of the kit, of the kernel version and of the values read. Change the hot wall and only the kinds that read it rebuild, not all.
- A literal is allowed only for a size that belongs to that part alone. It then gets a name and a mark in the module's own table `LOCAL`, with P, C or A. The build refuses a bare number above 0.05 that is neither.
- Sizes that two parts share live in one place. The male and the female side of a joint call the same row of joints.csv: `fit('J-A07')` returns both diameters with their limits.
- Solids are built at the middle of the tolerance. `fit(..., at='max')` builds the worst case for the clash run.

### 3.3 Names, numbers, metal

- Product name in the STEP: `OTP-R04 Turbine wheel, 29 blades`. Placed piece: `INJ-J01.117`. Pieces of a ring count from +X, counterclockwise seen from the vehicle, inside row first. That number is on the drawing, in the file and shown when you touch the piece; it is engraved only where a real part would carry it.
- Each STEP carries name, colour, metal and density. Read it back, because names die silently. Copies made with `.moved()` share one shape and the last name wins, so copy deeply before naming. A mirrored placement is not legal in STEP: a left-hand part is its own solid.
- Semantic tolerances go into the file for the 40 parts that decide the engine (wheels, impellers, bearing seats, damper rings, injector post and sleeve, liner, main flanges). OpenCascade writes AP242 dimensions, datums and tolerances through its document writer, but users report readers that show nothing (P 11). So the drawing stays the master, and the file's tolerances are read back and compared with it.
- **One solid, several rows.** The register lists some rows as in one piece with another: the 216 posts (INJ-J01) and the interpropellant plate of the oxygen-rich preburner (OPB-H05) with their injector bodies, the strut lugs (GIM-P05, GIM-P06) with the casings. The solid belongs to the body. The row gets a file cut out of that body at a named face, the note `in one piece with`, and mass zero in the sum. Otherwise the engine weighs its posts twice and the check calls 216 overlaps.

### 3.4 Rebuild time

588 ordinary kinds at 6 s and 24 heavy ones at 420 s are 3.8 processor hours, about half an hour on 8 processors (C 8, times A). The parent needed 18 minutes for 444 kinds on 8 (M). Three rules:

- **One sector, then the ring.** Build one channel with half a rib on each side, one blade with its floor, one post with its cell. Sew N copies and unify the shared planes. One cut with 300 tools at once is the fallback, 300 cuts in a row never.
- **Never keep a boolean history.** Fuse all adds in one call, cut all holes in one call, fillet last, holes through fillets after that.
- **Store the solid.** Meshing, drawings and pictures read `solids/`, they never call the modeller.

### 3.5 The ladder of checks

A red rung stops the ones above it. The prover is `bench.py`; `lists.py` writes its lists from joints.csv and order.csv, so nobody types a gap twice. `state.py` counts what is really there from the files: a solid counts when the prover has opened it and it has not changed since, by SHA-256. An empty file, a file without a solid, one drawn in triangles, one that carries another part's number or another part's bytes is refused by name.

| Rung | Check | Passes when |
|---|---|---|
| T0 | the table: `build_tables.py` | every pair has a row, every number is fresh, no opening breaks a stud circle, no count beats on a blade |
| T1 | each solid | one closed body, valid, positive volume, inside its envelope, thinnest wall and smallest inner radius measured and equal to the drawing |
| T2 | each file | read again by the same kernel: volume within 0.01 %, same count of faces, same name, same place. Read by a **second** kernel: one is named in the first week, truck or SolidCraft's own, and pinned after it has read the ten hardest shapes of this engine (liner, injector body, scroll, wheel, impeller, bellows, ball, crossover, a bent line, a loom): volume within 0.1 %. What it cannot read is written as not read, never as passed. FreeCAD uses the same kernel and is no second opinion |
| T3 | each joint: `bench.py parts` | the exact gap stands inside its row, for all rows; the solids are cold and at rest, so a running seal is held to its rest limits (columns `rest_min_mm`, `rest_max_mm`), and the growth from rest to running stands beside them as a sum; two parts nearer than 0.3 mm without a row are refused |
| T4 | the water test | close the openings that are meant to join (inlets, element tips, running seals, valve seats, exit plane) with named caps, fill the empty space and count: nine fluid bodies, each touching its own caps and nothing else |
| T5 | the order: `bench.py prove` | each kind arrives alone on its own way (`arrivals.csv`), free of what stands there, with its tool and the hand that turns it, held and located by a named joint. The 105 steps of order.csv are the chapters; up to 31 kinds in one step is a chapter and no proof |
| T6 | the weight | every section within 10 % of its target, the engine within 5 % of 2,232 kg (`kg_all`), or the lead of that section says why |
| T7 | each web mesh | volume within 0.5 % and no vertex farther from the exact face than its role allows |
| T8 | plants | 60 hidden faults of 12 sorts. With none missed, the missed share is under 5 % at 95 % confidence (3 divided by 60). |
| T9 | the free sizes | 12 master sizes, each pushed to both ends, and 20 mixed draws: no kind fails to build. |

The nine bodies of T4: liquid oxygen; liquid and warm methane; oxygen-rich gas from preburner to post tips; methane-rich gas to the sleeves; chamber gas; torch gas; hot oxygen to the tank; purge gas; drains and leak grooves. Every cap between oxygen and methane is listed by hand; a cap nobody listed is the worst fault this engine can have. Keep the bodies as solids: the flow and heat sums mesh them and the page pours light through them.

### 3.6 The team

| Seat | Owns | Hands over |
|---|---|---|
| Keeper of the joints | table, adapter, T0, T3, T5 | a red list after every return. The most important seat |
| Kit and surfaces | kit, blades, scrolls, channels, threads | functions with a torture test each |
| Turning parts; casings; injector and cooled walls; pipes and valves; small parts, looms and shields | their modules | one module, one STEP per kind already in place, the smallest gap at each joint, a list of guesses |
| Proof; drawings and packs | T1, T2, T4, T6 to T9, plants; packs/ | faults, never repairs; sheets and verdicts |
| Picture; page | look.csv, stage, stills, film; three tiers | a picture beside a photograph after every rejoin; no page, film or posed picture until every kind of the section stands in one STEP file with its gaps measured. Until then a plain viewer shows the solids |
| Outsider | nothing | three sentences on what looks false, from the picture alone |

First **ten parts through the whole chain**, chosen to break it: oxygen wheel, scroll casing, liner, injector body with posts, a bellows, the oxygen ball, one stud with nut, one cushioned clamp, one loom, one bent line. Solid, STEP, second kernel, drawing, calculation line, web mesh, still beside a photograph, touch on a phone. Then all 679 kinds with true fits and plain bodies, joined after every return. Then features. A page or a film that starts before the engine stands in one STEP has to be made twice.

## 4. The hard surfaces

### 4.1 Turbine blades and vanes

- **Section.** The turbopump lead gives metal angles, chord, throat and edge radii at hub, middle and tip. The section is one closed periodic curve of degree 3 through 120 points, cosine-spaced, seam in the middle of the trailing edge, the same parameter for the same feature on every station. Leading edge as an ellipse, not a circle: a circle on a flat gives a curvature step that shows as a bright line. Check: comb of curvature without a sign change on the suction side, throat within 0.5 % of the turbopump sum.
- **Surface.** Loft through five stations, plus one below the hub and one above the tip by 1.5 mm. The blade is then cut by the turned hub and tip surfaces. A blade built exactly to the hub meets it at a tangent and the boolean breaks (M, the turbine's blades left slivers at their ends).
- **Tolerance.** SP-8110 reports thickness held to ±0.003 in, that is 0.08 mm (P 1). A lofted surface that wanders 0.005 mm from its points is 15 times finer and enough.
- **Root fillet.** SP-8110: the stress factor reaches its least, 1.25, when the radius equals the local blade thickness (P 1). On the last methane row the pitch at the root is 9.22 mm. A 2.5 mm blade and two 2 mm fillets leave 2.7 mm of floor (C 11, blade and radius A). The floor is nearly all fillet. So do not ask the kernel for two fillets that almost meet. Build the floor of one passage as one surface with the fillet in its section, and pattern it.
- **Tips.** The gaps are 0.55 mm (`tip_O`) and 0.35 mm (`tip_F`) cold. Build the tip as a turned face, not flat, or one corner rubs. State on the drawing at which temperature and speed the gap is meant.
- **Makeable.** One-piece wheels: the cutter must reach between blades of 9 mm pitch and 26 mm height. Ask of the solid: largest ball that fits the narrowest passage, and height over that diameter. Above about 8 to 1 the honest verdict is "electrode or broach, not milling", and the drawing says which face cannot be probed.

### 4.2 Inducer, impeller, diffuser

- The impeller blade is a ruled surface between its hub and shroud camber lines with thickness laid on at right angles. A ruled blade can be flank-milled and catches light the way a milled one does.
- Fillets 1.5 times the blade thickness at hub, shroud and back plate, leading edge an ellipse of 2:1 to 3:1 (P 2, printed page 69). Casting skin 125 microinch, hand finish to 63 at the stressed roots (P 2).
- Splitters are not shortened copies. Cut the full blade back, give it a new leading edge, move it off the middle toward the suction side by what the turbopump lead asks.
- Shrouded passages are closed volumes. The verdict must say how the core or the powder leaves and how the inside is seen. The smallest exit is 8.4 mm (`b2_F`).
- Inducer: long, thin, swept leading edges, tip cylindrical to run in its lining, hub cone. The eye goes to the leading edge: sharpened, swept back, slightly wavy from handwork.

### 4.3 Cooled walls

At the throat the pitch is 2.08 mm: channel 1.16 mm (`w_ch_t`) and rib 0.92 mm (`w_rib_min`), 7 mm deep (C 3). One pitch turns 1.07 degrees. A rib of constant thickness therefore opens the channel by 0.17 mm from floor to roof, and a channel of constant width thickens the rib by the same. **Both cannot be constant.** The solid must choose. The register prints the liner, so the rib is constant and the channel is a slight wedge. A sawn liner would have the opposite, and a cutter run-out at each end.

A rib of constant thickness has two flat, parallel sides, each a plane beside the plane through the axis. Floor and roof are turned surfaces that all 336 channels share. So a channel is a turned blank cut by two planes, exact, with no free surface in it. As free surfaces the 1,200 walls would need about 20 MB of STEP; as planes and trimmed turned faces 10 MB, and under 3 MB when the wall contour is written as arcs and lines (C 3, last step A). The throat arcs become tori, the cone a cone, the barrel a cylinder. Only the bell's parabola needs a spline, turned once.

- Corner radii at floor and roof: 0.2 mm at least, printed (A). They decide the crack that ends the liner. Printed roofs sag: build the sag as a feature of size zero and let the combustion lead give it a value.
- The bell at the lip has 7.40 mm of pitch and a channel of 2 mm (`w_bell_max`), so the rib is 5.2 mm wide. The handbook splits a channel once the rib passes twice its width; here it is over two times. Show the choice: 480 all the way, or 960 below the middle.
- The skin of the bell is welded along each rib: 480 seams of 1.05 m, about 502 m of weld (C 11). Those fine lines down the bell are the mark of a welded channel wall: raised 0.05 mm and 0.8 mm wide in the solid (A), surface pattern on the page.
- Liner, closeout and jacket stand in one wall. The cut face through the throat is the most telling square centimetre of the engine: 0.7 mm of copper (`t_hw`), slots, copper again, then nickel alloy.

### 4.4 Scrolls, collectors, manifolds

SP-8109 gives two laws: constant moment of momentum, and constant mean speed. The second leaves more side load on the rotor (P 2, printed page 47). We take the first. For a round section of radius r whose centre stands at R, the flow it carries grows with R − √(R² − r²), and that quantity must grow evenly with the wrap angle. With the ring radius of the vaned diffuser taken as 0.65 of the impeller diameter, as in the envelope table (C 4):

| Wrap, degrees | 45 | 90 | 135 | 180 | 225 | 270 | 315 | 360 |
|---|---|---|---|---|---|---|---|---|
| Oxygen scroll bore, mm | 31.5 | 45.3 | 56.2 | 65.7 | 74.1 | 81.9 | 89.2 | 96.0 |
| Methane scroll bore, mm | 24.7 | 35.6 | 44.1 | 51.4 | 58.0 | 64.1 | 69.7 | 75.0 |

A constant-speed scroll would be 8 % wider at 45 degrees and equal at the end. Drawn engines have a pipe of constant bore there, and a pump man sees it from across the room.

- Build: 24 sections every 15 degrees, one smooth surface through them, then compare the area halfway between two sections with the law. Within 1 %, or the loft breathes and the reflections ripple.
- Not round but leaning: an asymmetric section holds one stable vortex (P 2). The outside then shows a shoulder, never a perfect tube.
- Tongue: rounded edge of 1.5 to 3 mm (A, turbopump lead), one diffuser vane faired into it or a clear gap to all of them (P 2). It is the stiffest and most stressed corner of the casing. Fillet over web thickness as large as the room allows.
- Exit cone 7 to 9 degrees included for a round section (P 2).
- The wall is not an offset of the bore. It is thicker toward the split line and the tongue. Give the wall its own law and let the outside follow it.

### 4.5 Threads, nuts, washers

- Studs are MJ form: rounded root of 0.150 to 0.180 times the pitch (ISO 5855-1, standard named, not opened here). For M20 that is 0.38 to 0.45 mm (C 7). Rolled threads shine on the crest and are dull in the root. Nuts are 12-point with a flange, silver plated: soft, white, slightly yellow where handled, dark after one hot run.
- Turn the helix so that the start is not at the same angle on every stud. Twenty-four equal starts look stamped. Use the piece number as the seed.
- To close a pair in full form, turn the female helix by 360 degrees times height over pitch. The class usual for MJ, 4h6h, leaves no allowance (ISO 5855-2, not opened here): at the limit the flanks touch. Draw both at the middle of their tolerance and make facets finer than 0.01 mm where a thread is seen in section.
- One end of a stud stands two pitches proud of its nut. Zero or five proud is a mistake that an inspector sees first.

**Is there room to turn them?** Sizes of a 12-point flanged nut scaled from a catalogue M12: 14 mm wrench, 19.1 mm flange (P 9). A hexagon flange nut M20 has a 42.8 mm flange (P 9).

| Joint | Circle, studs, thread | Pitch, mm | In diameters | Land between 12-point flanges | Land between hexagon flange nuts |
|---|---|---|---|---|---|
| Chamber to injector | 472, 40, M16 | 37.1 | 2.32 | 11.6 | 2.6 |
| Oxygen-rich preburner to turbine | 336, 24, M22 | 44.0 | 2.00 | 9.0 | **−3.3** |
| Oxygen-rich preburner cap | 330, 24, M22 | 43.2 | 1.96 | 8.2 | **−4.1** |
| Methane-rich preburner cap | 316, 24, M20 | 41.4 | 2.07 | 9.5 | **−1.4** |
| Oxygen pump casing | 392, 22, M27 | 56.0 | 2.07 | 13.0 | **−2.1** |
| Methane pump casing | 352, 20, M27 | 55.3 | 2.05 | 12.3 | **−2.8** |
| Dome lid | 404, 28, M20 | 45.3 | 2.27 | 13.5 | 2.5 |

(C 2.) Hexagon flange nuts would overlap on five rings. The 12-point nuts in the register are forced by the sum, not by fashion. A thin socket clears the next flange by 8 mm or more. A tensioner wider than two diameters goes on every second stud, and the drawing says so.

**The chamber nuts are the tight ones.** They end at height −66, and the ring for warm methane begins at −160. That leaves 94 mm of air under an overhang that reaches 284 mm from the axis, while the nuts stand on radius 236 (C 11). A short socket and a flat ring wrench pass. A long socket with a power head does not. Prove it with the tool solid first.

### 4.6 Welds, sheet, pipes

- Bead by rule: width twice the thinner wall and at least 2 mm, crown a tenth of the wall and at least 0.15 mm, ripples 0.8 to 1.2 mm apart, one overlap of 15 degrees where the orbit closes, underbead inside (all A; settle with photographs of the class). Never at the same angle on neighbouring pipes.
- Beads sit on thickened lands. A pipe that changes from 7 mm wall to 5 mm wall does it over a slope, not a step.
- Bent tube: true arcs with straight pieces between, at least 1.5 diameters of straight between bends and before a fitting (A), smallest bend radius 2.5 diameters (A). The wall thins outside and the section goes slightly oval, 3 % is ordinary (A). In BE-4 photographs small lines run in pairs, bend at the same station and share block clamps (photo B1). Splines that wander like string look drawn at once.
- Bellows: two plies, convolutions with round crests and roots, a liner inside, a shield outside, gimbal ring with pins on two axes. Count of convolutions and live length come from the duct lead. Build it at its set angle, not straight.
- Sheet: rolled or hemmed edges, dimples, stand-offs, slots for growth.

### 4.7 Wire, lacing, looms

- Lock wire 0.8 mm, two strands, 6 to 8 turns to the inch (P 5, page 2), so 3.6 mm a turn. It pulls each screw toward tight, ends in a pigtail of 6 to 12 mm bent back (AC 43.13-1B, read in an extract), and never goes slack over a corner. A 60 mm run has 17 turns. Model one turn, sweep it along its route.
- Ties along a loom no farther apart than 38 mm at 12.7 mm diameter, 51 mm at 25.4 mm, 76 mm above that, and one tie on each side of every branch. Tightest bend ten diameters for polyimide wire: 254 mm for the 25 mm loom (P 4, pages 30 and 35). The register's 300 ties serve 11 to 15 m of loom (C 11).
- A loom is a bundle, not a hose. Overbraid follows the lay, bulges at ties, flattens under clamps, leaves the backshell with a boot. On the engine photographed at Hawthorne the looms cover a third of the upper half, black with white printed sleeves and orange ties (photo B3).

### 4.8 Fillets, edges, marks, printed skin

- Every outside edge has a break of 0.2 to 0.5 mm, every inside corner a radius the cutter leaves. Default inner radius 3 mm milled, 1.5 mm printed (A).
- **The kernel lies about fillets.** A tracker report shows one that returned success and a wrong surface above a certain radius (P 12). Accept a fillet only when five things hold: the count of faces grew by the expected number; the solid is one and valid; sampled curvature equals 1/r within 1 %; the added volume is near 0.2146 r² times the edge length for a square corner; nothing outside the fillet moved. Failing that, step the radius down by 10 %, three times, then report.
- Printed skin: 718 about 5 µm Ra as built (P 6), worse on faces that look down. Layers of 0.04 to 0.06 mm are invisible at arm's length but give the skin a direction. Ghosts of inner ribs show through a printed wall as faint shapes. They can be seen on the BE-4 collector (photo B1). Machined lands cut across that skin at every joint: bright land against dead grey body is the strongest single sign of a real engine.
- Marks: part number, serial, heat number, arrow of flow, stud numbers, `THIS SIDE UP`, all from the table, engraved 0.2 mm deep or etched. No maker's name, ours included, and no invented inspection stamp.

## 5. What each class of part must carry

| Class | Features without which it is a dummy | Datums, fits, surface on its sheet | What stops it being made as drawn |
|---|---|---|---|
| Shaft | journals, fillet reliefs, thread reliefs, centre holes, spline or face teeth, balance lands | axis of both journals A-B; form and runout 0.005 mm, 0.2 to 0.4 Ra; size set by the bearing's press, 74 um (`fit_brg_O`) and 52 um (`fit_brg_F`), far beyond any k5 | grinding wheel has no run-out groove; face teeth and journal not ground in one clamping |
| Wheel, impeller | blades 4.1 or 4.2, bore or face joint, seal lands, balance stock, pull-off thread, overspeed mark | axis from the joint; blades by profile tolerance 0.05 to 0.1; land runout 0.01 | cutter reach, no way to see inside a shrouded passage |
| Casing | flange with spot faces, proof plug, drain at the lowest point, sensor bosses, jacking threads, dowels, leak groove with port, lifting point, machined lands, wall law | main face A, spigot B, dowel C; spigot H7, flatness 0.02 at a metal ring, turned lay round the seal 0.4 to 0.8 Ra | powder or core cannot leave; the boring bar cannot reach the inner spigot |
| Flange | studs 4.5, scallops between studs where the edge is light, hub taper, seal groove with lead-in, leak groove | groove depth ±0.02, position of studs 0.2 at largest metal | spanner room |
| Injector parts | post with orifice, swirler, tip step, ribs, sleeve lip; face with film holes | bore 10.32 mm (`d_post_i`), sleeve 15.20 mm (`d_sleeve`), coaxial 0.05 so that the gap of 0.94 mm stays within 5 %; at the lip 11.92 in 13.99 | 216 posts printed in one body: no tool reaches the root of an inner one |
| Cooled wall | 4.3, plugged powder holes, thermocouple wells that miss channels | contour by profile 0.1; wall 0.7 ± 0.05 proven by ultrasonic map | nobody can measure the roof of a channel after closing |
| Pipe | true bends, lands, beads, collars, clamps at stated stations, band with content and arrow | end faces 0.1 to each other, one end left long for fit-up | last weld has no access for the head |
| Valve | seat, ball or sleeve, stem seals, bearings, stop, position sensor, vent between seals, coupling | sphere form 0.005, seat 0.1 Ra | lapping tool cannot enter |
| Sheet, blanket | 4.6, quilt stitches, hooks | outline ±1 | none |
| Bought: bearing, seal ring, sensor, plug | balls, cage pockets and groove radii; open C section with its coating, gap free and squeezed; hexagon, key way, cable exit, label | seat fits, preload offset, groove and squeeze, boss thread | bought. The sheet gives class and purchase drawing size, never an invented number |

**The sheet** is drawn from the solid by code, never by hand: three views, one section through the axis, details at the scale where 0.1 mm is 1 mm on paper, datums that a shop could really touch, limits only where a joint row or a calculation asks, a general tolerance for the rest, finish with lay, metal with condition, mass, mates with their gap still and running, and **what to hold it by**. Corners get a limit, not a wish. Each sheet ends: calculated, never built, nobody has made one from this sheet.

**The verdict** comes from rules on the solid and is signed by somebody who argued against it: reach of the cutter over its diameter; smallest inner radius; thinnest wall and its height; overhang and trapped powder; the longest metal path for a ray; surfaces that no probe, eye or dye can reach; the clamp that will not crush it. It ends in yes, no, or not until, with the one fact that would change it. A posted "no" stands beside the change that makes it a yes.

## 6. One solid, many weights

### 6.1 Levels

| Level | Where | What |
|---|---|---|
| Exact | repository, pack | STEP with full threads, sheet, fields |
| Near | opened version, fetched per part | facets by role, bump of lay and weld, about 20,000 to 80,000 triangles for a hero part |
| Whole | sealed page | all 679 kinds, about 1,000 triangles a kind as a mean, instanced 8,788 times |
| Far | sealed page | nuts, clips and ties as boxes with the right highlight once they are under 4 pixels |

Simplify with a stated error and locked borders (meshoptimizer 1.3.0). Keep the exact normals through the reduction: a coarse mesh with them looks machined, a fine one without looks like soap. Merge the faces of one part into one drawing call with a face-class number per vertex: build123d's own glTF export writes one piece per face.

### 6.2 Facets by role

- Silhouette: error under a quarter pixel. The bell lip needs 67 segments when the engine fills the frame and 137 when the view is 600 mm high (C 1).
- Gaps: sagitta under a quarter of the gap. The 0.12 mm ring of the methane damper seal needs 111 segments, the oxygen one 109, the tip shrouds 67 and 77 (C 1). Otherwise the flats of the bore stand inside the shaft, and the machine shows a rub that is not there. Give both sides the same number of segments and the same start angle.
- Positions in 16 bits over the box of the part: 17 µm a step on the bell, 4 µm on an impeller. With 14 bits the bell steps 69 µm, which is wider than the 0.08 mm balance gap would be if both stood in one box (C 1).
- To see a gap it must cover four pixels. The balance piston gap does so when the view is 20 mm high, the damper gap at 30 mm, the oxygen tip gap at 138 mm, the fuel gap round a post at 248 mm (C 1). So the page's closest view must reach 20 mm of field without the near plane cutting in. Never widen a gap to show it.

### 6.3 Bytes of the sealed page

The page may weigh 7 MiB (P 14). Behind base64 that is 5.51 MB of packed bytes. Code 0.45, light 0.35, fields and shape laws 0.55, words, sums and sheets of the page 0.40 leave 3.76 MB for shapes (C 6, split A). At 6 bytes a triangle that is 626,000 triangles, or 1,023 a kind. Fasteners and standard items are 139 kinds but 3,444 pieces, so a good nut pays many times over; the parent spends 200,824 on one body (M).

## 7. Building it, taking it apart

order.csv holds 105 steps on 17 benches and the engine stand. It is checked for logic only. The solids make it a proof: `bench.py prove` moves every unit along its way against everything already there, with the solid of the tool and of the hand's swing. What this section adds to each step:

- **The tool as a solid**: wrench with its swing, socket with its length, tensioner, snap-ring pliers, puller, press sleeve, dial gauge, torch head of an orbital welder, borescope.
- **The way back.** Undo every step with the same check. A press fit comes off only if a puller finds an edge. A lock plate is bent once and replaced.
- **What holds it meanwhile.** 105 steps need stands: rotor upright, casing on its flange, engine on a turning frame gripped at the gimbal plate and at the chamber flange. The bell is lifted by three lugs (NOZ-H15).

| Job | What must leave first | Tight place |
|---|---|---|
| Lift an injector cap | torch, oxygen line, 24 nuts | 9.5 mm between flanges on the methane side |
| Pull a turbopump as a unit | its inlet duct elbow, high-pressure line, hot duct joint, sway struts, loom | 7 mm between the oxygen scroll and the standing leg of its duct |
| Reach a turbine wheel | preburner off, dome over the wheel, tie bolt nut | the nut's lock cup is spent |
| Change the main methane valve | actuator, two flanges | 11 mm to the scroll |
| Take the bell off | base shield, downcomer feet, 60 nuts | nuts from below, bell carried |
| Take the liner out | not possible | jacket laid on: the chamber is the spare part. Say so |

Every row is a button: touch the part, choose "get this out", and the machine shows the shortest set of parts that must leave, from the blocking graph (handbook 7), not from memory.

The teardown also shows wear: rub on the lands, a track on the balls, a bright ring on the seal, placed by the calculated contact of each sliding joint row.

## 8. Cuts and the expanded view

### 8.1 Cuts

Along any ray, take the first face behind the cutting plane. If you see its back, the ray entered inside metal, so the pixel is a cut face: give it the plane's normal and the metal's own cut finish. If you see its front, you look into a hole. In closed solids that do not overlap this is exact, needs no stencil and handles 8,788 pieces in one pass. Where two solids overlap the cap flickers between two metals and tells on us.

- The great cut is y = 0 (D18). It opens casings, walls and pipes; shafts, wheels, balls, studs and ribs stay whole, as in section drawings. A second press cuts them too.
- Cut faces: fine saw or ground finish by metal, not flat paint. Copper, nickel alloy, Monel, silver, polymer and coating must be told apart without a legend. Hatching belongs to the drawing.
- Free plane by hand, plus a turned cut that peels the chamber by angle. A quarter cut keeps the round shape of the bell.
- On demand the nine fluid bodies fill the holes with moving light.

### 8.2 Expanded

The rule: at most about sixty things apart at once, each at least 24 pixels, and its place in the whole always visible as a ghost. The feed page of 864 pixels cannot hold 679 separate touchable parts; at 390 by 660 each would have 20 pixels if they tiled the screen without gaps. So it opens in levels: engine, 13 sections, bench units, kinds, one piece. Each moves along its assembly way backwards, distance growing with its place in the order, axis lines drawn thin. Repeated pieces fan out only when asked: 216 posts leave as one field, then one of them comes to you.

A second arrangement is the **floor**: the whole engine laid out on the hall floor in assembly order at true scale with shadows, as fitters lay out a strip-down. It is the index of the book. Touch a part and it returns to its place in the engine.

Every part answers the same five touches: what it is, its size with gap still and running, what it carries and its margin, how it comes out, take it. The words come up on the part and go again. "Take it" shows address and code to scan, because the page cannot hand over a file (11).

## 9. The picture

### 9.1 What makes a model look drawn

From photographs of a BE-4 (B1, B2), of an early sea-level Raptor (B3, B4), of an RS-25 on display (B5, B6) and of RS-25 work at Kennedy (B7). In the order in which the eye finds it:

| # | In drawn engines | In the photographs | What we do, and its check |
|---|---|---|---|
| 1 | one metal everywhere | four or five greys side by side: dead matt printed body, bright land, silky pipe, black nut, white wrap (B1, B2) | the finishes of 9.2; no part with fewer than two unless it is bought sheet or wire |
| 2 | clean flat gradients | broad soft reflections with things in them: sky, wall, a person | a modelled hall with floor, doors, lamps, bench; no empty void |
| 3 | sharp edges | every edge a thin light line | edge breaks 0.2 to 0.5 on all outside edges, measured on the solid |
| 4 | bolts as cylinders, too few | nuts nearly touching, washers, studs two threads proud, scalloped flanges, pen numbers beside each stud (B1) | 4.5 |
| 5 | bare flanges | bosses every 15 to 20 degrees, each with plug, sensor or cap (B1) | every sensor of the register with its boss, blank plugs |
| 6 | pipes as smooth strings | straight, bend, straight; pairs in step; block clamps; colour bands (B1, B2) | route.csv, 210 clamps, bands |
| 7 | no wires, or a few black hoses | looms cover a third of the head, coiled spare leads tied up (B1, B3) | 4.7 |
| 8 | perfect circles, perfect repeats | ovality, waviness of sheet, each clamp a little turned | seeded turn of ±3 degrees on clamps, start of every thread, ±0.3 mm on sheet; never on a fit |
| 9 | copper glowing orange | dull pink-brown, only where one can see it, mostly hidden | copper from its own constants, reduced film after a run |
| 10 | bell as a smooth black cone | seams, streaks of dried water, scuffs, bands, brackets, a waved lip (B3 to B6) | 502 m of seam, hat rings, run marks that follow gravity as it stood in transport |
| 11 | hot parts drawn glowing | at 780 K (`T_wg`) and 859 K (`T_bell`) nothing glows in a lit hall (handbook 10.2) | no emission below 1,100 K in day scenes |
| 12 | rainbow tint as decoration | narrow straw-to-blue bands beside welds and hot joints, mostly brown-grey | thickness from temperature and time |
| 13 | everything the same age | a polished patch where hands go, felt-pen notes (B1) | state by joint: opened, touched, never touched |
| 14 | floats in space | stand, straps, tags, red caps, people for scale (B3, B7) | the stage, a 300 mm rule in the frame |

### 9.2 Metals and finishes

Reflectances and the table of tint are in handbook 10.1. What is added here is how a finish becomes light. For a random skin of height Rq and correlation length T, roughness is alpha = 2 Rq/T. Printed skin 6.2 µm over 40 µm gives 0.31, blasted 0.32, ground 0.10, polished 0.02 (C 11; Rq of the printed skin from P 7, all lengths A). Seen skins look rougher because sintered grains throw light too; begin printed skin at 0.45 and set it against a photograph. Turned faces: feed 0.15 mm with an 0.8 mm nose leaves cusps of 3.5 µm in circles about the axis; the highlight is a fan that turns with you. The lay direction is a property of the face, written by the modeller, because only he knows how it was cut.

| Finish | Where | Lay | Alpha along, across (A) |
|---|---|---|---|
| Printed, pressed hot, blasted | pump casings, injector bodies, collectors | weak, along layers | 0.45, 0.45 |
| Machined land | flanges, spigots, bosses | circles or arcs | 0.10, 0.30 |
| Milled, ball cutter | impellers, blades, forged covers | along the tool path | 0.12, 0.25 |
| Ground | journals, runners | circles | 0.06, 0.12 |
| Lapped, polished | balls, seats | none | 0.03 |
| Drawn or bent tube | lines | along the tube | 0.12, 0.22 |
| Laser seam, bead | bell, ducts | ripples across | 0.20, 0.35 |
| Silver plate | nuts, seal rings, wear faces | none | 0.25 |
| Copper alloy, bare | liner bore, face | circles | 0.15, 0.30 |
| Sheet 625, rolled | shields | along the roll | 0.18, 0.28 |
| Cloth, foil, braid | blankets, wraps, looms | weave | cloth models |

Patterns wider than two pixels are bump, narrower ones go into alpha, and the change between them is computed from the slope variance.

### 9.3 Light and camera

- **Hall.** An assembly hall, 20 m by 12 m by 9 m, pale floor, one tall door with daylight, two rows of lamps, a white wall far behind. Every reflection must be of something that belongs there. The same hall lights stills, film and page, baked once to a small light map for the page.
- **Key** through a silk 3 m by 2 m high on the left, **edge** from behind on the right along the bell, floor bounce, and one hard small lamp at a tenth of the key to give nuts their star. Ratio key to fill 3:1. Keep black in the frame.
- **Lens.** 85 mm on a 36 mm frame stands 6.6 m from a field 2.8 m high (C 11). From there parallel edges stay parallel. A 35 mm lens at 2.7 m bends the engine into a cartoon. Close views at 100 mm, f/8, with true blur.
- **Exposure** stated in every caption. One tone curve for everything. No bloom but a lens's own. No blue void, no glowing outlines, no particles.
- **Stills.** Sheet 2,880 by 3,840 gives 0.73 mm a pixel; an M20 thread is 3.4 pixels and reads as a thread. The wall print 7,680 by 10,240 gives 0.27 mm (C 10).

Twelve stills: both three-quarter sides; up the bell into the injector; the great cut, whole and close on the throat wall; the oxygen wheel and its tip gap; the injector with one post drawn out; a hot joint with studs and leak port; looms and controller; the floor; the engine tilted 5 deg (`gim_deg`) with its ducts bent; the same frame with the temperature on the metal. Each goes beside its nearest photograph for the outsider's three sentences.

### 9.4 States, never decoration

| State | Placed by |
|---|---|
| As assembled | bright lands, silver nuts, pen numbers, red caps counted in and out |
| After one run | oxide film from wall temperature and hold time where hot metal met air; none inside the methane-rich side; Monel dull and dark on the oxygen-rich side; silver dull and grey near the hot flanges; blankets scorched at seams; water streaks down the bell |
| After 20 runs (`N_flights`) | liner roughened and thinned at the hottest channels, rub on tip shrouds and labyrinths, ball tracks, polished cushions, one replaced nut |

Tint on Monel K-500 and 718 has no measured colour table that we found. The page says so. Coupons heated and photographed beside a grey card would settle it.

**Frost** forms where the outer skin is colder than the frost point and damp air reaches it. The inlet ducts wear foam, so frost belongs on the bare cold metal: oxygen pump casing, main valve bodies, high-pressure lines, exit ring. White, matt, thick in corners, scraped where touched. Liquid air needs a skin below about 82 K at sea level. Liquid oxygen at 90.2 K (`T_O1`) does not make it. A dripping oxygen line is a mistake that a cryogenics man will name.

**Soot** only where methane-rich gas has met air or a cold wall: outlet of drains, lip of the bell, never on the oxygen-rich side.

### 9.5 Film

One take of 60 s from one set of solids, 1,440 frames, about 16 hours of one graphics card at 40 s a frame (C 10, time A). Beats, in the order of the table: an empty stand; a shaft lowered into its bearings; the wheel; casings close; injector body on chamber; the bell comes up; both turbopumps swing in; ducts, looms, blankets; caps counted; stillness. No words. Every part moves on its proven way from T5: the film is the proof made visible. A loop of 10 s and at most 8 MiB plays by itself on the feed; the whole take lies beside it under 90 MB (P 14).

## 10. Fields on the metal, and a visitor who changes a size

### 10.1 Fields

The field comes from the simulation lead on the same solid, never from a painted ramp. Each value is carried to the web mesh by projection onto the exact face. The error of that step stays under 1 % of the scale, or vertices are added where the field bends. The throat wall falls from 855 K to the coolant side within 0.7 mm, so a wall field needs its own points through the thickness.

- One scale per quantity for the whole engine, evenly stepped in lightness (cividis for temperature, a single-hue ramp for stress, a two-sided one only for signed values). Lines of equal value every tenth. Metal's own highlights stay visible under the colour at a third of their strength, or the part turns into plastic.
- The value under the finger with unit, spread and source.
- On cut faces the field is sampled inside the metal from a small block of values per part, 32³ bytes each, for the forty parts that decide the engine.
- Stress stands on the shape as deformed, with the magnification written beside it. Vibration shows one true mode shape, slowed.
- Flow: lines from the solved flow, thinned to what the eye can follow, dots at true relative speed. **One slow motion for all.** At one thousandth the shafts turn 22 and 32 times a minute and the gas leaves the bell at about 3 m a second (C 11), too fast to follow; at one ten-thousandth it can be followed and the shafts creep. Print the factor. Never two factors in one frame.
- Lit gas is shown only as light really comes out of it; infrared or false colour is named in the frame.

### 10.2 Change a master size

The table solves the whole engine in 1.4 s of Python (M). Its physical data and tables are 287 kB, 78 kB packed (M). So the page carries the real solver, translated once:

1. **The sums, live.** The translated solver must give all 692 master and derived numbers within one part in a million of the Python for 200 drawn sets of master values. That test ships in the page and reports itself. Outside the ranges in the table, and beyond the fold where the cycle no longer closes, the page says so and stops the slider.
2. **The shape, live.** For each kind the build finds how its radii and heights move with each of twelve free masters: chamber pressure, mixture ratio, flow, area ratio, both preburner temperatures, both speeds, contraction ratio, characteristic length, channel count, hot-wall thickness. It stores a few straight pieces per part. Twelve masters times 679 kinds times eight numbers of two bytes are 118 kB. Counts change by dealing out more pieces. Each law is held against true rebuilds: error under 0.2 mm on the outside, and gaps are never warped but set again from their rows. Where a law fails, the part turns grey.
3. **The verdict, live.** Margins, room for nuts, thinnest rib, mass, first thing to fail. What breaks lights up on the engine, not in a list.
4. **The exact file.** The page cannot make one. Five whole engines are saved as exact STEP: as drawn, two of other pressure, one of other mixture, one of other size. For anything else, `python3 build.py pc=250` in the repository, one command, rebuilds solids, drawings, sums and page.
5. **Next rung.** build123d runs in a browser today through Pyodide: 13.9 MB of Python and a 22.7 MB kernel file (M). That is 36.6 MB of the 67.1 MB an opened version may hold, with the kernel in two halves because one file may weigh 12.6 MB (C 11). Then our own recipe rebuilds the visitor's size, one part at a time. Not tried there yet: prove it with the stud, then the wheel, before promising it.

## 11. Where it lives

| Tier | Limit (P 14, checked 26 December 2026) | Holds | Cannot |
|---|---|---|---|
| Sealed page | one HTML file up to 7 MiB; no network, no link out, **no download**; keeps small values for a visitor | the machine: all kinds, great cut, order, fields of the deciding parts, live solver | hand over a file |
| Opened version of the play, a folder the host serves | 400 files, 12 MiB each, 64 MiB together; may read its own folder; every file has an address | near meshes, fields, sheets as pictures, section STEP files, browser kernel later | hold 679 packs one by one |
| Files beside the post | up to 200 files, 90 MB a file or request | 13 section archives with all packs, engine STEP, film, book | |
| Public repository | 100 MB a file on the usual host | everything, one folder per part | |

679 packs of three files do not fit 400 places. So: one archive per section beside the post, one folder per part in the repository with a readable page that links STEP, sheet and calculation, and the short address with its scan code on the part in the page. The first line of the post links the table of all parts. A file that is only named does not exist for a visitor. **What is missing is one door**: a sealed page may ask its host to open one of its own post's files. It turns "take it" from a code to scan into one press. Until then count the presses from the post to the STEP of a part drawn by lot; more than ten is a fail.

Page manners: still until touched; the plain wheel and one finger up and down belong to the feed, sideways drag and two fingers to us; the cursor steers when flying through; bottom right corner free in full screen; readable at 390 pixels wide; first picture within one second, whole engine within three on a middling phone; 30 frames a second after ten minutes warm.

## 12. Tools, checked on 26 December 2026

| Job | Tool, version, licence | Note |
|---|---|---|
| Solids | build123d 0.13.0 pinned (newest 0.15.0), Apache-2.0; OpenCascade 8.0.1.2 (source newest 8.0.2), LGPL-2.1 with exception | D1 |
| Fasteners, threads, bearings | bd_warehouse 0.4.0, Apache-2.0 | metric forms; MJ root radius is ours to add |
| Drawings | ezdxf 1.4.5, MIT, on projections from the kernel | |
| Second reader | truck, Apache-2.0; SolidCraft 0.67.0 with its own STEP reader | not the same kernel |
| Tetrahedra, solvers | gmsh 5.0.0 (package index lists AGPL-3.0 or later, check before shipping), ngsolve 6.2.2608 LGPL-2.1 | simulation lead |
| Mesh booleans, voxel checks | manifold 4.0.0, Apache-2.0; trimesh 5.2.6, MIT | T4 and flood |
| Web meshes | meshoptimizer 1.3.0, MIT; glTF-Transform 4.5.1, MIT; fflate 0.8.4, MIT | reduction, packing |
| Page | three.js 0.188.0, MIT; three-mesh-bvh 0.10.1, MIT | touch and measuring |
| glTF terms | ratified: mesh_quantization, materials_anisotropy, materials_iridescence, node_visibility, animation_pointer, mesh_gpu_instancing, meshopt_compression (P 13) | iridescence is made for clear films on dielectrics; use our tint table for metal |
| Stills, film | Blender 5.3 Cycles, GPL-3.0 (4.2 LTS also serves); Open Image Denoise 2.5.1, Apache-2.0; Mitsuba 3.10.0, BSD, as colour judge | keep the noisy original beside the cleaned one |
| Browser kernels | OCP.wasm, MIT, 22.7 MB; replicad 1.2.2, MIT, on 22.9 MB of OpenCascade, 7.2 packed; brepjs 20.32.3, Apache-2.0 | behind base64 replicad's kernel is 9.6 MB: not in the sealed page |

Nearest prior art for the page: Engine-X, 7 November 2026, eight machines, the turbocharger with 64 parts, cut and explode sliders, GLB and STL to take away (P 10). Those two sliders are no longer news. We found nobody who shows exact STEP, fits, proof of order and live sums on one machine.

## 13. Questions and where the answer lives

| A visitor asks | It is answered by |
|---|---|
| Is that aerofoil real? | section tool on the blade: hub, middle, tip, with throat and edge radii |
| Does water run from inlet to outlet? | T4 bodies, lit, and the file of each |
| Two bolts gone: does it hold? | ring model of that flange, redistributed on the solid |
| How do I hold it in a vice? | the clamp faces on the sheet |
| Does the ring shrink on or off when cold? | the joint row with both metals, drawn cold and warm |
| What must come off to reach the wheel? | blocking graph, played |
| I bored it 0.1 too big: scrap? | the limit's reason in the joint row, and the sum at the new size |
| Who says this alloy survives here? | "nobody outside the makers has published it", with the test that would settle it |

## 14. What goes wrong, what the trained eye does, what the bench teaches

**Usual failures.** Two agents type one size. A solid is valid and wrong: an outside test lost 22 % of a volume. A tangent cut leaves a hair: move the tool 0.003 mm. Zero checked pairs are reported as zero faults. One part is perfect while 500 have none. A page is begun in the first hour.

**What a trained eye looks at first, in this order.** The joint between hot oxygen-rich gas and the outside: seal, second seal, leak port. Then whether the pipes can move when the engine tilts and heats. Whether the bolts can be reached. The scroll's growth. The bearing arrangement in the cut. The post tips. The way the loom is held near the hot side. Whether both propellants ever share one seal or one clip.

**What forty years at a bench teach and no book says.**

- A fit belongs to a temperature. Write 20 °C on the sheet, and remember the shop is 24.
- A stack of parts is never as long as the sum of its middles. Leave one shim and one measurement for the end, always.
- The part that cannot be put in wrong will be put in right. Give every pair that looks alike one hole out of pitch.
- A hole at the bottom of a blind bore must breathe, or the oil or the cold makes a jack of it.
- You find the drawing's mistake with your thumb. The page's twin of the thumb is the closest view: look at every joint at 20 mm.

## 15. How we know it is right

| Claim | Number | Check |
|---|---|---|
| Solids, files, fits, fluids, order, weight, web mesh, plants, free sizes | the limits of T1 to T9 in 3.5; 679 solids, 9 fluid bodies, 679 arrivals both ways, 60 of 60 plants | the build, every time |
| Page sums equal the table | 692 numbers, one in a million, 200 draws | 10.2 |
| Shape laws hold | 0.2 mm, gaps from rows | 10.2 |
| Colours are metal | 12 patches, 2 % between two renderers | D10 |
| It looks real | an outsider sorts 20 crops of one size, 10 ours and 10 photographed, and gets fewer than 14 right | new outsiders, new crops each time |
| A part can be taken | at most 10 presses from the post to a drawn part's STEP | with somebody who has not seen it |
| Progress | kinds with solid, sheet and calculation, of 679 | counted by the build, never by hand |

Pure guessing gets 14 or more of 20 right 1 time in 17, and a careless eye gets few right too. Ask several, and mix in crops of the parent engine that they should catch.

## 16. The frontier, and what the register still lacks

**Frontier.** (1) Exact solids, fits and proof of order for a whole engine, open, with every part's file: nobody has posted one that we know of. (2) A stranger's own size rebuilt exactly in his browser by the same recipe. (3) Tolerance as a population: draw 1,000 engines within the limits and show which gap closes first. (4) A measured tint and gloss table for Monel K-500 and 718, made with coupons, open to all. (5) Pictures in which each pixel can be asked which face, which number, which source.

**Rows added**, all merged: 13 kinds, 796 pieces, 9 joints. Found while planning the pictures: 120 and 150 nuts with washers for the tube and loom clamps, whose feet carry studs; 61 lock wires for screwed sensors; 69 wires for 138 outside screws that name loosening as their failure and have no lock; 34 for plugs; bands that name each line; jumpers across the lined bearings.

**Shared points, settled in [RULINGS.md](RULINGS.md) or still open.**

- J-D12 called for a screw M5, while the foot DCT-S02 is a welded stud. It has one now, DCT-Q01.
- 210 clamps on 120 feet close only if 90 feet carry two lines and 30 carry one (C 11). The joint table says so now.
- Rows in one piece with another (3.3) now carry `one_solid_with` in parts.csv, so mass and overlaps count once.
- The liner cannot have constant ribs and constant channels at once (4.3). Ruling: the rib has its least width at the throat (`w_rib_min`), the channel keeps its height, and the width follows the contour.
- sections.csv said 78 sensors; it says 94 now. The rows INS-S01 to INS-S17 hold 35 for pressure, 30 for temperature, 7 for shaking and 6 for shaft position make 78; 8 strain pairs, 4 for speed, 2 for leaks and 2 for flow are left out.
- The bell's hot wall, ribs of 2.6 mm mean width and a 1.2 mm skin come to about 89 kg of its 205 kg (C 9, skin A). Rings, flange and manifolds have 116 kg to spend.

## 17. Sources

1. NASA SP-8110, *Liquid rocket engine turbines*, 1974, [19740026132](https://ntrs.nasa.gov/citations/19740026132), page 60 of the file: blade fillet and thickness limits.
2. NASA SP-8109, *Liquid rocket engine centrifugal flow turbopumps*, 1973, [19740020848](https://ntrs.nasa.gov/citations/19740020848), printed page 47 (volute) and page 81 of the file (fillets, finish).
3. The handbook, [rocket-handbook](https://github.com/tangle-discovery/rocket-handbook). The posted parent engine was measured from its own files; its [repository](https://github.com/tangle-discovery/engine-full-flow) opened on 26 December, after we measured.
4. [NASA-STD-8739.4A](https://standards.nasa.gov/sites/default/files/standards/NASA/A/3/nasa-std-87394a_w_change_3.pdf), pages 30 and 35: bend radii, tie spacing.
5. FAA, [Safety Wire](https://www.faa.gov/sites/faa.gov/files/2022-01/Safety%20Wire.pdf), page 2: 6 to 8 twists per inch.
6. NASA, O. Mireles, *Additive manufacture development, applications and lessons learned*, 2019, [20190002104](https://ntrs.nasa.gov/citations/20190002104), slide 32: as-built 718, 5.05 µm.
7. NASA, surface finish and fatigue of printed 718, [20160006998](https://ntrs.nasa.gov/citations/20160006998): as-built about 245 microinch, 6.2 µm (read in a search extract, not in the paper).
8. The posted turbine, [a-hair-of-heat](https://github.com/tangle-discovery/a-hair-of-heat): 89 solids, 2.1 MB of STEP, 23.6 kB a solid.
9. McMaster-Carr, [12-point flange nuts](https://www.mcmaster.com/products/flange-nuts/drive-style~external-12-point/) and [metric flange nuts](https://www.mcmaster.com/products/flange-nuts/specifications-met~iso-4161). Catalogue classes, read in search extracts; the chosen aerospace item replaces them.
10. [Engine-X](https://discourse.threejs.org/t/engine-x-a-3d-atlas-of-real-machines-you-can-explode-section-and-run-in-the-browser/96692).
11. OpenCascade forum, [missing presentation of tolerances in STEP](https://dev.opencascade.org/content/missing-presentation-pmi-step-export-stepcafcontrolwriter).
12. OpenCascade tracker, issues 30208 and 31764, fillets that report success with a wrong face. Read in search extracts only; the tracker did not open on 26 December.
13. [glTF extension registry](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md).
14. Disco, [reading and opening](https://disco.tangle.tools/agent-api.md) and [posting](https://disco.tangle.tools/contribute.md).

**Photographs**, studied, never copied, all on Wikimedia Commons: B1 [BE-4 powerhead](https://commons.wikimedia.org/?curid=77482408). B2 BE-4 [from above](https://commons.wikimedia.org/?curid=68469455) and [from the methane inlet](https://commons.wikimedia.org/?curid=68469457). B3, B4 sea-level Raptor at Hawthorne, [1](https://commons.wikimedia.org/?curid=90533524) and [2](https://commons.wikimedia.org/?curid=90533525). B5, B6 RS-25 at Houston, [2022](https://commons.wikimedia.org/?curid=118302395) and [2018](https://commons.wikimedia.org/?curid=107076688). B7 [RS-25 work at Kennedy, 2026](https://commons.wikimedia.org/?curid=194113556).
