"""Solids in and out. A model becomes {name: (corners, triangles)}, every piece where it sits in the machine."""
import fnmatch
import json
import os
import struct
import sys

import numpy as np

COMPONENTS = {5120: ('i1', 127), 5121: ('u1', 255), 5122: ('<i2', 32767), 5123: ('<u2', 65535), 5125: ('<u4', 1),
              5126: ('<f4', 1)}
WIDTH = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}


def load(path, scale=1., tolerance=.01):
    """A .glb, an .npz, a .step, or a folder of them. In a folder each file is a section and its name goes in front."""
    if os.path.isdir(path):
        pieces = load_folder(path, tolerance)
    else:
        pieces = load_file(path, tolerance)
    return {name: (corners * scale, faces) for name, (corners, faces) in pieces.items() if len(faces)}


def load_file(path, tolerance):
    kind = path.lower().rsplit('.', 1)[-1]
    if kind in ('step', 'stp'):
        return load_step(path, tolerance)
    if kind == 'npz':
        return load_npz(path)
    if kind == 'glb':
        return load_glb(path)
    sys.exit(f'{path}: only .glb, .npz, .step or a folder of them')


def load_folder(path, tolerance):
    """STEP files hold one piece each; the others hold a section."""
    pieces = {}
    for name in sorted(os.listdir(path)):
        section, _, kind = name.rpartition('.')
        if kind.lower() in ('step', 'stp'):
            pieces[section] = join(list(load_step(os.path.join(path, name), tolerance).values()))
        elif kind.lower() in ('npz', 'glb'):
            found = load_file(os.path.join(path, name), tolerance)
            pieces.update({f'{section}/{piece}': mesh for piece, mesh in found.items()})
    if not pieces:
        sys.exit(f'{path} holds no .step, .npz or .glb')
    return pieces


def join(meshes):
    corners, faces, count = [], [], 0
    for some_corners, some_faces in meshes:
        corners.append(some_corners)
        faces.append(some_faces + count)
        count += len(some_corners)
    return np.concatenate(corners), np.concatenate(faces)


def free_name(taken, name):
    if name not in taken:
        return name
    return next(f'{name}#{k}' for k in range(2, len(taken) + 3) if f'{name}#{k}' not in taken)


def select(pieces, left_out):
    return {name: mesh for name, mesh in pieces.items() if not any(fnmatch.fnmatch(name, g) for g in left_out)}


# ---------------------------------------------------------------- numpy files, three ways of laying them out
def load_npz(path):
    store = np.load(path)
    if any(key.endswith('|V') for key in store.files):
        return {key[:-2]: (store[key].astype(float), store[key[:-2] + '|F'].astype(int))
                for key in store.files if key.endswith('|V')}
    if 'meta' in store.files:
        return load_numbered(store)
    if any(key.endswith(':v') for key in store.files):
        return load_packed(path, store)
    sys.exit(f'{path}: no arrays "name|V", "name:v" or "meta" with "V0"')


def placed(corners, faces, places):
    """One mesh in each of its places. A place that mirrors turns the triangles round."""
    for place in places:
        place = np.asarray(place, float).reshape(-1, 4)
        turned = faces[:, ::-1] if np.linalg.det(place[:, :3][:3]) < 0 else faces
        yield corners @ place[:3, :3].T + place[:3, 3], turned


def load_numbered(store):
    """"meta" is a list of {"name"} and mesh k is V{k}, F{k}, with its places in T{k}."""
    pieces = {}
    for k, about in enumerate(json.loads(str(store['meta']))):
        mesh = store[f'V{k}'].astype(float), store[f'F{k}'].astype(int)
        for corners, faces in placed(*mesh, store[f'T{k}']):
            pieces[free_name(pieces, about['name'])] = (corners, faces)
    return pieces


def load_packed(path, store):
    """"name:v" and "name:f", whole numbers in thousandths, placed by NAME.json beside the file or in ../out."""
    folder, name = os.path.split(os.path.abspath(path))
    name = name.rsplit('.', 1)[0] + '.json'
    places = next((p for p in (os.path.join(folder, name), os.path.join(folder, '..', 'out', name))
                   if os.path.exists(p)), None)
    if places is None:
        sys.exit(f'{path} needs {name} beside it or in ../out: {{"parts": [{{"id", "T"}}]}}')
    pieces = {}
    for part in json.load(open(places))['parts']:
        if part['id'] + ':v' not in store.files:
            print('no mesh for', part['id'], file=sys.stderr)
            continue
        corners = store[part['id'] + ':v']
        corners = corners.astype(float) / (1000 if corners.dtype.kind in 'iu' else 1)
        faces = store[part['id'] + ':f'].reshape(-1, 3).astype(int)
        for mesh in placed(corners, faces, part['T']):
            pieces[free_name(pieces, part['id'])] = mesh
    return pieces


def save_npz(path, pieces):
    arrays = {}
    for name, (corners, faces) in pieces.items():
        arrays[name + '|V'], arrays[name + '|F'] = corners.astype('f8'), faces.astype('i4')
    np.savez_compressed(path, **arrays)


# ---------------------------------------------------------------- GLB
class Glb:
    def __init__(self, path):
        data = open(path, 'rb').read()
        if data[:4] != b'glTF':
            sys.exit(f'{path} is not a GLB')
        size = struct.unpack('<I', data[12:16])[0]
        self.json, self.binary = json.loads(data[20:20 + size]), data[28 + size:]
        packed = [x for x in self.json.get('extensionsRequired', []) if 'draco' in x or 'meshopt' in x]
        if packed:
            sys.exit(f'{path} is packed for the web ({", ".join(packed)}); give the unpacked model')

    def numbers(self, k):
        entry = self.json['accessors'][k]
        view = self.json['bufferViews'][entry['bufferView']]
        kind, full = COMPONENTS[entry['componentType']]
        columns = WIDTH[entry['type']]
        width = np.dtype(kind).itemsize * columns
        step = view.get('byteStride', width)
        start = view.get('byteOffset', 0) + entry.get('byteOffset', 0)
        raw = np.frombuffer(self.binary, 'u1', (entry['count'] - 1) * step + width, start)
        raw = np.lib.stride_tricks.as_strided(raw, (entry['count'], width), (step, 1)).copy()
        values = raw.view(kind).reshape(-1, columns)
        return values / full if entry.get('normalized') else values

    def mesh(self, k):
        meshes = []
        for part in self.json['meshes'][k]['primitives']:
            corners = self.numbers(part['attributes']['POSITION'])
            faces = self.numbers(part['indices']) if 'indices' in part else np.arange(len(corners))
            meshes.append((corners, faces.reshape(-1, 3).astype(int)))
        return join(meshes)

    @staticmethod
    def place(node):
        if 'matrix' in node:
            return np.array(node['matrix'], float).reshape(4, 4).T
        x, y, z, w = node.get('rotation', (0, 0, 0, 1))
        place = np.eye(4)
        place[:3, :3] = np.array([[1 - 2 * (y*y + z*z), 2 * (x*y - z*w), 2 * (x*z + y*w)],
                                  [2 * (x*y + z*w), 1 - 2 * (x*x + z*z), 2 * (y*z - x*w)],
                                  [2 * (x*z - y*w), 2 * (y*z + x*w), 1 - 2 * (x*x + y*y)]])
        place[:3, :3] *= np.array(node.get('scale', (1, 1, 1)))
        place[:3, 3] = node.get('translation', (0, 0, 0))
        return place


def load_glb(path):
    glb, pieces = Glb(path), {}

    def walk(k, above):
        node = glb.json['nodes'][k]
        place = above @ glb.place(node)
        if 'mesh' in node:
            corners, faces = glb.mesh(node['mesh'])
            name = free_name(pieces, node.get('name') or f'node{k}')
            pieces[name] = (corners @ place[:3, :3].T + place[:3, 3], faces)
        for child in node.get('children', []):
            walk(child, place)
    for root in glb.json['scenes'][glb.json.get('scene', 0)]['nodes']:
        walk(root, np.eye(4))
    return pieces


def save_glb(path, pieces, extras, about):
    """One node for each piece. `about` goes into the file's own notes, so a viewer can say what was proven."""
    views, accessors, meshes, nodes, chunks, size = [], [], [], [], [], 0
    for name, (corners, faces) in pieces.items():
        corners, faces = corners.astype('<f4'), faces.astype('<u4').ravel()
        for array, target in ((corners, 34962), (faces, 34963)):
            views.append(dict(buffer=0, byteOffset=size, byteLength=array.nbytes, target=target))
            chunks.append(array.tobytes())
            size += array.nbytes
        first = len(accessors)
        accessors += [dict(bufferView=first, componentType=5126, count=len(corners), type='VEC3',
                           min=corners.min(0).tolist(), max=corners.max(0).tolist()),
                      dict(bufferView=first + 1, componentType=5125, count=faces.size, type='SCALAR')]
        nodes.append(dict(name=name, mesh=len(meshes), extras=extras.get(name, {})))
        meshes.append(dict(primitives=[dict(attributes=dict(POSITION=first), indices=first + 1)]))
    scene = dict(asset=dict(version='2.0', generator='bench.py', extras=about), scene=0,
                 scenes=[dict(nodes=list(range(len(nodes))))], nodes=nodes, meshes=meshes, accessors=accessors,
                 bufferViews=views, buffers=[dict(byteLength=size)])
    text = json.dumps(scene).encode()
    text += b' ' * (-len(text) % 4)
    with open(path, 'wb') as out:
        out.write(struct.pack('<4sII', b'glTF', 2, 28 + len(text) + size))
        out.write(struct.pack('<I4s', len(text), b'JSON') + text)
        out.write(struct.pack('<I4s', size, b'BIN\0') + b''.join(chunks))


# ---------------------------------------------------------------- STEP, through OpenCascade
def load_step(path, tolerance):
    try:
        from proof.step import read_step
    except ImportError as error:
        sys.exit(f'STEP needs OpenCascade ({error}). In the machine shop: . ~/shop/env.sh')
    return read_step(path, tolerance, free_name, join)
