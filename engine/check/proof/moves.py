"""How a body comes in, and whether its tool has room.

A straight way is judged whole, by rays along it. A way that turns is tried at many places along it, and the result says
how far apart they were. A piece already in may be pulled a little aside to let another past, and has to come back."""
import numpy as np

from proof.order import legs
from proof.rays import AXES, cast, facing_up, holds_square
from proof.stand import rotation

POSES = 60                  # places tried along a way that turns
POSE_RAYS = 6_000           # rays for a look at one of them. Narrow bites are looked at again, closer
TURN_STEP = 5               # degrees between two tries of a spanner
STAYS = np.eye(3)


def say(direction):
    text = lambda x: f'{x:+.2f}'.replace('+0.00', '0').replace('-0.00', '0').replace('.00', '')
    return '(' + ' '.join(text(x) for x in direction) + ')'


def is_list_of_legs(way):
    return np.ndim(way[0]) > 0


def last_direction(way):
    """The way a piece travels as it reaches its seat."""
    if not way:
        return (0, 0, -1)
    return tuple(way[-1][:3] if is_list_of_legs(way) else way)


# ---------------------------------------------------------------- coming in
def arrive(order, arrival):
    """Can this body come in past what is there? A dict with its state and, when it cannot, who is in the way."""
    result = dict(step=arrival.id, bench=arrival.bench, body=arrival.body, pieces=len(arrival.pieces))
    if not arrival.there:
        return dict(result, state='first')
    reason = _gives_way(order, arrival)
    if reason:
        return dict(result, state='not judged', why=reason)
    if arrival.step.get('aside'):
        return dict(result, **_past_a_piece_pulled_aside(order, arrival))
    return dict(result, **_come_in(order, arrival, arrival.there))


def _gives_way(order, arrival):
    """A soft or springy piece bends on its way in, and this tool only knows rigid ones."""
    if len(arrival.pieces) > 1:
        return None
    piece = arrival.pieces[0]
    if order.field(piece, 'soft'):
        return f'soft: {order.field(piece, "soft")}'
    if order.field(piece, 'yields'):
        return f'bends on its way in: {order.field(piece, "yields")}'
    return None


def _come_in(order, arrival, there):
    if arrival.step.get('poses'):
        return _through_poses(order, arrival, there)
    way = order.way_of(arrival)
    return _the_way_given(order, arrival, there, way) if way else _look_for_a_way(order, arrival, there)


def _hits(order, pieces, there, route, most=None):
    """Who stands in the way along a route: legs from the seat outward."""
    found, bites = [], order.bites(pieces)
    for leg in route:
        offset = leg.offset if np.any(leg.offset) else None
        sunk = order.sunk(pieces, leg.direction) if offset is None else {}
        found += [j for j in order.solids.blockers(pieces, there, leg.direction, reach=leg.length, offset=offset,
                                                   bites=bites, most=most, sunk=sunk) if j not in found]
    return found


def _clear(order, pieces, direction, way, **more):
    """Clear, unless the body is so thin that nothing it struck could have been seen."""
    if order.solids.too_thin(pieces, direction):
        return dict(state='not judged', way=way, why=f'thinner than the fit ({order.solids.fit:g}) seen along its way')
    return dict(state='clear', way=way, **more)


def _the_way_given(order, arrival, there, way):
    route = legs(way)
    told = [[float(x) for x in leg] for leg in way] if is_list_of_legs(way) else [float(x) for x in way]
    hits = _hits(order, arrival.pieces, there, route)
    if not hits:
        return _clear(order, arrival.pieces, route[0].direction, told)
    result = dict(state='blocked', way=told, by=[order.name(j) for j in hits])
    other = _look_for_a_way(order, arrival, there)
    return dict(result, instead=other['way']) if other['state'] != 'blocked' else result


def _look_for_a_way(order, arrival, there):
    """Six main directions, then its own axes and flat faces."""
    best = None
    for direction in [*AXES, *order.solids.own_ways(arrival.pieces)]:
        route = [legs([-x for x in direction])[0]]
        hits = _hits(order, arrival.pieces, there, route, len(best[1]) if best else None)
        if best is None or len(hits) < len(best[1]):
            best = direction, hits
        if not hits:
            break
    direction, hits = best
    way = [float(-x) + 0. for x in direction]
    if not hits:
        return _clear(order, arrival.pieces, direction, way, found=True)
    return dict(state='blocked', way=way, by=[order.name(j) for j in hits], nearest=True)


# ---------------------------------------------------------------- a piece pulled aside
def _past_a_piece_pulled_aside(order, arrival):
    """"aside": {piece: [dx, dy, dz]}. The piece must be free to go there and to come back with the new one in place."""
    solids, moved = order.solids, {}
    for pattern, shift in arrival.step['aside'].items():
        moved.update({i: np.asarray(shift, float) for i in order.match([pattern]) if i in arrival.there})
    if not moved:
        return dict(state='blocked', way=last_way(order, arrival), by=['"aside" names nothing that is there'])
    if len({tuple(shift) for shift in moved.values()}) > 1:
        return dict(state='not judged', why='"aside" moves its pieces by different amounts')
    shift, pieces = next(iter(moved.values())), list(moved)
    rest = [j for j in arrival.there if j not in moved]
    far = float(np.linalg.norm(shift))
    hits = solids.blockers(pieces, [*rest, *arrival.pieces], shift / far, reach=far, bites=order.bites(pieces))
    if hits:
        names = [order.name(j) for j in hits]
        return dict(state='blocked', way=[float(x) for x in -shift / far], by=names, aside=order.name(pieces[0]))
    with solids.moved(pieces, STAYS, shift) as copies:
        result = _come_in(order, arrival, [*rest, *copies])
    return dict(result, aside=order.name(pieces[0]))


def last_way(order, arrival):
    way = order.way_of(arrival)
    return [float(x) for x in last_direction(way)]


# ---------------------------------------------------------------- a way that turns
def _through_poses(order, arrival, there):
    """"poses": places on the way from outside to the seat, each {"at": [dx, dy, dz], "turn": [ax, ay, az, degrees],
    "about": [x, y, z]} from the seat. The seat itself is added."""
    solids, pieces = order.solids, arrival.pieces
    poses = [_pose(order, pieces, pose) for pose in arrival.step['poses']] + [_pose(order, pieces, {})]
    apart = _furthest_step(solids, pieces, poses)
    for number, pose in enumerate(_between(poses)):
        turn, shift = _placing(pose)
        with solids.moved(pieces, turn, shift) as copies:
            if number == 0 and not _is_outside(solids, copies, there):
                return dict(state='blocked', way=[0., 0., 0.], by=['the first pose is not outside yet'])
            hits = _rests_in(solids, copies, pieces, there)
        if hits:
            names = [order.name(j) for j in hits]
            return dict(state='blocked', way=[float(x) for x in pose[0]], by=names, turning=number)
    return dict(state='clear', turning=len(poses), apart=apart, way=last_way(order, arrival))


def _pose(order, pieces, about):
    turn = np.asarray(about.get('turn', (0, 0, 1, 0)), float)
    centre = about.get('about')
    if centre is None:
        centre = order.solids.centres[pieces[0]]
    vector = turn[:3] / np.linalg.norm(turn[:3]) * turn[3]
    return np.asarray(about.get('at', (0, 0, 0)), float), vector, np.asarray(centre, float)


def _between(poses):
    """Places from pose to pose, POSES in all, the last one the seat."""
    each = max(2, POSES // (len(poses) - 1))
    for first, second in zip(poses, poses[1:]):
        for share in np.linspace(0, 1, each, endpoint=False):
            yield tuple(a + (b - a) * share for a, b in zip(first, second))


def _placing(pose):
    shift, vector, centre = pose
    degrees = float(np.linalg.norm(vector))
    turn = rotation(vector, degrees) if degrees > 1e-9 else np.eye(3)
    return turn, centre - turn @ centre + shift


def _furthest_step(solids, pieces, poses):
    """How far the furthest corner goes between two of the places tried."""
    corners = np.concatenate([solids.meshes[i][0] for i in pieces])
    places = [corners @ turn.T + shift for turn, shift in map(_placing, _between(poses))]
    return float(max(np.linalg.norm(b - a, axis=1).max() for a, b in zip(places, places[1:])))


def _rests_in(solids, copies, pieces, there):
    """Who shares room with the moved copies, and does not when the piece is in its seat."""
    for view in AXES[::2]:
        found = solids.shares_room(copies, there, view, POSE_RAYS)
        if found:
            found -= solids.shares_room(pieces, found, view, POSE_RAYS)
        if found:
            return sorted(found)
    return []


def _is_outside(solids, copies, there):
    return any(not solids.blockers(copies, there, direction, most=1) for direction in AXES)


# ---------------------------------------------------------------- room for the tool
class Around:
    """The material near a tool that stands on a piece, as rays along the tool. Distances are from the tool's axis."""

    def __init__(self, solids, piece, out, there, radius, low, high):
        box = solids.box(out)[piece]
        self.solids, self.radius, self.head = solids, radius, box
        self.centre = (box[:2] + box[3:5]) / 2
        self.near = self._reaches(solids.box(out), there, low, high)
        if len(self.near):
            self._cast(out)

    def _reaches(self, boxes, there, low, high):
        box, middle, radius = boxes[there], self.centre, self.radius
        beside = (box[:, :2] < middle + radius).all(1) & (box[:, 3:5] > middle - radius).all(1)
        beside &= (box[:, 5] > low + self.solids.touch) & (box[:, 2] < high - self.solids.touch)
        return there[beside]

    def _cast(self, out):
        self.spacing = max(self.radius / 150, self.solids.fit / 3)
        self.columns = int(np.ceil(2 * self.radius / self.spacing))
        self.corner = self.centre - self.radius + self.spacing * .3171
        turned = [self.solids.turned(int(j), out)[0] for j in self.near]
        whose = np.concatenate([np.full(len(triangles), k) for k, triangles in enumerate(turned)])
        triangles = np.concatenate(turned)
        flat = triangles[:, :, :2]
        beside = (flat.min(1) < self.centre + self.radius).all(1) & (flat.max(1) > self.centre - self.radius).all(1)
        triangles, whose = triangles[beside], whose[beside]
        self.ray, self.height, triangle = cast(triangles, self.spacing, self.corner, self.columns, self.columns)
        self.whose, self.leaving = whose[triangle], facing_up(triangles)[triangle]

    def filled(self, low, high):
        """(rays, whose) with material somewhere between two heights."""
        touch, count = self.solids.touch, len(self.near)
        key = self.ray * count + self.whose
        below = self.height <= low + touch
        started, place = np.unique(key[below], return_inverse=True)
        open_faces = np.bincount(place, np.where(self.leaving[below], -1, 1)) if len(started) else np.zeros(0)
        between = (self.height > low + touch) & (self.height < high - touch)
        found = np.unique(np.r_[started[open_faces > 0], key[between]]).astype(int)
        return found // count, found % count

    def places(self, rays):
        x, y = rays % self.columns, rays // self.columns
        return np.stack([x, y], 1) * self.spacing + self.corner - self.centre


def tool_room(order, piece, out, there):
    """(pieces in the tool's way, widest free swing in degrees or None). A straight tool stands along the way out."""
    tool = order.field(piece, 'tool')
    there = np.asarray([j for j in there if j != piece], int)
    if not len(there):
        return [], None
    room = _spanner_room if 'spanner' in tool else _driver_room
    hits, swing = room(order.solids, tool, piece, out, there)
    return [order.name(j) for j in hits], swing


def _driver_room(solids, tool, piece, out, there):
    """A blade or ram of radius r and its handle, straight above the piece."""
    top = solids.box(out)[piece][5]
    neck, blade, handle = top + float(tool['length']), float(tool['r']), float(tool.get('handle_r', 0))
    end = neck + float(tool.get('handle_length', 0))
    around, hits = Around(solids, piece, out, there, max(blade, handle), top, end), []
    if not len(around.near):
        return [], None
    for radius, low, high in ((blade, top, end), (handle, neck, end)):
        if high <= low or not radius:
            continue
        rays, whose = around.filled(low, high)
        inside = np.linalg.norm(around.places(rays), axis=1) < radius
        for k in np.unique(whose[inside]):
            if holds_square(rays[inside & (whose == k)], around.columns, 2):
                hits.append(int(around.near[k]))
    return list(dict.fromkeys(hits)), None


def _spanner_room(solids, tool, piece, out, there):
    """An open spanner of a given length and width that has to swing round the head."""
    head = solids.box(out)[piece]
    around = Around(solids, piece, out, there, float(tool['spanner']), head[5] - float(tool.get('thick', 0)), head[5])
    if not len(around.near):
        return [], 360.
    rays, whose = around.filled(head[5] - float(tool.get('thick', 0)), head[5])
    places = around.places(rays)
    beyond = np.linalg.norm(places, axis=1) > min(head[3] - head[0], head[4] - head[1]) / 2
    swing = _widest_swing(places[beyond], float(tool['spanner']), float(tool['width']))
    if swing >= tool.get('swing', 60):
        return [], swing
    return [int(around.near[k]) for k in np.unique(whose[beyond])], swing


def _widest_swing(places, length, width):
    free = []
    for angle in np.radians(np.arange(0, 360, TURN_STEP)):
        along = places[:, 0] * np.cos(angle) + places[:, 1] * np.sin(angle)
        across = places[:, 1] * np.cos(angle) - places[:, 0] * np.sin(angle)
        free.append(not ((along > 0) & (along < length) & (abs(across) < width / 2)).any())
    run = widest = 0
    for is_free in free + free:
        run = run + 1 if is_free else 0
        widest = max(widest, run)
    return float(min(widest * TURN_STEP, 360))
