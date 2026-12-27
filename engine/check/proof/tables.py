"""What is made from an order: the machine, the answers a page looks up, and sizes beside the published ones."""
import csv
import json
import os

import numpy as np

from proof import joints
from proof.files import save_glb
from proof.moves import is_list_of_legs, tool_room
from proof.order import legs
from proof.prove import Proof
from proof.rays import AXES


# ---------------------------------------------------------------- the machine
def build(solids, record, out, jobs):
    """The machine the steps make, and nothing else. A refused order makes no machine."""
    proof = Proof(solids, record, jobs).run()
    if not proof.order.rows:
        proof.report.refuse('NO ROWS   a machine is built from a record with a row for each kind')
    if proof.report.refused:
        print('\n'.join(['NOT BUILT', proof.verdict(), *proof.report.refused]))
        return 1
    order, end = proof.order, proof.order.finished
    extras = {order.name(i): dict(kind=order.field(i, 'kind'), step=order.brought[i]) for i in end}
    save_glb(out, {order.name(i): solids.meshes[i] for i in end}, extras,
             dict(verdict=proof.verdict(), not_judged=dict(proof.report.unseen)))
    lines = [line for line in (kind_line(order, row, end) for row in order.rows) if line]
    table = os.path.splitext(out)[0] + '.csv'
    with open(table, 'w', newline='') as file:
        writer = csv.DictWriter(file, lines[0])
        writer.writeheader()
        writer.writerows(lines)
    print(proof.verdict())
    print(weight_line(end, lines, out, table))
    print(furthest_line(lines))
    return 0


def kind_line(order, row, end):
    pieces = [i for i in order.match(row['pieces']) if i in end]
    if not pieces:
        return None
    first, volume = pieces[0], order.solids.volumes[pieces[0]]
    size = np.ptp(order.solids.meshes[first][0], axis=0)
    mass = volume * row['density'] / 1000 if row.get('density') else None
    published, miss = row.get('published') or {}, []
    if published.get('mass_g') and mass:
        miss.append(mass / published['mass_g'] - 1)
    if published.get('size'):
        miss += list(np.sort(size) / np.sort(published['size']) - 1)
    return dict(kind=row.get('kind'), count=len(pieces), first_step=order.brought[first], volume_mm3=round(volume, 4),
                size=' x '.join(f'{x:.2f}' for x in size), mass_g='no density' if mass is None else round(mass, 5),
                material=row.get('material', ''),
                worst_miss_percent=round(100 * max(miss, key=abs), 1) if miss else 'nothing published')


def weight_line(end, lines, out, table):
    total = sum(line['mass_g'] * line['count'] for line in lines if line['mass_g'] != 'no density')
    without = sum(line['mass_g'] == 'no density' for line in lines)
    note = f' without {without} kinds that give no density' if without else ''
    return f'{len(end)} pieces of {len(lines)} kinds, {total:.3f} g{note}; {out}, {table}'


def furthest_line(lines):
    known = [line for line in lines if line['worst_miss_percent'] != 'nothing published']
    known.sort(key=lambda line: -abs(line['worst_miss_percent']))
    named = ', '.join(f'{line["kind"]} {line["worst_miss_percent"]:+.1f}%' for line in known[:6]) or 'no row gives one'
    return f'{len(known)} of {len(lines)} kinds have a published figure. Furthest from it: {named}'


# ---------------------------------------------------------------- sizes
def measure(solids, record, changed, jobs):
    """Sizes beside the published ones, worst first. With a second model in which one master size was changed: which
    kinds did not follow."""
    proof = Proof(solids, record, jobs)
    order = proof.order
    lines = [line for line in (kind_line(order, row, list(range(len(solids.names)))) for row in order.rows) if line]
    known = [line for line in lines if line['worst_miss_percent'] != 'nothing published']
    print(furthest_line(lines))
    for line in sorted(known, key=lambda line: -abs(line['worst_miss_percent'])):
        print(f'  {line["worst_miss_percent"]:+7.1f}%  {line["kind"]}  {line["size"]}  {line["mass_g"]} g')
    if changed is not None:
        print_followers(order, changed)
    return 0


def print_followers(order, changed):
    still, moved, gone = [], [], []
    for row in order.rows:
        names = [order.name(i) for i in order.match(row.get('pieces', []))]
        if any(name not in changed for name in names):
            gone.append(row.get('kind'))
            continue
        apart = max((_apart(order.solids.meshes[order.solids.index[name]][0], changed[name][0]) for name in names),
                    default=0)
        (moved if apart > order.solids.touch else still).append(row.get('kind'))
    print(f'After the change {len(moved)} kinds moved or grew, {len(still)} did not, {len(gone)} are gone')
    print('  did not follow:', ', '.join(map(str, still)) or 'none')
    if gone:
        print('  gone:', ', '.join(map(str, gone)))


def _apart(before, after):
    return float(np.abs(np.r_[before.min(0) - after.min(0), before.max(0) - after.max(0)]).max())


# ---------------------------------------------------------------- answers for a page
def answers(solids, record, out, jobs):
    """For every body and each direction out: who stands in the way. With that a page can answer any order."""
    proof = Proof(solids, record, jobs).run()
    bodies = [body_answers(proof, arrival, move) for arrival, move in zip(proof.order.arrivals, proof.moves)]
    json.dump(dict(covers='rigid pieces along the straight ways and legs listed, against every other piece of the same '
                          'bench. Whoever is not in "blocked_by" was looked at and is clear',
                   verdict=proof.verdict(), refused=proof.report.refused, not_judged=dict(proof.report.unseen),
                   bodies=bodies), open(out, 'w'))
    print(proof.verdict())
    size = os.path.getsize(out) / 1e6
    print(f'{len(bodies)} bodies, {len(AXES)} directions and their own way; {out} ({size:.1f} MB)')
    return 1 if proof.report.refused else 0


def body_answers(proof, arrival, move):
    order, pieces = proof.order, arrival.pieces
    rest = [j for j in order.benches[arrival.bench] if j not in pieces]
    said = dict(body=arrival.body, bench=arrival.bench, step=arrival.id, pieces=[order.name(i) for i in pieces])
    if move['state'] == 'not judged' or 'turning' in move:
        return dict(said, not_judged=move.get('why', 'comes in along a way that turns'))
    routes = [[legs([-x for x in direction])[0]] for direction in AXES]
    way = move.get('way')
    if way and (is_list_of_legs(way) or order.solids.key(-np.asarray(way)) not in AXES):
        routes.append(legs(way))
    said['out'] = [route_answer(order, pieces, rest, route) for route in routes]
    for i in pieces:
        if isinstance(order.field(i, 'tool'), dict) and len(pieces) == 1 and way:
            last = way[-1][:3] if is_list_of_legs(way) else way
            hits, swing = tool_room(order, i, tuple(-np.asarray(last, float)), rest)
            said.update(tool_blocked_by=hits, swing=swing)
    return said


def route_answer(order, pieces, rest, route):
    """One way out, leg by leg: how far, and who stands in it."""
    told = []
    for leg in route:
        hits = order.solids.blockers(pieces, rest, leg.direction, reach=leg.length, bites=order.bites(pieces),
                                     offset=leg.offset if np.any(leg.offset) else None)
        told.append(dict(along=[float(x) + 0. for x in leg.direction], blocked_by=[order.name(j) for j in hits],
                         **({} if leg.length is None else dict(length=leg.length))))
    return told[0] if len(told) == 1 else dict(legs=told)


# ---------------------------------------------------------------- two sections that were never compared
def clash(solids, sections, jobs):
    """Every pair of pieces from different sections that fills the same room, deepest first."""
    of = {i: name for name, pieces in sections.items() for i in pieces}
    shares = joints.contacts(solids, [AXES[0]], jobs).shares
    found = [(joints.bite(solids, i, j, AXES[0]), i, j) for i, j in shares if of[i] != of[j]]
    found = sorted((pair for pair in found if pair[0]), reverse=True)
    pairs = len(sections) * (len(sections) - 1) // 2
    print(f'{len(found)} pairs of pieces share room, between {len(sections)} sections ({pairs} pairs of sections)')
    for deep, i, j in found:
        print(f'  {deep:.2f} deep: {of[i]}/{solids.names[i]} and {of[j]}/{solids.names[j]}')
    return 1 if found else 0
