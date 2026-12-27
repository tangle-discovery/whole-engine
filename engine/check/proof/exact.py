"""What the CAD kernel knows about solids that came out of a STEP file: is it one closed solid with real surfaces, how
far is it from another, and how deep do the two stand in each other. No triangle decides any of it."""
import collections
import math
import os
import tempfile

import numpy as np
from OCP.BRep import BRep_Builder, BRep_Tool
from OCP.BRepAdaptor import BRepAdaptor_Curve, BRepAdaptor_Surface
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepBuilderAPI import (BRepBuilderAPI_Copy, BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon,
                                BRepBuilderAPI_MakeSolid, BRepBuilderAPI_MakeVertex, BRepBuilderAPI_Sewing,
                                BRepBuilderAPI_Transform)
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepClass3d import BRepClass3d_SolidClassifier
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.BRepGProp import BRepGProp
from OCP.BRepLProp import BRepLProp_SLProps
from OCP.GeomAbs import GeomAbs_BezierSurface, GeomAbs_BSplineSurface, GeomAbs_Line, GeomAbs_Plane
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt, gp_Trsf, gp_Vec
from OCP.GProp import GProp_GProps
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.Message import Message, Message_Gravity
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Reader, STEPControl_Writer
from OCP.TopAbs import (TopAbs_EDGE, TopAbs_FACE, TopAbs_IN, TopAbs_REVERSED, TopAbs_SHAPE, TopAbs_SHELL, TopAbs_SOLID)
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS, TopoDS_Compound, TopoDS_Shell

from proof.files import join
from proof.step import shape_mesh

SAME = 1e-5                 # the share of its volume a part may gain or lose by being saved and read again
FACETS = 12                 # so many small flats, and a curve was cut into them
SLIGHT = (.2, 29.9)         # degrees between two flats that stand in for one curve. A hexagon has 60, and a true 12-point nut has 12 corners of 30
POINTS = 200                # places at which the depth of a shared room is measured, at the most


def static(owner, name):
    """The kernel's Python names end in _s in some versions and not in others."""
    return getattr(owner, name + '_s', None) or getattr(owner, name)


for printer in static(Message, 'DefaultMessenger')().Printers():
    printer.SetTraceLevel(Message_Gravity.Message_Fail)         # or it prints a page for every file it writes


def inside(shape, kind, outside_of=TopAbs_SHAPE):
    walk, found = TopExp_Explorer(shape, kind, outside_of), []
    while walk.More():
        found.append(walk.Current())
        walk.Next()
    return found


def volume(shape):
    sums = GProp_GProps()
    static(BRepGProp, 'VolumeProperties')(shape, sums)
    return sums.Mass()


# ---------------------------------------------------------------- one part
def solid_faults(shape):
    """(what keeps it from being one closed solid with real surfaces, what it is in a few words)"""
    faces = [static(TopoDS, 'Face')(face) for face in inside(shape, TopAbs_FACE)]
    bare = sum(static(BRep_Tool, 'Surface')(face) is None for face in faces)
    if bare or not faces:
        return [f'TRIANGLES {bare} of {len(faces)} faces are triangles with no surface behind them'
                if bare else 'NOT SOLID the file holds no face'], 'nothing a shop could cut'
    return [*_skin_faults(shape), *_facet_faults(faces), *_change_faults(shape)], _in_words(shape, faces)


def _skin_faults(shape):
    solids = inside(shape, TopAbs_SOLID)
    loose = {'a skin that is not closed into a solid': inside(shape, TopAbs_SHELL, TopAbs_SOLID),
             'a loose face': inside(shape, TopAbs_FACE, TopAbs_SHELL),
             'a loose line': inside(shape, TopAbs_EDGE, TopAbs_FACE)}
    for what, found in loose.items():
        if found:
            yield f'NOT SOLID {what} ({len(found)} in all)'
    if len(solids) != 1:
        yield f'NOT SOLID {len(solids)} solids where one part was promised'
    for solid in solids:
        if not all(static(BRep_Tool, 'IsClosed')(shell) for shell in inside(solid, TopAbs_SHELL)):
            yield 'NOT SOLID its skin has a hole in it'
        if not BRepCheck_Analyzer(solid).IsValid():
            yield 'NOT SOLID the CAD kernel calls it invalid'
        if volume(solid) <= 0:
            yield f'NOT SOLID its volume is {volume(solid):.3f}: it is inside out or empty'


def is_flat(face):
    surface = BRepAdaptor_Surface(face)
    if surface.GetType() in (GeomAbs_BSplineSurface, GeomAbs_BezierSurface):
        return surface.UDegree() == 1 and surface.VDegree() == 1
    return surface.GetType() == GeomAbs_Plane


def normal_at(face, u, v):
    """The way out of the metal at a place of a face, or None at a point where a surface has none."""
    point, along_u, along_v = gp_Pnt(), gp_Vec(), gp_Vec()
    BRepAdaptor_Surface(face).D1(u, v, point, along_u, along_v)
    out = np.cross([along_u.X(), along_u.Y(), along_u.Z()], [along_v.X(), along_v.Y(), along_v.Z()])
    size = np.linalg.norm(out)
    return None if size < 1e-12 else out / size * (-1 if face.Orientation() == TopAbs_REVERSED else 1)


def _facet_faults(faces):
    """Triangles passed off as surfaces: flat faces with three straight edges, or rows of flats at a slight angle."""
    triangles, beside = 0, collections.defaultdict(list)
    for face in faces:
        if not is_flat(face):
            continue
        surface = BRepAdaptor_Surface(face)
        out = normal_at(face, (surface.FirstUParameter() + surface.LastUParameter()) / 2,
                        (surface.FirstVParameter() + surface.LastVParameter()) / 2)
        edges = [static(TopoDS, 'Edge')(edge) for edge in inside(face, TopAbs_EDGE)]
        real = [edge for edge in edges if not static(BRep_Tool, 'Degenerated')(edge)]
        triangles += len(real) == 3 and all(BRepAdaptor_Curve(edge).GetType() == GeomAbs_Line for edge in real)
        for edge in real if out is not None else []:
            beside[edge.TShape()].append(out)
    if triangles >= FACETS and triangles >= .3 * len(faces):
        yield f'TRIANGLES {triangles} of its {len(faces)} faces are flat triangles'
        return
    angles = [math.degrees(math.acos(np.clip(np.dot(*two), -1, 1))) for two in beside.values() if len(two) == 2]
    slight = sum(SLIGHT[0] < angle < SLIGHT[1] for angle in angles)
    if slight >= FACETS:
        yield f'TRIANGLES {slight} edges between flats at a slight angle: a curve was cut into flats'


def _change_faults(shape):
    """Written to a file and read again, a good part is the same part."""
    before = volume(shape)
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, 'again.step')
        save_step(shape, path)
        reader = STEPControl_Reader()
        reader.ReadFile(path)
        reader.TransferRoots()
        after = reader.OneShape()
    now = 0. if after is None or after.IsNull() else volume(after)
    if abs(now - before) > SAME * abs(before) or len(inside(after, TopAbs_SOLID)) != len(inside(shape, TopAbs_SOLID)):
        yield f'CHANGES   saved and read again, its volume goes from {before:.3f} to {now:.3f}'


def save_step(shape, path):
    writer = STEPControl_Writer()
    writer.Transfer(shape, STEPControl_AsIs)
    if int(writer.Write(path)) != 1:
        raise ValueError(f'{path} could not be written')


def _in_words(shape, faces):
    kinds = collections.Counter()
    for face in faces:
        kind = str(BRepAdaptor_Surface(face).GetType()).split('GeomAbs_')[-1]
        kinds[''.join(c for c in kind if c.isalpha()).lower().replace('surface', '') or 'other'] += 1
    said = ', '.join(f'{n} {kind}' for kind, n in kinds.most_common())
    return f'{volume(shape):.1f} mm3, {len(faces)} faces ({said})'


# ---------------------------------------------------------------- two parts
def nearest(a, b):
    """The kernel's own search for the nearest places. 0 when the two touch, or fill the same room."""
    found = BRepExtrema_DistShapeShape(a, b)
    if not found.IsDone() or found.NbSolution() < 1:
        raise ValueError('the CAD kernel finds no nearest place')
    return found


def between_faces(a, b, kind):
    """The gap between the "flat" faces of two parts, or the "round" ones: then a hole of one is held against the round
    outside of the other, so that two parts of one diameter, face to face, do not touch each other's outside there."""
    a, b = (_by_shape(shape) for shape in (a, b))
    sides = [('flat', 'flat')] if kind == 'flat' else [('hollow', 'full'), ('full', 'hollow')]
    sides = [(x, y) for x, y in sides if a[x] and b[y]]
    if kind == 'round' and not sides:
        sides = [(x, y) for x in ('hollow', 'full') for y in ('hollow', 'full') if a[x] and b[y]]
    if not sides:
        raise ValueError(f'one of them has no {kind} face')
    return min(nearest(_together(a[x]), _together(b[y])).Value() for x, y in sides)


def _by_shape(shape):
    found = collections.defaultdict(list)
    for face in inside(shape, TopAbs_FACE):
        face = static(TopoDS, 'Face')(face)
        found['flat' if is_flat(face) else 'hollow' if _is_hollow(face) else 'full'].append(face)
    return found


def _is_hollow(face):
    """Does the surface bend towards the open side, as the wall of a hole does?"""
    surface = BRepAdaptor_Surface(face)
    bend = BRepLProp_SLProps(surface, (surface.FirstUParameter() + surface.LastUParameter()) / 2,
                             (surface.FirstVParameter() + surface.LastVParameter()) / 2, 2, 1e-9)
    if not bend.IsCurvatureDefined():
        return False
    strongest = max(bend.MaxCurvature(), bend.MinCurvature(), key=abs)
    return strongest * (-1 if face.Orientation() == TopAbs_REVERSED else 1) > 0


def _together(faces):
    builder, some = BRep_Builder(), TopoDS_Compound()
    builder.MakeCompound(some)
    for face in faces:
        builder.Add(some, face)
    return some


def shared_depth(a, b):
    """How deep two solids stand in each other: the furthest any place on one's skin lies below the skin of the other.
    0 when they only touch.

    Two places a millimetre apart differ in depth by a millimetre at most. So every place that was measured limits the
    depth of all the others, and the next one to measure is the one that could still be the deepest."""
    cut = BRepAlgoAPI_Common(a, b)
    room, skins = cut.Shape() if cut.IsDone() else None, [inside(a, TopAbs_SHELL), inside(b, TopAbs_SHELL)]
    if room is None or room.IsNull():
        raise ValueError('the CAD kernel cannot cut the two with each other')
    if not inside(room, TopAbs_SOLID):
        return 0.
    places = _spread_over(*shape_mesh(room, .01, join))
    could_be, deepest = np.full(len(places), np.inf), 0.
    for _ in range(min(POINTS, len(places))):
        place = places[np.argmax(could_be)]
        depth = max(min(_from(place, shell) for shell in skin) for skin in skins)
        deepest = max(deepest, depth)
        could_be = np.minimum(could_be, depth + np.linalg.norm(places - place, axis=1))
        if could_be.max() < deepest * 1.02 + .002:
            break
    return deepest


def _spread_over(corners, faces):
    """The corners of a mesh, and places on its triangles about as far apart as a few thousand of them allow."""
    triangles = corners[faces]
    sides = np.linalg.norm(triangles - np.roll(triangles, 1, 1), axis=2).max(1)
    area = np.linalg.norm(np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]), axis=1) / 2
    step = max(math.sqrt(area.sum() / 3000), 1e-3)
    places = [corners, triangles.mean(1)]
    for parts in range(2, 60):
        some = triangles[np.minimum(np.ceil(sides / step), 59) == parts]
        share = np.array([(i, j, parts - i - j) for i in range(parts + 1) for j in range(parts + 1 - i)]) / parts
        places.append(np.einsum('pc,tcx->tpx', share, some).reshape(-1, 3))
    return np.unique(np.concatenate(places).round(6), axis=0)


def _from(place, shell):
    return nearest(BRepBuilderAPI_MakeVertex(gp_Pnt(*map(float, place))).Vertex(), shell).Value()


def share_a_line(a, b, starts, way, least):
    """Do both solids hold more than `least` of any of these straight lines, on their real surfaces?"""
    cuts = [IntCurvesFace_ShapeIntersector(), IntCurvesFace_ShapeIntersector()]
    for cut, shape in zip(cuts, (a, b)):
        cut.Load(shape, 1e-6)
    for start in starts:
        stops = []
        for cut in cuts:
            cut.Perform(gp_Lin(gp_Pnt(*map(float, start)), gp_Dir(*map(float, way))), -1e6, 1e6)
            stops += [cut.WParameter(k) for k in range(1, cut.NbPnt() + 1)]
        stops.sort()
        for low, high in zip(stops, stops[1:]):
            middle = gp_Pnt(*map(float, start + way * (low + high) / 2))
            if high - low > least and all(BRepClass3d_SolidClassifier(shape, middle, 1e-6).State() == TopAbs_IN
                                          for shape in (a, b)):
                return True
    return False


def way_into(a, b, bite=0.):
    """(how far b has to go, and which way, to touch a at their nearest place). With a bite they already stand in each
    other that deep, as a thread or a press does, and the way is the one on which they bite deeper."""
    found = nearest(a, b)
    if bite and found.Value() <= 1e-4:
        return 0., _into_the_face(a, b, found.PointOnShape1(1), bite)
    for k in range(1, found.NbSolution() + 1):
        on_a, on_b = found.PointOnShape1(k), found.PointOnShape2(k)
        way = np.array([on_a.X() - on_b.X(), on_a.Y() - on_b.Y(), on_a.Z() - on_b.Z()])
        if found.Value() > 1e-4:
            return found.Value(), way / np.linalg.norm(way)
        for support, place, sign in ((found.SupportOnShape1(k), found.ParOnFaceS1, -1),
                                     (found.SupportOnShape2(k), found.ParOnFaceS2, 1)):
            if support.ShapeType() == TopAbs_FACE:
                out = normal_at(static(TopoDS, 'Face')(support), *_on_face(place, k))
                if out is not None:
                    return found.Value(), sign * out
    return 0., _into_the_face(a, b, found.PointOnShape1(1))


def _into_the_face(a, b, near, bite=0.):
    """Two parts touch, and the kernel named an edge of it. Somewhere near it a face of one lies on the other, or bites
    into it: a step of .05 out of that face stands in the other's metal, and a step back by the bite and .05 does not.
    That is the way in. Along a thread the step back still stands in metal, for a stud that slides bites no deeper."""
    near, dice = [near.X(), near.Y(), near.Z()], np.random.default_rng(0)
    for one, other, sign in ((a, b, -1), (b, a, 1)):
        corners, faces = shape_mesh(one, .01, join)
        triangles = corners[faces]
        out = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
        area = np.linalg.norm(out, axis=1)
        some = dice.choice(len(faces), 3000, p=area / area.sum())
        share = dice.dirichlet((1, 1, 1), 3000)
        places, ways = np.einsum('pc,pcx->px', share, triangles[some]), out[some] / area[some, None]
        for k in np.argsort(np.linalg.norm(places - near, axis=1))[:600]:
            if (_from(places[k] + .05 * ways[k], other) < 1e-6
                    and _from(places[k] - (bite + .05) * ways[k], other) > 1e-6):
                return sign * ways[k]
    raise ValueError('they touch at an edge only, so no way into the metal is known')


def _on_face(place, k):
    try:
        return place(k)
    except TypeError:                                           # older bindings want room for the two numbers
        return place(k, 0., 0.)


# ---------------------------------------------------------------- the same solid, spoiled (spoil.py)
def shifted(shape, by):
    move = gp_Trsf()
    move.SetTranslation(gp_Vec(*map(float, by)))
    return BRepBuilderAPI_Transform(shape, move, True).Shape()


def without_a_face(shape):
    """The skin with its smallest face left out, as a sewing that failed would leave it."""
    builder, shell, faces = BRep_Builder(), TopoDS_Shell(), inside(shape, TopAbs_FACE)
    builder.MakeShell(shell)
    for face in sorted(faces, key=_area)[1:]:
        builder.Add(shell, face)
    return shell


def _area(face):
    sums = GProp_GProps()
    static(BRepGProp, 'SurfaceProperties')(face, sums)
    return sums.Mass()


def in_triangles(shape, tolerance=.3):
    """What a triangle model becomes when it is saved as STEP: a closed solid of flat three-sided faces."""
    corners, faces = shape_mesh(BRepBuilderAPI_Copy(shape).Shape(), tolerance, join)
    sewing = BRepBuilderAPI_Sewing(1e-4)
    for triangle in corners[faces]:
        outline = BRepBuilderAPI_MakePolygon(*(gp_Pnt(*map(float, corner)) for corner in triangle), True)
        if outline.IsDone():
            face = BRepBuilderAPI_MakeFace(outline.Wire())
            if face.IsDone():
                sewing.Add(face.Face())
    sewing.Perform()
    shells = inside(sewing.SewedShape(), TopAbs_SHELL)
    return BRepBuilderAPI_MakeSolid(static(TopoDS, 'Shell')(shells[0])).Solid()
