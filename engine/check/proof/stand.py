"""What falls, what tips over, what turns, and whether a joint passes the load its row gives it."""
import collections

import numpy as np

from proof.rays import AXES, axes_across

HANDS = 4                   # more loose pieces than this at once need a fixture, not fingers
FAR = 10                    # pieces to turn, one after another, in search of what holds the first; then it gives up
LEAN = 10.                  # degrees: a piece that can lean this far is falling over
RAYS = 10_000               # rays for one look at a turned piece. Narrow bites are looked at again, closer
TURN = (6., 30.)            # degrees: a piece that turns this far is free. Small pieces are turned further, to be seen


def supported(pieces, base, stops, ties):
    """The pieces that cannot go: they lean on the base, or on something that leans on it. Leaning on a loose piece
    does not count."""
    pieces = set(pieces)
    held = set(base) & pieces
    waiting, carried = list(held), collections.defaultdict(set)
    for i in pieces:
        for j in (stops.get(i, set()) | ties.get(i, set())) & pieces:
            carried[j].add(i)
    while waiting:
        for i in carried[waiting.pop()] - held:
            held.add(i)
            waiting.append(i)
    return held


def rotation(axis, degrees):
    axis = np.asarray(axis, float) / np.linalg.norm(axis)
    angle = np.radians(degrees)
    cross = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + np.sin(angle) * cross + (1 - np.cos(angle)) * cross @ cross


def struck_when_turned(solids, pieces, others, axis, centre, degrees):
    """Which of the others would share room with these pieces after a turn, and do not before."""
    turn = rotation(axis, degrees)
    centre = np.asarray(centre, float)
    views, struck = (axis, *AXES[::2]), set()
    with solids.moved(pieces, turn, centre - turn @ centre) as copies:
        after = [solids.shares_room(copies, others, view, RAYS) for view in views]
    for view, found in zip(views, after):
        if found - struck:
            struck |= found - solids.shares_room(pieces, found, view, RAYS)
    return struck


# ---------------------------------------------------------------- tipping
def centre_of_mass(order, pieces):
    weights = [order.solids.volumes[i] * float(order.field(i, 'density') or 1) for i in pieces]
    return np.average([order.solids.centres[i] for i in pieces], axis=0, weights=np.maximum(weights, 1e-12))


def resting_places(solids, pieces, others, down):
    """Where these pieces lean on the others, across the way things fall, and how high."""
    places, heights = [np.zeros((0, 2))], []
    for i in pieces:
        for look in solids.look([i], others, down, solids.fit / 3, reach=solids.play, behind=True, budget=40_000):
            if not len(look.mover.ray) or not len(look.other.ray):
                continue
            on, _ = solids._leaning(look)
            rays = look.other.ray[on]
            places.append(look.corner + look.spacing * np.stack([rays % look.columns, rays // look.columns], 1))
            heights.append(look.other.height[on])
    return np.concatenate(places), np.concatenate(heights) if heights else np.zeros(0)


def nearest_in_hull(places, point):
    """The nearest place to a point on or in the outline of some places. The point itself when it is inside."""
    outline = hull(places)
    if len(outline) == 1:
        return outline[0]
    ends = np.roll(outline, -1, axis=0)
    edges, away = ends - outline, point - outline
    if len(outline) > 2 and (edges[:, 0] * away[:, 1] - edges[:, 1] * away[:, 0] >= 0).all():
        return point
    share = np.clip((away * edges).sum(1) / np.maximum((edges ** 2).sum(1), 1e-18), 0, 1)
    feet = outline + share[:, None] * edges
    return feet[np.argmin(np.linalg.norm(feet - point, axis=1))]


def hull(places):
    """The outline of some places, turning left."""
    places = np.unique(np.round(places, 6), axis=0)
    if len(places) < 3:
        return places
    first = np.r_[True, places[1:, 0] != places[:-1, 0]]            # the lowest and the highest of each column do
    places = places[first | np.r_[first[1:], True]]
    left = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) > 0
    half = []
    for row in (places, places[::-1]):
        chain = []
        for place in row:
            while len(chain) > 1 and not left(chain[-2], chain[-1], place):
                chain.pop()
            chain.append(place)
        half += chain[:-1]
    return np.array(half)


def tips_over(order, pieces, others, down):
    """How far a body's weight hangs over its last support, when nothing stops it from leaning. None: it stands."""
    solids = order.solids
    places, heights = resting_places(solids, pieces, others, down)
    if not len(places):
        return None
    across = axes_across(solids.key(down))
    centre = centre_of_mass(order, pieces)
    weight = across[:2] @ centre
    edge = nearest_in_hull(places, weight)
    over = float(np.linalg.norm(weight - edge))
    if over <= solids.fit:
        return None
    outward = (weight - edge) @ across[:2] / over
    pivot = edge @ across[:2] + float(np.median(heights)) * across[2]
    lean = np.cross(outward, across[2])                             # turns the overhang towards where things fall
    stopped = struck_when_turned(solids, pieces, others, lean, pivot, LEAN)
    return None if stopped else over


# ---------------------------------------------------------------- turning
def turning_axis(order, piece):
    """Its own round axis through its middle, or the one its row names."""
    about = order.field(piece, 'turns_about')
    if about:
        return tuple(about['axis']), about['at']
    return tuple(order.solids.round_axis(piece)), order.solids.centres[piece]


def stopped_from_turning(order, piece, others, axis=None):
    """The pieces that stop this one from turning, for each sense. A piece too small to be seen turning gives None."""
    solids = order.solids
    own, centre = turning_axis(order, piece)
    axis = own if axis is None else axis
    box = solids.box(axis)[piece]
    rim = float(np.hypot(box[3] - box[0], box[4] - box[1])) / 2
    degrees = max(TURN[0], np.degrees(4 * solids.fit / max(rim, 1e-9)))
    if degrees > TURN[1]:
        return None
    return tuple(struck_when_turned(solids, [piece], others, axis, centre, sign * degrees) for sign in (1, -1))


class Turning:
    """Who is kept from turning, on one bench at one moment. Looks only as far as it is asked."""

    def __init__(self, order, there, base, ties):
        self.order, self.there, self.base, self.ties, self.seen = order, set(there), set(base), ties, {}

    def near(self, piece):
        solids = self.order.solids
        box, reach = solids.box(AXES[0]), solids.play
        others = np.array([j for j in self.there if j != piece], int)
        if not len(others):
            return []
        near = ((box[others, :3] < box[piece, 3:] + reach) & (box[others, 3:] > box[piece, :3] - reach)).all(1)
        return [int(j) for j in others[near]]

    def stops(self, piece, axis=None):
        key = (piece, None if axis is None else self.order.solids.key(axis))
        if key not in self.seen:
            self.seen[key] = stopped_from_turning(self.order, piece, self.near(piece), axis)
        return self.seen[key]

    def held(self, piece, axis=None, without=()):
        """Is it fast to the base, or stopped both ways by something that is? None: too small or too far to tell.

        Whatever is fast to the base, piece by piece, is fixed without a look. The rest is looked at outward from the
        piece, and only as far as it takes."""
        there = self.there - set(without)
        fixed = supported(there, self.base, {}, self.ties)
        seen, waiting, unseen = {}, [piece], False
        while waiting and piece not in fixed and len(seen) < FAR:
            i = waiting.pop(0)
            stops = self.stops(i, axis if i == piece else None)
            unseen |= stops is None
            seen[i] = [side & there for side in stops or (set(), set())]
            fixed = self._grow(fixed, seen, there)
            unseen |= len(seen) == FAR
            waiting += [j for j in seen[i][0] | seen[i][1] if j not in seen and j not in waiting and j not in fixed]
        return True if piece in fixed else None if unseen else False

    def _grow(self, fixed, seen, there):
        """Stopped each way by one that is fixed, or fast to one that is."""
        grew = True
        while grew:
            stopped = {i for i, (one_way, other_way) in seen.items() if one_way & fixed and other_way & fixed}
            grown = supported(there, fixed | stopped, {}, self.ties)
            grew, fixed = grown != fixed, grown
        return fixed

    def shape_reaches(self, piece, goals, axis=None):
        """Does a turn of this piece carry over to one of the goals by shape alone, piece pushing piece?"""
        seen, waiting = {piece}, [(piece, axis)]
        while waiting:
            i, about = waiting.pop()
            stops = self.stops(i, about)
            for j in stops[0] & stops[1] if stops else ():
                if j in goals:
                    return True
                if j not in seen:
                    seen.add(j)
                    waiting.append((j, axis))
        return False


# ---------------------------------------------------------------- loads the rows give
def judge_load(order, piece, load, turning, stops):
    """Does the joint pass the torque or the force its row states? First by shape, then by the figure the row gives.
    Returns (does it fail, what to say)."""
    kind = 'torque' if 'torque' in load else 'force'
    asked, unit = float(load[kind]), dict(torque='N m', force='N')[kind]
    goals = set(order.match(load.get('to', [])))
    if not goals:
        return True, f'its row says it passes {asked:g} {unit} and names nothing it passes it to'
    names = ', '.join(order.name(j) for j in sorted(goals)[:3])
    if kind == 'torque':
        by_shape = turning.shape_reaches(piece, goals, load.get('along'))
    else:
        way = stops.get(order.solids.key(load['along']), {})
        by_shape = bool(goals & _pushed(piece, way))
    if by_shape:
        return False, f'passes {asked:g} {unit} to {names} by its shape. Whether the metal bears it is a sum'
    if 'holds' not in load:
        return True, (f'has to pass {asked:g} {unit} to {names}, no shape carries it, '
                      'and no row says what the grip holds')
    if float(load['holds']) < asked:
        return True, f'has to pass {asked:g} {unit} to {names}, and the grip holds {float(load["holds"]):g}'
    return False, f'passes {asked:g} {unit} to {names} by grip, {float(load["holds"]):g} by its own sum'


def _pushed(piece, way):
    seen, waiting = set(), [piece]
    while waiting:
        for j in way.get(waiting.pop(), set()) - seen:
            seen.add(j)
            waiting.append(j)
    return seen
