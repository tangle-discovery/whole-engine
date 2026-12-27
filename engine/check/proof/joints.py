"""What holds what. The record says "thread", "held" or "snap"; this file measures whether the metal agrees.

A joint is only believed when the solids show it: a thread that bites all round, a press that touches, a snap that sits
behind its lip and can stretch over it. What it measured is printed, the worst first."""
import collections
import multiprocessing

import numpy as np

from proof.order import legs
from proof.rays import AXES

THREAD_SHARE = .25          # a thread deeper than this share of the screw is no thread
JOINT_SHARE = .1            # glued, pressed or riveted pieces may share this much of the narrower one, for mesh error
METAL_STRAIN = .02          # about the most a spring metal stretches and comes back. A rule of thumb, not a data sheet
SPRINGY = {'rubber': 3., 'silicone': 3., 'elastomer': 3., 'nitinol': .08, 'nylon': .1, 'polyamide': .1, 'pom': .08,
           'acetal': .08, 'plastic': .06}
PRESSED = ('press', 'shrunk', 'shrink', 'driven')
SECTORS = 36

Contacts = collections.namedtuple('Contacts', 'stops shares')
Measured = collections.namedtuple('Measured', 'joint bite lip gap trouble')

_shared = {}                # what the worker processes were forked with


def spread(work, items, jobs):
    if jobs <= 1 or len(items) < 8:
        return [work(item) for item in items]
    with multiprocessing.get_context('fork').Pool(jobs) as pool:
        return pool.map(work, items, chunksize=4)


# ---------------------------------------------------------------- who touches whom
def _touching(i):
    solids, found = _shared['solids'], []
    solids.looks = 0
    for direction in _shared['directions']:
        box = solids.box(direction)
        later = np.arange(i + 1, len(solids.names))
        near = ((box[later, :3] < box[i, 3:] + solids.play) & (box[later, 3:] > box[i, :3] - solids.play)).all(1)
        later = later[near]
        found.append(solids.neighbours(i, later, direction) if len(later) else (set(), set(), set()))
    return i, found, solids.coarse, solids.looks


def contacts(solids, directions, jobs):
    """stops[direction][i]: the pieces that keep i from going that way. shares: pairs that fill the same room."""
    lines = []
    for direction in directions:
        if not any(abs(abs(np.dot(direction, line)) - 1) < 1e-6 for line in lines):
            lines.append(direction)
    _shared.update(solids=solids, directions=lines)
    stops = {solids.key(sign * np.asarray(line, float)): collections.defaultdict(set)
             for line in lines for sign in (1, -1)}
    shares, looks = set(), solids.looks
    for i, found, coarse, seen in spread(_touching, list(range(len(solids.names))), jobs):
        looks += seen
        solids.coarse.update(coarse)
        for k, (line, (ahead, behind, sharing)) in enumerate(zip(lines, found)):
            on, back = stops[solids.key(line)], stops[solids.key(-np.asarray(line, float))]
            for j in ahead:
                on[i].add(j), back[j].add(i)
            for j in behind:
                back[i].add(j), on[j].add(i)
            if k == 0:
                shares |= {(i, j) for j in sharing}
    solids.looks = looks
    return Contacts(stops, shares)


# ---------------------------------------------------------------- measuring one joint
def seat_axis(order, arrival, piece):
    """The way out of the seat: against the last leg of its way in, or along its own round axis."""
    way = order.way_of(arrival) if arrival and len(arrival.pieces) == 1 else None
    if way:
        return tuple(legs(way)[0].direction)
    return tuple(order.solids.round_axis(piece))


def bite(solids, a, b, axis):
    """How deep two pieces fill the same room: the shared width, in the view where it is least."""
    views = [axis, *AXES[::2], *solids.long_axes(a)[1]]
    least = None
    for view in views:
        width, _ = solids.shared_width(a, b, view)
        least = width if least is None else min(least, width)
        if not least:
            return 0.
    return least


def sectors(places, count):
    """In which parts of the circle round the piece's middle do these places lie?"""
    if not len(places):
        return set()
    angle = np.arctan2(places[:, 1], places[:, 0]) % (2 * np.pi)
    return set((angle / (2 * np.pi / count)).astype(int) % count)


def width_of(solids, piece, axis):
    box = solids.box(axis)[piece]
    return float(min(box[3] - box[0], box[4] - box[1]))


def lip(solids, piece, other, axis):
    """How wide the other stands in the way out, on whichever side is less, and where, seen from the piece's middle."""
    found = []
    for way in (tuple(axis), tuple(-np.asarray(axis, float))):
        width, places = solids.lip_width(piece, other, way)
        box = solids.box(way)[piece]
        found.append((width, places - (box[:2] + box[3:5]) / 2))
    return min(found, key=lambda one: one[0])


def measure(order, joint, axis):
    solids = order.solids
    deep = bite(solids, joint.piece, joint.into, axis)
    width, places = lip(solids, joint.piece, joint.into, axis)
    gap = 0. if deep else solids.gap(joint.piece, joint.into)
    judge = dict(thread=_judge_thread, held=_judge_held, snap=_judge_snap)[joint.kind]
    return Measured(joint, deep, width, gap, judge(order, joint, axis, deep, width, places, gap))


def _judge_thread(order, joint, axis, deep, width, places, gap):
    """Bites between half and all of the depth given, on every side, and no deeper than a thread can be."""
    solids = order.solids
    size, seen = width_of(solids, joint.piece, axis), solids.fit / 3
    if joint.depth <= 0:
        return 'the row gives no depth of thread'
    if joint.depth > size * THREAD_SHARE:
        return f'a thread {joint.depth:g} deep on a screw {size:.2f} wide: that is no thread but undrilled metal'
    if width < joint.depth / 2 - seen:
        return (f'the metal catches the screw by {width:.2f} and the row says {joint.depth:g}: it slides through'
                + (f', {gap:.2f} clear of the hole' if gap else ''))
    if max(width, deep) > joint.depth + max(solids.fit, seen):
        return f'{max(width, deep):.2f} deep in the metal and the row says {joint.depth:g}: the hole is not there'
    if len(sectors(places, 4)) < 4:
        return 'it bites on one side only: screw and hole are not on one line'
    return None


def _judge_held(order, joint, axis, deep, width, places, gap):
    """Glued, pressed, riveted or welded: the pieces touch, and neither is drawn inside the other."""
    solids = order.solids
    narrow = min(width_of(solids, joint.piece, axis), width_of(solids, joint.into, axis))
    most = max(solids.fit, min(joint.depth, narrow * JOINT_SHARE))
    if joint.depth > narrow * JOINT_SHARE + solids.fit:
        return f'the row lets it sink {joint.depth:g} into a piece {narrow:.2f} wide: cut one of the two'
    if deep > most + solids.fit / 3:
        return f'{deep:.2f} of it is drawn inside the other: cut one of the two'
    if not deep and (gap is None or gap > solids.fit):
        return f'it stands {"more than " + format(solids.play, "g") if gap is None else format(gap, ".2f")} away'
    return None


def _judge_snap(order, joint, axis, deep, width, places, gap):
    """Behind its lip, no deeper than the row says, and springy enough to get over it."""
    solids, about = order.solids, joint.about
    material = str(order.field(joint.piece, 'material') or '')
    if not material or not about.get('strain'):
        return 'a snap names the material in its row and the strain it needs to get over the lip'
    if width < max(joint.depth / 2, solids.fit) - solids.fit / 3:
        return (f'the lip that should keep it in is {width:.2f} wide and the row says {joint.depth:g}: '
                'no groove holds it')
    if max(width, deep) > joint.depth + solids.fit:
        return f'the lip is {max(width, deep):.2f} wide and the row says {joint.depth:g}'
    if deep > solids.fit * 4 / 3:
        return f'{deep:.2f} of it is drawn inside the other: it does not sit in a groove'
    needs, most = float(about['strain']), strain_of(material)
    if len(sectors(places, SECTORS)) == SECTORS:                    # a closed ring has to stretch all round
        needs = max(needs, width / max(float(np.linalg.norm(places, axis=1).min()), 1e-9))
    if needs > most:
        return f'{material} would have to stretch {needs:.0%} to get over the lip, and it takes about {most:.0%}'
    return None


def strain_of(material):
    return next((most for name, most in SPRINGY.items() if name in material.lower()), METAL_STRAIN)


# ---------------------------------------------------------------- all joints
def _measured(key):
    order, axes = _shared['order'], _shared['axes']
    joint = order.joints[key[0]][key[1]]
    return key, measure(order, joint, axes[key[0]])


def measure_joints(order, jobs):
    """Every joint once: {(piece, into): Measured}."""
    arrivals = {i: arrival for arrival in reversed(order.arrivals) for i in arrival.pieces if not arrival.unit}
    keys = sorted({(joint.piece, joint.into) for row in order.joints.values() for joint in row.values()})
    axes = {i: seat_axis(order, arrivals.get(i), i) for i, _ in keys}
    _shared.update(order=order, axes=axes)
    return dict(spread(_measured, keys, jobs))


def judge_joints(order, measured, report):
    """Which joints hold, as ties[i]: the pieces i is fast to. A screw may pass clear holes on its way: one piece it
    bites is enough. No piece may stand in uncut metal anywhere; one that does is refused here, and still counts as
    fast, so that one fault is not reported four times."""
    ties, by_piece = collections.defaultdict(set), collections.defaultdict(list)
    for found in measured.values():
        by_piece[found.joint.piece].append(found)
    for i, joints in by_piece.items():
        good = [found for found in joints if found.trouble is None]
        for found in joints:
            if found.joint.kind != 'snap' and (found in good or in_metal(found, order.solids.fit)):
                ties[i].add(found.joint.into), ties[found.joint.into].add(i)
        for found in _worth_saying(joints, good, order.solids.fit):
            word = dict(thread='NO THREAD', held='NO JOINT ', snap='NO SNAP  ')[found.joint.kind]
            report.refuse(f'{word} {order.name(i)} in {order.name(found.joint.into)}: {found.trouble}')
        if good:
            _own_figures(order, i, good[0].joint, report)
    return ties


def in_metal(found, fit):
    return bool(found.bite) or found.lip > fit


def _worth_saying(joints, good, fit):
    """The joints that stand in metal; or, when none holds, the nearest of those that hang clear."""
    bad = [found for found in joints if found.trouble]
    deep = [found for found in bad if in_metal(found, fit)]
    if deep or good:
        return deep
    return [min(bad, key=lambda found: np.inf if found.gap is None else found.gap)]


def _own_figures(order, i, joint, report):
    if joint.kind == 'snap':
        report.unsure("a snap whose strain is the row's own figure", order.name(i))
    pressed = any(word in str(joint.about.get('by', '')).lower() for word in PRESSED)
    if joint.kind == 'held' and pressed and 'press' not in joint.about:
        report.unsure('a press whose row gives no "press", so nobody knows how tight', order.name(i))


def measure_overlaps(order, shares, measured):
    """How deep each pair stands in each other, {piece: {other: deep}}, both ways round. Where a joint speaks of the
    pair, only what goes beyond it."""
    deep = collections.defaultdict(dict)
    for i, j in sorted(shares):
        joint = order.joints.get(i, {}).get(j)
        width = measured[(joint.piece, joint.into)].bite if joint else bite(order.solids, i, j, AXES[0])
        if not joint or width > joint.depth + order.solids.fit:
            deep[i][j] = deep[j][i] = width
    return deep


def judge_overlaps(order, report):
    """Two solids in the same room, where no joint speaks of it."""
    for i, j, deep in sorted((i, j, deep) for i, found in order.shares.items() for j, deep in found.items() if i < j):
        if j in order.joints.get(i, {}):
            continue
        pair = f'{order.name(i)} and {order.name(j)}'
        if order.field(i, 'soft') or order.field(j, 'soft'):
            report.unsure('a soft part drawn through its neighbour', pair)
        elif order.bought(i) and order.bought(i) == order.bought(j):
            report.unsure('drawn into each other inside a bought part', pair)
        else:
            report.refuse(f'OVERLAP   {pair} are in the same place, {deep:.2f} deep')


def joint_lines(order, measured):
    """What was declared beside what was measured, furthest apart first."""
    def off(found):
        return abs(max(found.bite, found.lip) - found.joint.depth) if found.joint.depth else found.bite
    holds = {found.joint.piece for found in measured.values() if found.trouble is None}
    fit = order.solids.fit
    worth = [found for found in measured.values()                   # a screw's clear holes are no news
             if found.trouble is None or in_metal(found, fit) or found.joint.piece not in holds]
    for found in sorted(worth, key=lambda found: (found.trouble is None, -off(found))):
        kind, by = found.joint.kind, found.joint.about.get('by', '')
        gap = '' if found.bite or found.gap is None else f', gap {found.gap:.3f}'
        yield (f'{kind}{f" ({by})" if by else ""}: {order.name(found.joint.piece)} in {order.name(found.joint.into)}: '
               f'declared {found.joint.depth:g}, shares {found.bite:.3f}, caught by {found.lip:.3f}{gap}')
