"""Simple closed solids, for the cases with known answers."""
import numpy as np

from proof.faults import block
from proof.files import join

__all__ = ['arc', 'block', 'disc', 'gear', 'join', 'moved', 'ring', 'sphere']


def ring(profile, sides=96, at=(0, 0, 0)):
    """A profile of (radius, height) points turned round z."""
    angles, count = np.linspace(0, 2 * np.pi, sides, endpoint=False), len(profile)
    corners = np.array([(max(r, 1e-4) * np.cos(a), max(r, 1e-4) * np.sin(a), z) for a in angles for r, z in profile])
    side, point = np.divmod(np.arange(sides * count), count)
    here, up = side * count + point, side * count + (point + 1) % count
    on, on_up = (side + 1) % sides * count + point, (side + 1) % sides * count + (point + 1) % count
    return corners + at, np.concatenate([np.stack([here, on, up], 1), np.stack([up, on, on_up], 1)])


def disc(inner, outer, low, high, at=(0, 0, 0), sides=96):
    return ring([(inner, low), (outer, low), (outer, high), (inner, high)], sides, at)


def arc(inner, outer, low, high, open_degrees, sides=60):
    """A ring with a gap, like a snap ring. The gap is centred on +x."""
    half = np.radians(open_degrees / 2)
    profile = [(inner, low), (outer, low), (outer, high), (inner, high)]
    angles = np.linspace(half, 2 * np.pi - half, sides)
    corners = np.array([(r * np.cos(a), r * np.sin(a), z) for a in angles for r, z in profile])
    faces = []
    for k in range(sides - 1):
        for p in range(4):
            here, up, on, on_up = 4 * k + p, 4 * k + (p + 1) % 4, 4 * k + 4 + p, 4 * k + 4 + (p + 1) % 4
            faces += [[here, on, up], [up, on, on_up]]
    end = 4 * (sides - 1)
    faces += [[0, 1, 2], [0, 2, 3], [end, end + 2, end + 1], [end, end + 3, end + 2]]
    return corners, np.array(faces)


def sphere(radius, at, sides=48):
    angles = np.linspace(-np.pi / 2, np.pi / 2, 25)
    return ring([(radius * np.cos(a), radius * np.sin(a)) for a in angles], sides, at)


def moved(mesh, axis, degrees, about=(0, 0, 0)):
    corners, faces = mesh
    angle, k = np.radians(degrees), 'xyz'.index(axis)
    first, second = (k + 1) % 3, (k + 2) % 3
    turn = np.eye(3)
    turn[first, first] = turn[second, second] = np.cos(angle)
    turn[first, second], turn[second, first] = -np.sin(angle), np.sin(angle)
    return (corners - about) @ turn.T + about, faces


def gear(teeth, module, height, at=(0, 0, 0), phase=0., bore=4., twist=0., layers=1):
    """Straight flanks, a tooth 0.46 of the pitch wide at the pitch line. `twist` in radians over the height."""
    pitch, outline = teeth * module / 2, []
    flanks = ((pitch - 1.25 * module, .32), (pitch, .23), (pitch + module, .11))
    for k in range(teeth):
        middle, step = 2 * np.pi * (k + phase) / teeth, 2 * np.pi / teeth
        outline += [(r, middle - share * step) for r, share in flanks]
        outline += [(r, middle + share * step) for r, share in reversed(flanks)]
    radius, angle = np.array(outline).T
    levels, count = np.linspace(0, height, layers + 1), len(outline)
    corners = [np.c_[r * np.cos(angle + twist * z / height), r * np.sin(angle + twist * z / height),
                     np.full(count, z)] for r in (radius, np.full(count, bore)) for z in levels]
    return np.concatenate(corners) + at, _gear_faces(count, layers)


def _gear_faces(count, layers):
    corner = lambda inside, level, i: (inside * (layers + 1) + level) * count + i % count
    faces = []
    for i in range(count):
        for level in range(layers):
            for inside in (0, 1):
                a, b = corner(inside, level, i), corner(inside, level, i + 1)
                c, d = corner(inside, level + 1, i), corner(inside, level + 1, i + 1)
                faces += [[a, b, c], [c, b, d]] if not inside else [[a, c, b], [c, d, b]]
        for level in (0, layers):
            a, b = corner(0, level, i), corner(0, level, i + 1)
            c, d = corner(1, level, i), corner(1, level, i + 1)
            faces += [[a, c, b], [c, d, b]] if level == 0 else [[a, b, c], [c, b, d]]
    return np.array(faces)
