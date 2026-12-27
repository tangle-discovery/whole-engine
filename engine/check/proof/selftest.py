"""Cases with known answers. Each was once got wrong, by this tool or by a crew.

A case is a small machine, its rows and steps, and what has to be said about it: the words the refusals begin with, and
for what cannot be judged, a piece of the sentence that has to name it. Add a case before you change a rule."""
import numpy as np

from proof import partcases
from proof.joints import spread
from proof.order import settings
from proof.prove import Proof
from proof.rays import Solids
from proof.shapes import arc, block, disc, gear, join, moved, ring, sphere

UP, DOWN = [0, 0, 1], [0, 0, -1]
CODE = 10                   # a refusal begins with its code, this wide
DRIVER = dict(name='driver', r=3, length=60, handle_r=12, handle_length=80)
SPANNER = dict(name='13 mm spanner', spanner=70, width=14, thick=4, swing=60)


def row(kind, *pieces, **fields):
    return dict(kind=kind, pieces=list(pieces or [kind]), **fields)


def held(to, by='glued', **fields):
    return dict(held=dict(to=[to], by=by, **fields), tool='a jig')


def step(*add, way=None, **fields):
    return dict(add=list(add), **({'way': way} if way else {}), **fields)


# ---------------------------------------------------------------- one body past another
def ray_cases():
    bolt = ring([(0, -30), (4, -30), (4, 0), (7, 0), (7, 5), (0, 5)])
    plate = ring([(4.3, -20), (20, -20), (20, 0), (4.3, 0)])
    shaft, bore = disc(0, 10, 0, 100), disc(10, 20, 20, 80)
    collar = ring([(0, 0), (10.8, 0), (10.8, 5), (10, 5), (10, 100), (0, 100)])
    puck, sheet = disc(0, 5, 0, 10), disc(0, 50, 500, 500.5)
    yield 'a bolt out of its hole, head first', bolt, plate, UP, None, False
    yield 'the same bolt the other way', bolt, plate, DOWN, None, True
    yield 'a shaft in a bore of its own size', shaft, bore, UP, None, False
    yield 'a collar 0.8 too wide', collar, bore, UP, None, True
    yield 'a thin sheet far off', puck, sheet, UP, None, True
    yield 'the same sheet, a short move', puck, sheet, UP, 400., False
    yield 'the same sheet, just reached', puck, sheet, UP, 491., True


# ---------------------------------------------------------------- ways in
def ways_in():
    cup = join([block((-20, -20, -10), (20, 20, 0)), block((-20, -20, 0), (-6, 20, 10)),
                block((6, -20, 0), (20, 20, 10)), block((-6, 6, 0), (6, 20, 10)),
                block((-20, -20, 10), (20, 6, 14)), block((-6, -20, 0), (6, -10, 3))])
    pieces = dict(cup=cup, slide=block((-5.9, -5.9, 0), (5.9, 5.9, 6.5)))
    rows = [row('cup'), row('slide', moves='slides out')]
    for name, way, refused in (
            ('under a lip and over a sill: in, then down', [[0, 1, 0], [0, 0, -1, 3.2]], []),
            ('the same, lifted too high', [[0, 1, 0], [0, 0, -1, 4]], ['BLOCKED']),
            ('the same, straight in', [0, 1, 0], ['BLOCKED']),
            ('the same, straight down', DOWN, ['BLOCKED'])):
        yield name, pieces, rows, [step('cup'), step('slide', way=way)], refused


def drawn_a_little_into_each_other():
    """A drawing made by hand has parts that stand 0.1 in each other. That is refused as OVERLAP, and bars no way in."""
    walls = [block((-14, -20, -5), (14, 20, 0)), block((-14, -20, 0), (-10, 20, 30)), block((10, -20, 0), (14, 20, 30))]
    lip, motor = block((9, -20, 25), (10, 20, 30)), block((-10.1, -20, 0), (10.1, 20, 15))
    rows, steps = [row('bracket'), row('motor', moves='lifts out')], [step('bracket'), step('motor', way=DOWN)]
    drawn = dict(bracket=join(walls), motor=motor)
    yield 'a motor 0.1 too wide a side for its bracket', drawn, rows, steps, ['OVERLAP']
    drawn = dict(bracket=join([*walls, lip]), motor=motor)
    yield 'the same bracket with a lip 1 mm deep above it', drawn, rows, steps, ['BLOCKED', 'OVERLAP']
    yield ('a puck 0.1 into the underside of a plate, brought through the plate',
           dict(bracket=block((-20, -20, 0), (20, 20, 5)), motor=disc(0, 10, -5, .1)), rows,
           [steps[0], step('motor', way=DOWN, by_hand='a finger')], ['BLOCKED', 'FLOATS', 'OVERLAP'])
    pin, plate = join([disc(0, 1.5, 4, 20), disc(0, 3, 20, 23)]), block((-20, -20, 0), (20, 20, 20))
    rows = [row('plate'), row('pin', moves='pulls out')]
    steps = [step('plate'), step('pin', way=DOWN)]
    yield 'a pin whose hole is not drawn', dict(plate=plate, pin=pin), rows, steps, ['OVERLAP']
    buried = dict(plate=block((-20, -20, 0), (20, 20, 40)), pin=disc(0, 1.5, 4, 20))
    yield 'a pin drawn inside the solid plate', buried, rows, steps, ['BLOCKED', 'FALLS', 'FLOATS', 'OVERLAP']
    shelf = join([plate, block((-20, -20, 30), (20, 20, 35)), block((15, -20, 20), (20, 20, 30))])
    yield 'a pin whose hole is not drawn, under a shelf', dict(plate=shelf, pin=pin), rows, steps, ['BLOCKED', 'OVERLAP']


def ways_that_turn():
    tray = join([block((-40, -8, 0), (40, 8, 3)), block((-40, -8, 3), (-37, 8, 30)), block((37, -8, 3), (40, 8, 30)),
                 block((-40, -8, 30), (-15, 8, 33)), block((15, -8, 30), (40, 8, 33)),
                 block((-37, 5, 3), (37, 8, 30)), block((-37, -8, 3), (37, -5, 30))])
    lean = lambda x, z, degrees: dict(at=[x, 0, z], turn=[0, 1, 0, -degrees])
    tilt = [lean(2.5, 80, 60), lean(2.5, 22.2, 60), lean(-9.5, 14.8, 35), lean(-12, 15.5, 16)]
    rows, bar = [row('tray'), row('bar', moves='lies in the tray')], block((-25, -4, 3), (25, 4, 6))
    turns = 'a way that turns'
    yield ('a 50 mm bar through a 30 mm mouth, straight', dict(tray=tray, bar=bar), rows,
           [step('tray'), step('bar', way=DOWN)], ['BLOCKED'])
    yield ('the same bar, tilted in', dict(tray=tray, bar=bar), rows,
           [step('tray'), step('bar', poses=tilt)], [], turns)
    long_bar = block((-35, -4, 3), (35, 4, 6))
    yield ('a 70 mm bar, which no tilting brings in', dict(tray=tray, bar=long_bar), rows,
           [step('tray'), step('bar', poses=tilt)], ['BLOCKED'])
    table = join([disc(0, 70, -5, 0, (22, 0, 0)), disc(0, 3.95, 0, 22), disc(0, 3.95, 0, 22, (44.2, 0, 0))])
    pair = dict(table=table, a=gear(20, 2, 20, twist=.6, layers=12),
                b=gear(24, 2, 20, (44.2, 0, 0), .5, twist=-.5, layers=12))
    rows = [row('table'), row('a', moves='turns'), row('b', moves='turns')]
    helix = [dict(at=[0, 0, 25], turn=[0, 0, 1, float(np.degrees(-.5 * 25 / 20))], about=[44.2, 0, 0])]
    before = [step('table'), step('a', way=DOWN)]
    yield 'a helical wheel pushed straight in', pair, rows, [*before, step('b', way=DOWN)], ['BLOCKED']
    yield 'the same wheel, turning as it meshes', pair, rows, [*before, step('b', poses=helix)], [], turns
    lugs = [moved(block((16, -2, 8.05), (19.9, 2, 11.95)), 'z', 90 * k) for k in range(4)]
    claws = [moved(block((17, -2, 4), (20.6, 2, 7.95)), 'z', 90 * k) for k in range(4)]
    lock = dict(cup=join([disc(20.05, 24, 0, 20), *claws]), cap=join([disc(0, 16.5, -4, 12), *lugs]))
    eighth = dict(turn=[0, 0, 1, 45], about=[0, 0, 0])
    rows, twist = [row('cup'), row('cap', moves='turns out')], [dict(at=[0, 0, -30], **eighth), eighth]
    yield 'a bayonet cap pushed straight in', lock, rows, [step('cup'), step('cap', way=UP)], ['BLOCKED']
    yield ('the same cap, an eighth of a turn', lock, rows,
           [step('cup'), step('cap', poses=twist)], [], turns)


def a_piece_pulled_aside():
    cheeks = [disc(3.1, 10, x, x + 4, sides=48) for x in (-10, 6)]
    frame = join([moved(cheek, 'y', 90) for cheek in cheeks] + [block((-14, -10, -14), (14, 10, -10.2))])
    pieces = dict(frame=frame, stem=moved(disc(0, 3, -20, 30), 'y', 90), pinion=moved(disc(3.1, 9, -4, 5), 'y', 90))
    rows = [row('frame'), row('stem', moves='slides'), row('pinion', moves='turns on the stem')]
    first = [step('frame'), step('stem', way=[-1, 0, 0])]
    yield 'a pinion past a stem that is in the way', pieces, rows, [*first, step('pinion', way=DOWN)], ['BLOCKED']
    out = dict(stem=[40, 0, 0])
    yield ('the same with the stem drawn out and put back', pieces, rows,
           [*first, step('pinion', way=DOWN, aside=out, by_hand='tweezers')], [])
    yield ('the stem drawn out too little', pieces, rows,
           [*first, step('pinion', way=DOWN, aside=dict(stem=[10, 0, 0]), by_hand='tweezers')], ['BLOCKED'])


# ---------------------------------------------------------------- screws, tools, and what turns with the screw
def screws():
    bolt = ring([(0, -30), (4, -30), (4, 0), (7, 0), (7, 5), (0, 5)])
    pieces = dict(plate=disc(4.2, 20, -20, 0), bolt=bolt, nut=disc(3.5, 7, -26, -20))
    steps = [step('plate', id=1), step('bolt', way=DOWN, id=2), step('nut', way=UP, id=3)]
    rows = [row('bolt', tool=dict(name='driver', r=5, length=60, handle_r=15, handle_length=80)), row('plate'),
            row('nut', thread=dict(into=['bolt'], depth=.5), tool=dict(SPANNER, spanner=60, thick=6))]
    yield 'plate, bolt, nut', pieces, rows, steps, []
    yield 'the nut forgotten', pieces, rows, steps[:2], ['LOOSE', 'NEVER']
    yield ('turned over before the nut is on', pieces, rows, [steps[0], dict(steps[1], down=UP), steps[2]], ['FALLS'])
    walled = dict(pieces, wall=disc(9, 12, -40, -20))
    yield ('a wall round the nut leaves a spanner no swing', walled, [*rows, row('wall', **held('plate'))],
           [steps[0], step('wall', way=UP), *steps[1:]], ['NO ROOM'])
    covered, lid = dict(pieces, lid=disc(0, 30, 5, 7)), [*rows, row('lid', moves='lifts off')]
    yield 'a lid over the bolt, last', covered, lid, [*steps, step('lid', way=DOWN)], []
    yield ('the lid before the bolt', covered, lid, [steps[0], step('lid', way=DOWN, by_hand='a finger'), *steps[1:]],
           ['BLOCKED', 'NO ROOM', 'SPINS'])


def screws_nobody_can_turn():
    roof = join([block((-40, -40, 25), (40, 40, 30)), block((30, -40, 0), (40, 40, 25))])
    pieces = dict(plate=disc(4.0, 40, -20, 0), cover=roof,
                  screw=ring([(0, -19), (4.5, -19), (4.5, 0), (7, 0), (7, 5), (0, 5)]))
    steps = [step('plate'), step('cover', way=DOWN), step('screw', way=[[1, 0, 0], [0, 0, -1, 19.5]])]
    rows, thread = [row('plate'), row('cover', **held('plate', 'welded'))], dict(into=['plate'], depth=.5)
    named = 'a screw under a roof 20 mm above its head'
    yield named, pieces, [*rows, row('screw', thread=thread, tool=DRIVER)], steps, ['NO ROOM']
    yield named + ', no tool named', pieces, [*rows, row('screw', thread=thread)], steps, ['NO TOOL']
    glued = row('screw', held=dict(to=['plate'], by='M9, 12 N m'))
    yield named + ', called "held"', pieces, [*rows, glued], steps, ['NO JOINT', 'NO TOOL']
    arm = join([block((-30, -30, -10), (30, 30, 0)), block((-30, -30, 0), (-22, 30, 40)),
                block((-30, -30, 40), (30, 30, 50)), disc(0, 6, 0, 12)])
    ram = dict(name='press', r=10, length=60)
    yield ('a bush pressed on under a closed arm', dict(frame=arm, bush=disc(6., 10, 0, 12)),
           [row('frame'), row('bush', held=dict(to=['frame'], by='pressed', press=.03), tool=ram, undo=False)],
           [step('frame'), step('bush', way=[[-1, 0, 0], [0, 0, -1, 12.5]])], ['NO ROOM'])


def what_turns_with_the_screw():
    hexagon = join([disc(0, 4, -30, 0), disc(0, 7, 0, 5, sides=6)])
    cap = join([disc(0, 18, 5, 9), disc(16, 18, 0, 5)])
    pieces = dict(plate=disc(4.2, 20, -20, 0), bolt=hexagon, cap=cap, nut=disc(3.4, 7, -26, -20))
    rows = [row('plate'), row('bolt', tool=SPANNER, turns='only the nut stops it'), row('cap', **held('plate')),
            row('nut', thread=dict(into=['bolt'], depth=.6), tool=dict(SPANNER, thick=5))]
    plate, bolt, cap, nut = step('plate'), step('bolt', way=DOWN), step('cap', way=DOWN), step('nut', way=UP)
    yield 'a cap over the bolt head, then the nut', pieces, rows, [plate, bolt, cap, nut], ['SPINS']
    yield 'the nut first, a spanner on the head', pieces, rows, [plate, bolt, nut, cap], []


def threads():
    wide = dict(plate=disc(4.75, 40, -20, 0), lug=disc(4.75, 9, 0, 3), screw=disc(0, 4.5, -19, 5))
    rows = [row('plate'), row('lug', **held('plate')),
            row('screw', thread=dict(into=['plate'], depth=.5), tool=DRIVER)]
    steps = [step('plate'), step('lug', way=DOWN), step('screw', way=DOWN)]
    yield 'a screw in a hole 0.25 too wide', wide, rows, steps, ['FALLS', 'LOOSE', 'NO THREAD']
    yield 'the same screw in its own hole', dict(wide, plate=disc(4.0, 40, -20, 0)), rows, steps, []
    # These three bores fail the thread check in the seated drawing. There is no second obstacle above the bore.
    solid = dict(wide, plate=disc(0, 40, -20, 0))
    yield 'the same screw in metal nobody drilled', solid, rows, steps, ['NO THREAD']
    undrilled = [*rows[:2], dict(rows[2], thread=dict(into=['plate'], depth=4.5))]
    yield 'the row says the whole screw is thread', solid, undrilled, steps, ['NO THREAD']
    beside = dict(wide, plate=disc(4.0, 40, -20, 0, (.6, 0, 0)))
    yield 'a hole beside its screw', beside, rows, steps, ['NO THREAD']


# ---------------------------------------------------------------- what is held, and how
def presses():
    slab, peg = block((0, 0, 0), (50, 50, 20)), block((45, 10, 5), (70, 20, 15))
    for name, to in (('named', 'slab'), ('named with a star', '*')):
        for path, way, refused in (('straight in', [-1, 0, 0], ['BLOCKED', 'NO JOINT']),
                                   ('down, then in', [[0, 0, -1], [-1, 0, 0, 10]], ['NO JOINT'])):
            yield (f'a peg drawn 5 mm into solid metal, {name}, {path}', dict(slab=slab, peg=peg),
                   [row('slab'), row('peg', **held(to))], [step('slab'), step('peg', way=way)], refused)
    pair = dict(plate=block((-30, -30, -5), (30, 30, 0)), wheel=disc(3, 20, 0, 6), pinion=disc(0, 7, 0, 12))
    yield ('a pinion drawn inside its wheel, brought together', pair,
           [row('plate'), row('wheel', **held('plate')), row('pinion', **held('wheel', 'riveted'))],
           [step('plate'), step('wheel', 'pinion', way=DOWN, together='riveted')], ['NO JOINT'])
    yield ('the same pinion with its hole drawn', dict(pair, wheel=disc(7, 20, 0, 6)),
           [row('plate'), row('wheel', **held('plate')), row('pinion', **held('wheel', 'riveted'))],
           [step('plate'), step('wheel', way=DOWN), step('pinion', way=DOWN)], [])


def snaps():
    shaft = ring([(0, 0), (14, 0), (14, 5), (10, 5), (10, 25.2), (9, 25.2), (9, 26.8), (10, 26.8), (10, 40), (0, 40)])
    pieces = dict(shaft=shaft, wheel=disc(10.05, 25, 5, 25), clip=arc(9.05, 13, 25.25, 26.75, 50))
    clip = row('clip', material='spring steel', tool='circlip pliers',
               snap=dict(over=['shaft'], depth=1., strain=.009), turns='a clip may')
    rows = [row('shaft'), row('wheel', turns='runs on the shaft'), clip]
    ring_on, wheel_on = step('clip', way=DOWN), step('wheel', way=DOWN)
    yield 'a snap ring, then the wheel it holds', pieces, rows, [step('shaft'), ring_on, wheel_on], ['BLOCKED']
    yield 'the wheel, then its snap ring', pieces, rows, [step('shaft'), wheel_on, ring_on], []
    closed = dict(pieces, clip=disc(9.05, 13, 25.25, 26.75))
    yield 'the same with a ring that is not open', closed, rows, [step('shaft'), wheel_on, ring_on], ['NO SNAP']
    keyless = [row('shaft'), row('wheel', passes=dict(torque=40, to=['shaft'])), clip]
    steps = [step('shaft'), wheel_on, ring_on]
    yield 'the wheel drives, with no key', pieces, keyless, steps, ['SLIPS']
    silent = [row('shaft'), row('wheel', job='carries 40 N m to the shaft'), clip]
    yield 'the same, and only its job says so', pieces, silent, steps, [], 'free to turn'
    yield ('a clip in the air beside its groove', dict(pieces, clip=disc(10.25, 13, 25.2, 26.7), shaft=ring(
        [(0, 0), (14, 0), (14, 5), (10, 5), (10, 40), (0, 40)])), rows, steps, ['NO SNAP', 'LOOSE'])


def rigid_rings_over_shoulders():
    for name, neck, shoulder, outer, depth in (('8 mm', 10, 18, 26, 8), ('2 mm', 3, 5, 7, 2.2)):
        shaft = ring([(0, 0), (neck * 1.4, 0), (neck * 1.4, 5), (neck, 5), (neck, 25), (shoulder, 25), (shoulder, 40),
                      (0, 40)])
        race = row('race', material='hardened steel', tool='a press', turns='a race may',
                   snap=dict(over=['shaft'], depth=depth, strain=.001))
        yield (f'a hardened ring snapped over a shoulder, {name} a side',
               dict(shaft=shaft, race=disc(neck + .03, outer, 5, 24.95)), [row('shaft'), race],
               [step('shaft'), step('race', way=DOWN)], ['NO SNAP'])


def loads():
    pieces = dict(shaft=disc(0, 10, 0, 40), stop=disc(10, 14, 0, 5), nut=disc(9.4, 18, 5, 15))
    load = dict(torque=2.4, to=['shaft'], by='thread friction')
    for name, more, refused, said in (
            ('a nut that has to pass 2.4 and grips 1.8', dict(holds=1.8), ['SLIPS'], None),
            ('the same nut, gripping 3.1', dict(holds=3.1), [], "the crew's own"),
            ('the same nut, and nobody says what it grips', {}, ['SLIPS'], None)):
        nut = row('nut', thread=dict(into=['shaft'], depth=.6), tool='a peg spanner', passes=dict(load, **more))
        yield (name, pieces, [row('shaft'), row('stop', **held('shaft', 'shrunk')), nut],
               [step('shaft'), step('stop', way=DOWN), step('nut', way=DOWN)], refused, said)
    square = lambda half: ring([(0, 5), (half * 2 ** .5, 5), (half * 2 ** .5, 15), (0, 15)], 4)
    keyed = dict(shaft=join([disc(0, 10, 0, 5), square(6)]),
                 arm=join([block((-20, 6.1, 5), (20, 20, 15)), block((-20, -20, 5), (20, -6.1, 15)),
                           block((6.1, -6.1, 5), (20, 6.1, 15)), block((-20, -6.1, 5), (-6.1, 6.1, 15))]))
    keyed['shaft'] = join([disc(0, 10, 0, 5), moved(square(6), 'z', 45)])
    yield ('an arm on a square carries by its shape', keyed,
           [row('shaft'), row('arm', moves='lifts off', passes=dict(torque=40, to=['shaft']))],
           [step('shaft'), step('arm', way=DOWN)], [], 'by its shape')


# ---------------------------------------------------------------- what falls, tips and springs
def falls():
    tray = join([disc(0, 20, 0, 3), disc(18, 20, 3, 10)])
    screw = ring([(0, -12), (3, -12), (3, -8), (1.6, -8), (1.6, 2.5), (0, 2.5)])
    drilled = join([disc(1.3, 20, 0, 3), disc(18, 20, 3, 10)])
    pieces = dict(tray=drilled, puck=disc(0, 10, 3, 8), foot=disc(1.7, 12, -8, 0), screw=screw)
    rows = [row('tray'), row('puck', moves='lies in the tray'), row('foot', turns='until it is tight'),
            row('screw', thread=dict(into=['tray'], depth=.3), tool=DRIVER)]
    steps = [step('tray'), step('puck', way=DOWN), step('foot', way=UP, by_hand='palm'), step('screw', way=UP)]
    turned_over = [*steps[:2], dict(steps[2], down=UP), dict(steps[3], down=UP)]
    yield 'a tray turned over with a loose puck in it', pieces, rows, turned_over, ['FALLS']
    yield 'the same, and nobody says it is turned over', pieces, rows, steps, [], 'comes in from below'
    table, slab = block((0, 0, 0), (50, 50, 20)), block((48, 0, 20), (250, 50, 30))
    rows, steps = [row('table'), row('slab', moves='lifts off')], [step('table'), step('slab', way=DOWN)]
    yield 'a slab with 2 of its 202 mm on the table', dict(table=table, slab=slab), rows, steps, ['TIPS']
    balanced = block((-60, 0, 20), (100, 50, 30))
    yield 'a longer slab laid over its middle', dict(table=table, slab=balanced), rows, steps, []
    pads = {f'pad{k}': block((60 * (k % 5), 60 * (k // 5), -20), (60 * (k % 5) + 40, 60 * (k // 5) + 40, 0))
            for k in range(20)}
    ceiling = dict(ceiling=block((-20, -20, 0), (320, 260, 10)), **pads)
    rows = [row('ceiling'), row('pad', 'pad*', moves='not glued yet')]
    yield ('twenty steel pads held up by hand', ceiling, rows,
           [step('ceiling'), step('pad*', way=UP, by_hand='a finger')], ['HANDS'])


def springs():
    can = join([disc(0, 20, -3, 0), disc(17, 20, 0, 30)])
    coil = join([disc(12, 15, 3 * k, 3 * k + 2.9) for k in range(10)])
    pieces = dict(can=can, spring=coil, cap=disc(0, 20, 30, 34))
    steps = [step('can'), step('spring', way=DOWN), step('cap', way=DOWN)]
    for name, fields, refused, said in (
            ('a 600 N spring drawn at its pressed length', dict(soft='steel coil', force=600), ['SPRINGS'], None),
            ('the same, with a press', dict(soft='steel coil', force=600, pressed_by='a press'), [], 'soft: steel'),
            ('the same, force only in words', dict(soft='steel coil, 600 N'), [], 'with what force'),
            ('the same, and the row says nothing', dict(moves='sits in the can'), [], 'called a spring')):
        rows = [row('can'), row('spring', **fields), row('cap', **held('can'))]
        yield name, pieces, rows, steps, refused, said
    valve = ring([(0, -14), (18, -14), (18, -10.02), (4, -10.02), (4, 33), (3, 33), (3, 35), (4, 35), (4, 42),
                  (0, 42)])
    collets = join([block((-5.1, -1, 33.05), (-3.05, 1, 34.95)), block((3.05, -1, 33.05), (5.1, 1, 34.95))])
    engine = dict(head=disc(4.02, 40, -10, 0), valve=valve, collets=collets,
                  spring=join([disc(12, 15, 3 * k, 3 * k + 2.6) for k in range(10)]),
                  retainer=join([disc(4.1, 16, 29.6, 33), disc(5.15, 16, 33, 36)]))
    rows = [row('head'), row('valve', moves='opens'), row('spring', soft='steel coil', force=600), row('retainer'),
            row('collets', held=dict(to=['valve', 'retainer'], by='wedged'), tool='tweezers')]
    steps = [step('head'), step('valve', way=UP, by_hand='finger'),
             *(step(name, way=DOWN, by_hand='finger') for name in ('spring', 'retainer', 'collets'))]
    yield 'valve collets with nothing pressing the spring', engine, rows, steps, ['SPRINGS', 'BLOCKED', 'FALLS']


# ---------------------------------------------------------------- groups, gears and the record itself
def groups():
    walls = [block((-30, -30, 3), (-27, 30, 30)), block((27, -30, 3), (30, 30, 30)),
             block((-27, -30, 3), (27, -27, 30)), block((-27, 27, 3), (27, 30, 30))]
    box, core = join([block((-30, -30, 0), (30, 30, 3)), *walls]), disc(0, 20, 3, 25)
    shut = dict(box=box, lid=disc(0, 29, 30, 33), core=core, ball=disc(0, 3, 25, 30))
    rows = [row('box'), row('lid', **held('box')), row('core', moves='slides'), row('ball', moves='rolls')]
    yield ('a closed box and its contents in one step', shut, rows,
           [step('box', 'lid', 'core', 'ball', together='the usual way')], [], 'arrive as one body')
    motor = dict(box=box, lid=disc(8, 29, 30, 33), core=core, knob=disc(0, 6, 25, 40))
    rows = [row('box'), row('lid', **held('box')), row('core', moves='turns'), row('knob', **held('core'))]
    rotor = [step('core', bench='rotor'), step('knob', way=DOWN, bench='rotor')]
    yield ('the lid, then the rotor through its small hole', motor, rows,
           [step('box'), step('lid', way=DOWN), *rotor, step('@rotor', way=DOWN)], ['BLOCKED'])
    yield ('the rotor, then the lid', motor, rows,
           [step('box'), *rotor, step('@rotor', way=DOWN), step('lid', way=DOWN)], [])


def gears_and_bearings():
    table = join([disc(0, 70, -5, 0, (22, 0, 0)), disc(0, 3.95, 0, 12), disc(0, 3.95, 0, 12, (44.2, 0, 0))])
    rows = [row('table'), row('a', moves='turns'), row('b', moves='turns')]
    steps = [step('table'), step('a', way=DOWN), step('b', way=DOWN)]
    for name, phase, refused in (('tooth in space', .5, []), ('tooth on tooth', 0., ['OVERLAP'])):
        wheels = dict(table=table, a=gear(20, 2, 10), b=gear(24, 2, 10, (44.2, 0, 0), phase))
        yield f'two wheels, {name}', wheels, rows, steps, refused
    inner = ring([(10, -4), (14, -4), (14, -2), (13.2, 0), (14, 2), (14, 4), (10, 4)])
    outer = ring([(19.2, -4), (23, -4), (23, 4), (19.2, 4), (19.2, 2), (20, 0), (19.2, -2)])
    balls = {f'ball{k}': sphere(3.35, (16.6 * np.cos(2 * np.pi * k / 7), 16.6 * np.sin(2 * np.pi * k / 7), 0))
             for k in range(7)}
    bearing, number = dict(outer=outer, inner=inner, **balls), dict(maker='any', number='6004')
    loose = [row('outer'), row('inner', moves='turns'), row('ball', 'ball*', moves='rolls')]
    yield ('a ball bearing put together straight', bearing, loose,
           [step('outer'), step('inner', way=DOWN, by_hand='finger'), step('ball*', way=DOWN)], ['BLOCKED', 'OVERLAP'])
    yield ('the same bearing, bought', bearing,
           [row('bearing', 'outer', 'inner', 'ball*', bought=number, moves='turns')],
           [step('outer', 'inner', 'ball*', together='bought')], [], 'bought as one')


def coarse_settings():
    """A fit wider than a declared clearance would hide every fault; the run stops instead."""
    try:
        settings(dict(fit=45, rows=[row('a', clearance=.1)]))
    except SystemExit:
        return True
    return False


# ---------------------------------------------------------------- running them
CASES = (ways_in, drawn_a_little_into_each_other, ways_that_turn, a_piece_pulled_aside, screws,
         screws_nobody_can_turn, what_turns_with_the_screw, threads, presses, snaps,
         rigid_rings_over_shoulders, loads, falls, springs, groups, gears_and_bearings)


def judge(meshes, rows, steps):
    return Proof(Solids(meshes, .02, .06, .3), dict(rows=rows, steps=steps)).run()


def check(name, meshes, rows, steps, refused, said=None):
    """(is it as expected, what to print)"""
    report = judge(meshes, rows, steps).report
    got = sorted({line[:CODE].strip() for line in report.refused})
    unseen = '; '.join(f'{why}: {", ".join(map(str, what))}' for why, what in report.unseen.items())
    good = got == sorted(refused) and (said is None or said in unseen)
    text = f'{name} -> {", ".join(got) or "nothing refused"}' + (f' (says "{said}")' if said else '')
    if good:
        return True, 'ok  ' + text
    wanted = f'    wanted {sorted(refused)}' + (f' and "{said}"' if said else '')
    return False, '\n'.join(['BAD ' + text, wanted, *('    ' + line[:200] for line in [*report.refused, unseen])])


def check_ray(name, a, b, direction, reach, want):
    solids = Solids(dict(a=a, b=b), .02, .3, .3)
    got = bool(solids.blockers([0], [1], direction, reach=reach))
    return got == want, f'{"ok " if got == want else "BAD"} {name} -> {"blocked" if got else "free"}'


def check_settings():
    good = coarse_settings()
    return good, f'{"ok " if good else "BAD"} a fit wider than a declared clearance -> the run stops'


def _run_one(work):
    check_it, case = work
    return check_it(*case)


def with_step_files():
    try:
        cases = list(partcases.cases())
    except ImportError as error:
        print(f'NOT RUN: the cases with STEP files, for there is no CAD kernel here ({error})')
        return []
    return [partcases.check(*case) for case in cases]


def run(jobs=1):
    work = [(check_ray, case) for case in ray_cases()] + [(check_settings, ())]
    work += [(check, case) for cases in CASES for case in cases()]
    results = spread(_run_one, work, jobs) + with_step_files()
    print('\n'.join(text for _, text in results))
    wrong = sum(not good for good, _ in results)
    print(f'{wrong} of {len(results)} wrong' if wrong else f'all {len(results)} as expected')
    return 1 if wrong else 0
