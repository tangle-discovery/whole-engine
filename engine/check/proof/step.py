"""STEP files to meshes. Needs OpenCascade (`OCP`, which comes with build123d and cadquery)."""
import sys

import numpy as np
from OCP.BRep import BRep_Tool
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_ChildIterator, TDF_Label
from OCP.TDocStd import TDocStd_Document
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool as Tool

to_face = getattr(TopoDS, 'Face_s', None) or getattr(TopoDS, 'Face')


def children(label):
    """The list class of older OpenCascade is gone in version 8; this works in both."""
    walk, found = TDF_ChildIterator(label), []
    while walk.More():
        found.append(walk.Value())
        walk.Next()
    return found


def called(label):
    name = TDataStd_Name()
    return name.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), name) else ''


def face_mesh(face):
    where = TopLoc_Location()
    mesh = BRep_Tool.Triangulation_s(face, where)
    if mesh is None:
        return None
    move = where.Transformation()
    points = [mesh.Node(k).Transformed(move) for k in range(1, mesh.NbNodes() + 1)]
    corners = np.array([(p.X(), p.Y(), p.Z()) for p in points])
    faces = np.array([mesh.Triangle(k).Get() for k in range(1, mesh.NbTriangles() + 1)], int) - 1
    return corners, faces[:, ::-1] if face.Orientation() == TopAbs_REVERSED else faces


def shape_mesh(shape, tolerance, join):
    """One thread on purpose: with several, a watch of 13 MB ran out of 4 GB."""
    BRepMesh_IncrementalMesh(shape, tolerance, False, 0.35, False)
    walk, meshes = TopExp_Explorer(shape, TopAbs_FACE), []
    while walk.More():
        mesh = face_mesh(to_face(walk.Current()))
        if mesh is not None:
            meshes.append(mesh)
        walk.Next()
    return join(meshes) if meshes else (np.zeros((0, 3)), np.zeros((0, 3), int))


def read_step(path, tolerance, free_name, join):
    return {name: shape_mesh(shape, tolerance, join) for name, shape in step_shapes(path, free_name).items()}


def step_shapes(path, free_name):
    """Every named shape in the file, where it stands."""
    document, reader = TDocStd_Document(TCollection_ExtendedString('step')), STEPCAFControl_Reader()
    reader.SetNameMode(True)
    if int(reader.ReadFile(path)) != 1:
        sys.exit(f'{path} cannot be read as STEP')
    reader.Transfer(document)
    pieces = {}

    def walk(label, place, name):
        real = label
        if Tool.IsReference_s(label):
            real = TDF_Label()
            Tool.GetReferredShape_s(label, real)
        name = called(label) or called(real) or name
        if Tool.IsAssembly_s(real):
            for part in children(real):
                if Tool.IsComponent_s(part):
                    walk(part, place.Multiplied(Tool.GetLocation_s(part)), name)
            return
        shape = Tool.GetShape_s(real)
        shape = shape.Located(place.Multiplied(shape.Location()))
        pieces[free_name(pieces, name or 'piece')] = shape
    for top in children(XCAFDoc_DocumentTool.ShapeTool_s(document.Main()).Label()):
        if Tool.IsShape_s(top) and Tool.IsFree_s(top):
            walk(top, TopLoc_Location(), '')
    return pieces
