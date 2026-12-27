"""Rays through solids: does one piece stand in front of another, and do two pieces share the same room?

A piece is turned into the places where parallel rays enter and leave it. Seen along the travel, that judges the whole
path at once and not in steps along it. "Direction" is always the way the movers go. A ray leaves a solid through a
"leaving" face. The shadow is what a piece covers when it is looked at along the direction."""
import collections
import contextlib

import numpy as np

RAY_BUDGET = 200_000            # rays for one look; a wider look uses rays further apart and says so
CACHED_TRIANGLES = 3_000_000    # turned triangles kept in memory
AXES = [(0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0)]

Hits = collections.namedtuple('Hits', 'ray height leaving whose')
Look = collections.namedtuple('Look', 'columns rays spacing corner others mover other')


# ---------------------------------------------------------------- casting rays along z
def axes_across(direction):
    """Three rows: two axes across the direction, then the direction itself."""
    direction = np.asarray(direction, float)
    direction = direction / np.linalg.norm(direction)
    helper = np.eye(3)[int(np.argmin(abs(direction)))]
    first = helper - direction * (helper @ direction)
    first /= np.linalg.norm(first)
    return np.stack([first, np.cross(direction, first), direction])


def spans(first, last):
    """The whole numbers first[k]..last[k] for every k, in one long row: which k, which number."""
    count = np.maximum(last - first + 1, 0)
    item = np.repeat(np.arange(len(first)), count)
    start = np.repeat(np.cumsum(count) - count, count)
    return item, np.arange(len(item)) - start + first[item]


def row_edges(points, y):
    """Where the line at y enters and leaves each triangle. Both sides of a shared edge use the same sum, so no ray
    slips between two triangles."""
    left = np.full(len(y), np.inf)
    right = np.full(len(y), -np.inf)
    for corner in range(3):
        a, b = points[:, corner], points[:, (corner + 1) % 3]
        upward = (a[:, 1] <= b[:, 1])[:, None]
        low, high = np.where(upward, a, b), np.where(upward, b, a)
        crossed = (low[:, 1] <= y) & (y < high[:, 1])
        rise = np.where(crossed, high[:, 1] - low[:, 1], 1)
        x = low[:, 0] + (y - low[:, 1]) * (high[:, 0] - low[:, 0]) / rise
        left = np.where(crossed, np.minimum(left, x), left)
        right = np.where(crossed, np.maximum(right, x), right)
    return left, right


def heights_at(points, z, x, y):
    """The height of each triangle where the ray (x, y) meets it."""
    origin, side, other = points[:, 0], points[:, 1] - points[:, 0], points[:, 2] - points[:, 0]
    area = side[:, 0] * other[:, 1] - side[:, 1] * other[:, 0]
    area = np.where(abs(area) < 1e-12, 1e-12, area)
    across, up = x - origin[:, 0], y - origin[:, 1]
    u = (across * other[:, 1] - up * other[:, 0]) / area
    w = (side[:, 0] * up - side[:, 1] * across) / area
    height = z[:, 0] + u * (z[:, 1] - z[:, 0]) + w * (z[:, 2] - z[:, 0])
    return np.clip(height, z.min(1), z.max(1))


def cast(triangles, spacing, corner, columns, rows):
    """Every place where a ray along z meets the triangles (m, 3, 3): ray number, height, triangle number."""
    points = (triangles[:, :, :2] - corner) / spacing
    first = np.maximum(np.ceil(points[:, :, 1].min(1)), 0).astype(int)
    last = np.minimum(np.ceil(points[:, :, 1].max(1)) - 1, rows - 1).astype(int)
    triangle, y = spans(first, last)
    if not len(triangle):
        return np.zeros(0, int), np.zeros(0), np.zeros(0, int)
    left, right = row_edges(points[triangle], y)
    met = np.isfinite(left) & np.isfinite(right)
    triangle, y, left, right = triangle[met], y[met], left[met], right[met]
    first = np.maximum(np.ceil(left), 0).astype(int)
    last = np.minimum(np.ceil(right) - 1, columns - 1).astype(int)
    line, x = spans(first, last)
    triangle, y = triangle[line], y[line]
    height = heights_at(points[triangle], triangles[triangle, :, 2], x, y)
    return y * columns + x, height, triangle


def facing_up(triangles):
    """Is this a face a ray along z leaves the solid through?"""
    a, b, c = triangles[:, 0], triangles[:, 1], triangles[:, 2]
    return (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]) > 0


# ---------------------------------------------------------------- how wide is a patch of rays
def as_grid(rays, columns):
    x, y = rays % columns, rays // columns
    grid = np.zeros((np.ptp(y) + 1, np.ptp(x) + 1), bool)
    grid[y - y.min(), x - x.min()] = True
    return grid


def shrink(grid):
    """Keep a place only if it and its three neighbours are filled: a square of n becomes one of n - 1."""
    return grid[1:, 1:] & grid[:-1, 1:] & grid[1:, :-1] & grid[:-1, :-1]


def holds_square(rays, columns, side):
    """Do these rays hold a full square of side by side?"""
    rays = np.unique(rays)
    if len(rays) < side * side:
        return False
    grid = as_grid(rays, columns)
    for _ in range(side - 1):
        if min(grid.shape) < 2:
            return False
        grid = shrink(grid)
    return bool(grid.any())


def widest_square(rays, columns):
    """The side, in rays, of the largest full square. On a ring it is the width of the ring."""
    rays = np.unique(rays)
    if not len(rays):
        return 0
    grid, side = as_grid(rays, columns), 0
    while grid.size and grid.any():
        side += 1
        grid = shrink(grid)
    return side


# ---------------------------------------------------------------- heights along each ray
class Heights:
    """Heights sorted ray by ray, so that "is there one between low and high on this ray" is a single search."""

    def __init__(self, spread, bottom):
        self.spread, self.bottom = spread, bottom

    @classmethod
    def for_look(cls, look, margin):
        every = np.r_[look.mover.height, look.other.height]
        spread = 8 * (np.ptp(every) + margin + 1)
        return cls(spread, every.min() - spread / 4)

    def keys(self, hits, chosen):
        return hits.ray[chosen] * self.spread + hits.height[chosen] - self.bottom

    def sorted(self, hits, chosen):
        return np.sort(self.keys(hits, chosen))

    @staticmethod
    def any_between(keys, low, high):
        place = np.searchsorted(keys, low)
        found = place < len(keys)
        found[found] = keys[place[found]] <= high[found]
        return found

    def inside(self, entering, leaving, points, rays):
        """Is each point inside a solid? Count the faces entered and left below it on its ray."""
        foot = rays * self.spread
        entered = np.searchsorted(entering, points) - np.searchsorted(entering, foot)
        left = np.searchsorted(leaving, points) - np.searchsorted(leaving, foot)
        return entered - left > 0


def struck(look, reach, touch):
    """Which hits on the others stand in front of the movers, going along the look for `reach` (None: for ever)."""
    if reach is None:
        lowest = np.full(look.rays, np.inf)
        np.minimum.at(lowest, look.mover.ray, look.mover.height)
        return look.other.height > lowest[look.other.ray] + touch
    line = Heights.for_look(look, abs(reach))
    front = line.sorted(look.mover, look.mover.leaving)
    faces = line.keys(look.other, slice(None))
    return ~look.other.leaving & line.any_between(front, faces - (reach - touch), faces + touch)


def drawn_in(look, touch, whose):
    """Which hits on the others bound metal that the movers already stand in, in the seat. `whose` names the others it
    is asked for, {number: may that metal reach out past the mover}."""
    line, other, inside = Heights.for_look(look, 0), look.other, np.zeros(len(look.other.ray), bool)
    mine = line.sorted(look.mover, ~look.mover.leaving), line.sorted(look.mover, look.mover.leaving)
    top = np.full(look.rays, -np.inf)
    np.maximum.at(top, look.mover.ray, look.mover.height)
    for which, past in whose.items():
        hits = np.flatnonzero(other.whose == which)
        hits = hits[np.lexsort((other.height[hits], other.ray[hits]))]
        ray, height, step = other.ray[hits], other.height[hits], np.where(other.leaving[hits], -1, 1)
        if not len(hits):
            continue
        new_ray = np.r_[True, ray[1:] != ray[:-1]]
        depth = np.cumsum(step)
        depth -= np.repeat((depth - step)[new_ray], np.diff(np.r_[np.flatnonzero(new_ray), len(hits)]))
        start = new_ray | ((step > 0) & (depth == 1))
        number, first = np.cumsum(start) - 1, np.flatnonzero(start)
        low, high = height[first], np.maximum.reduceat(height, first)
        foot = ray[first] * line.spread - line.bottom
        filled = line.inside(*mine, foot + low + touch, ray[first]) & (high - low > 2 * touch)
        filled |= line.any_between(mine[0], foot + low, foot + high - 2 * touch)
        if not past:
            filled &= high <= top[ray[first]] + touch
        inside[hits] = filled[number]
    return inside


def in_both(look, which, touch):
    """The rays on which the movers and the other number `which` fill the same room, a touch above a face."""
    line = Heights.for_look(look, 0)
    mine = look.mover
    mover_in, mover_out = line.sorted(mine, ~mine.leaving), line.sorted(mine, mine.leaving)
    theirs = look.other.whose == which
    other_in = line.sorted(look.other, theirs & ~look.other.leaving)
    other_out = line.sorted(look.other, theirs & look.other.leaving)
    points = np.r_[other_in, mover_in] + touch
    rays = (points // line.spread).astype(int)
    both = line.inside(mover_in, mover_out, points, rays) & line.inside(other_in, other_out, points, rays)
    return np.unique(rays[both])


# ---------------------------------------------------------------- the solids
class Solids:
    """Every piece in its place, and the looks between them.

    touch: closer than this along the travel is touching, not blocked. fit: a bite narrower than this across the
    travel is a running fit, a pressed fit or mesh error. play: how far a held piece may rattle."""

    def __init__(self, meshes, touch, fit, play):
        self.touch, self.fit, self.play = touch, fit, play
        self.names, self.index, self.meshes = [], {}, []
        self.triangles, self.volumes, self.centres = [], [], []
        self.boxes, self.cache, self.cached = {}, collections.OrderedDict(), 0
        self.known, self.coarse, self.looks = {}, {}, 0
        self.kept = {}                                          # contacts and joints, kept from one run to the next
        for name, mesh in meshes.items():
            self.index[name] = self._add(name, *mesh)

    def _add(self, name, vertices, faces):
        triangles = vertices[faces]
        parts = np.einsum('ij,ij->i', triangles[:, 0], np.cross(triangles[:, 1], triangles[:, 2])) / 6
        volume = parts.sum()
        centre = vertices.mean(0)
        if abs(volume) > 1e-12:
            centre = (triangles.sum(1) / 4 * parts[:, None]).sum(0) / volume
        for direction, boxes in self.boxes.items():
            self.boxes[direction] = np.vstack([boxes, self._box(vertices, direction)])
        self.names.append(name)
        self.meshes.append((vertices, faces))
        self.triangles.append(triangles if volume >= 0 else triangles[:, ::-1])
        self.volumes.append(abs(volume))
        self.centres.append(centre)
        return len(self.names) - 1

    @contextlib.contextmanager
    def moved(self, pieces, rotation, shift):
        """Copies of some pieces somewhere else, for as long as the block lasts. They keep their names."""
        first = len(self.names)
        for i in pieces:
            vertices, faces = self.meshes[i]
            self._add(self.names[i], vertices @ np.asarray(rotation).T + shift, faces)
        try:
            yield list(range(first, len(self.names)))
        finally:
            self._forget_from(first)

    def _forget_from(self, first):
        for row in (self.names, self.meshes, self.triangles, self.volumes, self.centres):
            del row[first:]
        self.boxes = {direction: boxes[:first] for direction, boxes in self.boxes.items()}
        for key in [k for k in self.cache if k[0] >= first]:
            self.cached -= len(self.cache.pop(key)[0])
        for tag in [t for t in self.known if max(t[0]) >= first]:
            del self.known[tag]
        for row in self.known.values():
            for j in [j for j in row if j >= first]:
                del row[j]
        self.coarse = {pair: gap for pair, gap in self.coarse.items() if max(pair) < first}

    def keep(self, tag, work):
        if tag not in self.kept:
            self.kept[tag] = work()
        return self.kept[tag]

    @staticmethod
    def key(direction):
        direction = np.asarray(direction, float)
        return tuple(np.round(direction / np.linalg.norm(direction), 4) + 0.)

    @staticmethod
    def _box(vertices, direction):
        turned = vertices @ axes_across(direction).T
        return np.r_[turned.min(0), turned.max(0)]

    def box(self, direction):
        """For every piece: low u, v, height, then high u, v, height, seen along the direction."""
        key = self.key(direction)
        if key not in self.boxes:
            self.boxes[key] = np.array([self._box(vertices, key) for vertices, _ in self.meshes])
        return self.boxes[key]

    def turned(self, piece, direction):
        """The piece's triangles with the direction up, and each triangle's box across it."""
        key = (piece, self.key(direction))
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        triangles = self.triangles[piece] @ axes_across(key[1]).T
        self.cache[key] = (triangles, triangles[:, :, :2].min(1), triangles[:, :, :2].max(1))
        self.cached += len(triangles)
        while self.cached > CACHED_TRIANGLES and len(self.cache) > 1:
            self.cached -= len(self.cache.popitem(last=False)[1][0])
        return self.cache[key]

    # ------------------------------------------------------------ one look
    def look(self, movers, others, direction, spacing, *, offset=None, reach=None, behind=False, window=None,
             budget=RAY_BUDGET):
        """Rays where the movers' shadow meets the others'. Pieces that cannot matter are left out by their boxes. A
        shadow too wide for the budget is looked at one piece at a time, nearest first."""
        boxes = self.box(direction)
        shift = np.zeros(3) if offset is None else axes_across(self.key(direction)) @ np.asarray(offset, float)
        area = self._shadow(boxes[movers], shift, window)
        others = self._in_reach(boxes, np.asarray(others, int), area, reach, behind)
        if not len(others):
            return
        for group in self._groups(boxes[others], area, spacing, budget):
            low = np.maximum(boxes[others[group], :2].min(0), area[:2])
            high = np.minimum(boxes[others[group], 3:5].max(0), area[3:5])
            gap = max(spacing, float(np.sqrt(np.prod(high - low) / budget)))
            columns, rows = np.maximum(np.ceil((high - low) / gap).astype(int), 1)
            corner = low + gap * np.array([.3171, .4537])
            grid = (low, high, gap, corner, int(columns), int(rows))
            self.looks += 1
            yield Look(int(columns), int(columns * rows), gap, corner, others[group],
                       self._hits(movers, direction, shift, grid),
                       self._hits(others[group], direction, np.zeros(3), grid))

    @staticmethod
    def _shadow(boxes, shift, window):
        area = np.r_[boxes[:, :3].min(0), boxes[:, 3:].max(0)] + np.tile(shift, 2)
        if window is not None:
            area[:2] = np.maximum(area[:2], window[0])
            area[3:5] = np.minimum(area[3:5], window[1])
        return area

    def _in_reach(self, boxes, others, area, reach, behind):
        if not len(others):
            return others
        box, least = boxes[others], self.fit * .7
        meets = np.minimum(box[:, 3], area[3]) - np.maximum(box[:, 0], area[0]) >= least
        meets &= np.minimum(box[:, 4], area[4]) - np.maximum(box[:, 1], area[1]) >= least
        meets &= box[:, 5] > area[2] + (-self.play if behind else self.touch)
        if reach is not None:
            meets &= box[:, 2] < area[5] + reach
        return others[meets]

    @staticmethod
    def _groups(boxes, area, spacing, budget):
        wide = np.minimum(boxes[:, 3:5].max(0), area[3:5]) - np.maximum(boxes[:, :2].min(0), area[:2])
        if np.prod(wide) / spacing ** 2 <= budget:
            return [np.arange(len(boxes))]
        return [[k] for k in np.argsort(boxes[:, 2])]

    def _hits(self, pieces, direction, shift, grid):
        low, high, gap, corner, columns, rows = grid
        boxes, triangles, whose = self.box(direction), [], []
        for k, i in enumerate(pieces):
            if (boxes[i][:2] + shift[:2] > high).any() or (boxes[i][3:5] + shift[:2] < low).any():
                continue
            turned, least, most = self.turned(int(i), direction)
            near = ((least + shift[:2] <= high) & (most + shift[:2] >= low)).all(1)
            triangles.append(turned[near] + shift)
            whose.append(np.full(int(near.sum()), k))
        if not triangles:
            return Hits(np.zeros(0, int), np.zeros(0), np.zeros(0, bool), np.zeros(0, int))
        triangles, whose = np.concatenate(triangles), np.concatenate(whose)
        ray, height, triangle = cast(triangles, gap, corner, columns, rows)
        return Hits(ray, height, facing_up(triangles)[triangle], whose[triangle])

    # ------------------------------------------------------------ who stands in the way
    def blockers(self, movers, others, direction, *, reach=None, offset=None, bites=None, most=None, sunk={}):
        """Which of the others stand in front of the movers going along the direction for `reach` (None: for ever).
        `bites` says how wide a bite each piece may take: a thread or a snap. Of the pieces in `sunk` the metal
        does not count that the movers stand in already in the seat (drawn_in). Stops early once `most` are found."""
        movers, others = list(movers), [int(j) for j in others]
        place = (0, 0, 0) if offset is None else tuple(np.round(offset, 6))
        known = self.known.setdefault((tuple(movers), self.key(direction), reach, place), {})
        ask = [j for j in others if j not in known]
        found = lambda: [j for j in others if known.get(j)]
        if most is not None and len(found()) >= most:
            return found()
        asked = dict(direction=direction, reach=reach, offset=offset, sunk=sunk)
        for look in self.look(movers, ask, direction, self.fit, offset=offset, reach=reach):
            hit = self._struck(look, reach, sunk) if len(look.mover.ray) and len(look.other.ray) else None
            for k, j in enumerate(map(int, look.others)):
                rays = np.zeros(0, int) if hit is None else np.unique(look.other.ray[hit & (look.other.whose == k)])
                known[j] = self._bars(movers, j, rays, look, asked, (bites or {}).get(j, self.fit))
            if most is not None and len(found()) >= most:
                return found()
        for j in ask:
            known.setdefault(j, False)
        return found()

    def _struck(self, look, reach, sunk):
        hit = struck(look, reach, self.touch)
        whose = {k: sunk[int(j)] for k, j in enumerate(look.others) if int(j) in sunk}
        return hit & ~drawn_in(look, self.touch, whose) if whose and hit.any() else hit

    def _bars(self, movers, other, rays, look, asked, allowed):
        """Is this strike wider than allowed? A narrow one is looked at again with rays three times closer."""
        if not len(rays):
            if look.spacing > self.fit * 1.5:
                self.coarse[(movers[0], other)] = look.spacing
            return False
        if holds_square(rays, look.columns, int(np.ceil(allowed / look.spacing)) + 1):
            return True
        return self._bars_closely(movers, other, self._window(rays, look), asked, allowed)

    def _bars_closely(self, movers, other, window, asked, allowed):
        box, answer = self.box(asked['direction'])[other], False
        blade = min(box[3] - box[0], box[4] - box[1]) < self.fit * 1.05
        for near in self.look(movers, [other], asked['direction'], self.fit / 3, offset=asked['offset'],
                              reach=asked['reach'], window=window):
            if not len(near.mover.ray) or not len(near.other.ray):
                continue
            rays = np.unique(near.other.ray[self._struck(near, asked['reach'], asked['sunk'])])
            side = max(2, int(np.ceil(allowed / near.spacing - 1e-6)))
            answer = holds_square(rays, near.columns, side) or (blade and len(rays) >= 6)
            if near.spacing > self.fit and not answer:
                self.coarse[(movers[0], other)] = near.spacing
        return bool(answer)

    @staticmethod
    def _window(rays, look):
        x, y = rays % look.columns, rays // look.columns
        low = look.corner + look.spacing * np.array([x.min() - 1.5, y.min() - 1.5])
        return low, look.corner + look.spacing * np.array([x.max() + 1.5, y.max() + 1.5])

    def too_thin(self, movers, direction):
        """Is the movers' whole shadow narrower than the fit, so that nothing they strike could be seen?"""
        box = self.box(direction)[list(movers)]
        return bool((np.minimum(box[:, 3] - box[:, 0], box[:, 4] - box[:, 1]) < self.fit * 1.05).all())

    # ------------------------------------------------------------ who touches, who shares room
    def neighbours(self, piece, others, direction):
        """Who stops this piece going along the direction within the play, who stops it going back, and who fills the
        same room."""
        ahead, behind, sharing = set(), set(), set()
        for look in self.look([piece], others, direction, self.fit / 3, reach=self.play, behind=True,
                              budget=RAY_BUDGET // 5):
            if not len(look.mover.ray) or not len(look.other.ray):
                continue
            on, back = self._leaning(look)
            for k in np.unique(look.other.whose):
                j, mine = int(look.others[k]), look.other.whose == k
                if holds_square(look.other.ray[on & mine], look.columns, 2):
                    ahead.add(j)
                if holds_square(look.other.ray[back & mine], look.columns, 2):
                    behind.add(j)
                if self._share(piece, j, in_both(look, k, self.touch), look, direction):
                    sharing.add(j)
        return ahead, behind, sharing

    def _leaning(self, look):
        """Faces of the others that the mover meets within the play: going on, and going back."""
        slack, reach = max(self.touch, self.fit), self.play - self.touch
        line = Heights.for_look(look, self.play)
        faces = line.keys(look.other, slice(None))
        front = line.sorted(look.mover, look.mover.leaving)
        rear = line.sorted(look.mover, ~look.mover.leaving)
        on = ~look.other.leaving & line.any_between(front, faces - reach, faces + slack)
        back = look.other.leaving & line.any_between(rear, faces - slack, faces + reach)
        return on, back

    def _share(self, piece, other, rays, look, direction):
        """Is the shared room at least as wide as the fit? Seen narrow and from too far apart: look again there."""
        side = lambda gap: max(2, int(np.ceil(self.fit / gap - 1e-6)))
        if holds_square(rays, look.columns, side(look.spacing)):
            return True
        if not len(rays) or look.spacing <= self.fit / 2:
            return False
        for near in self.look([piece], [other], direction, self.fit / 3, reach=self.play, behind=True,
                              window=self._window(rays, look)):
            if len(near.mover.ray) and len(near.other.ray):
                if holds_square(in_both(near, 0, self.touch), near.columns, side(near.spacing)):
                    return True
        return False

    def shares_room(self, pieces, others, direction, budget=RAY_BUDGET // 5):
        """Which of the others fill the same room as any of the pieces, seen along one direction."""
        found = set()
        for i in pieces:
            ask = [j for j in others if j not in found]
            for look in self.look([i], ask, direction, self.fit / 3, reach=self.play, behind=True, budget=budget):
                if len(look.mover.ray) and len(look.other.ray):
                    for k in np.unique(look.other.whose):
                        if self._share(i, int(look.others[k]), in_both(look, k, self.touch), look, direction):
                            found.add(int(look.others[k]))
        return found

    # ------------------------------------------------------------ how much
    def shared_width(self, a, b, direction):
        """How wide the room is that two pieces both fill, seen along the direction, and where."""
        return self._measured(a, b, direction, lambda look: in_both(look, 0, self.touch), self.play)

    def lip_width(self, a, b, direction):
        """How wide b stands in front of a, going along the direction, and where."""
        rays = lambda look: np.unique(look.other.ray[struck(look, None, self.touch)])
        return self._measured(a, b, direction, rays, None)

    def _measured(self, a, b, direction, rays_of, reach):
        widest, places = 0., np.zeros((0, 2))
        for look in self.look([a], [b], direction, self.fit / 3, reach=reach, behind=True, budget=RAY_BUDGET // 5):
            if not len(look.mover.ray) or not len(look.other.ray):
                continue
            rays = rays_of(look)
            if len(rays):
                widest = max(widest, widest_square(rays, look.columns) * look.spacing)
                cells = np.stack([rays % look.columns, rays // look.columns], 1)
                places = np.concatenate([places, look.corner + look.spacing * cells])
        return widest, places

    def gap(self, a, b, directions=((0, 0, 1), (0, 1, 0), (1, 0, 0))):
        """The least distance between two facing faces, or None when they are further apart than the play."""
        least = None
        for direction in directions:
            for look in self.look([a], [b], direction, self.fit / 3, reach=self.play, behind=True,
                                  budget=RAY_BUDGET // 5):
                if len(look.mover.ray) and len(look.other.ray):
                    for distance in self._distances(look):
                        least = distance if least is None else min(least, distance)
        return least

    def _distances(self, look):
        """The gap ahead and the gap behind, each seen by at least four rays."""
        slack, line = max(self.touch, self.fit), Heights.for_look(look, self.play)
        mover, other = look.mover, look.other
        pairs = ((line.sorted(mover, mover.leaving), line.keys(other, ~other.leaving)),
                 (line.sorted(other, other.leaving), line.keys(mover, ~mover.leaving)))
        for near, far in pairs:
            place = np.searchsorted(near, far + slack) - 1
            distance = np.sort((far - near[place])[place >= 0]) if len(near) else np.zeros(0)
            distance = distance[distance <= self.play]
            if len(distance) >= 4:
                yield max(0., float(distance[3]))

    # ------------------------------------------------------------ directions a body suggests by itself
    def long_axes(self, piece):
        """The three axes of its surface, the longest last."""
        triangles = self.triangles[piece]
        normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
        area = np.linalg.norm(normals, axis=1)
        middles = triangles.mean(1)
        middles = middles - np.average(middles, axis=0, weights=area)
        spread, axes = np.linalg.eigh((middles * area[:, None]).T @ middles)
        return spread, axes.T

    def own_ways(self, movers):
        """Its long axes and its largest flat faces, both ways, without the six main directions."""
        piece = max(movers, key=lambda i: self.volumes[i])
        triangles = self.triangles[piece]
        normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
        area = np.linalg.norm(normals, axis=1)
        real = area > 1e-12
        normals, area = normals[real] / area[real, None], area[real]
        normals = normals * np.where(normals @ [1, 1e-3, 1e-6] < 0, -1, 1)[:, None]
        faces, which = np.unique(np.round(normals * 50), axis=0, return_inverse=True)
        sizes = np.bincount(which.ravel(), area)
        flat = [faces[k] / np.linalg.norm(faces[k]) for k in np.argsort(-sizes)[:3] if sizes[k] > .08 * area.sum()]
        ways = [*self.long_axes(piece)[1], *flat]
        return [tuple(way * sign) for way in ways for sign in (1, -1) if max(abs(way)) < .9999]

    def round_axis(self, piece):
        """The axis it would turn about: the one about which its surface is most alike all round."""
        spread, axes = self.long_axes(piece)
        return axes[2] if spread[1] - spread[0] < spread[2] - spread[1] else axes[0]
