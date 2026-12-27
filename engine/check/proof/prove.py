"""The whole judgement: every arrival, every joint, every tool, and what falls, tips, turns or carries a load.

A refusal is something the solids or the record show to be wrong. "Not judged" is something this tool cannot see. The
first line of the report counts both, by piece, so that nobody takes a thing nobody looked at for proven."""
import collections
import json
import re
import time

import numpy as np

from proof import joints, stand
from proof.moves import arrive, last_direction, say, tool_room
from proof.order import Order
from proof.rays import AXES

EXIT = {'refused': 1, 'not all judged': 3, 'clear': 0}


class Report:
    def __init__(self, refused=()):
        self.refused, self.unseen = list(refused), collections.OrderedDict()

    def refuse(self, line):
        self.refused.append(line)

    def unsure(self, why, what):
        """Not judged, and named: what, under why."""
        found = self.unseen.setdefault(why, [])
        if what not in found:
            found.append(what)

    @property
    def outcome(self):
        return 'refused' if self.refused else 'not all judged' if self.unseen else 'clear'


# ---------------------------------------------------------------- arrivals, some of them in other processes
def _arrive(k):
    order, arrivals = joints._shared['order'], joints._shared['arrivals']
    solids = order.solids
    solids.coarse, solids.looks = {}, 0
    result = arrive(order, arrivals[k])
    mine = {tag: row for tag, row in solids.known.items() if tag[0] == tuple(arrivals[k].pieces)}
    return result, mine, solids.coarse, solids.looks


def _stops(piece):
    turning = joints._shared['turning']
    return turning.stops(piece)


class Proof:
    """One run over one order. `run` fills the report; the machine itself is never changed."""

    def __init__(self, solids, record, jobs=1):
        self.solids, self.record, self.jobs = solids, record, jobs
        self.order = Order(record, solids)
        self.report = Report(self.order.refused)
        self.tools = collections.Counter()
        self.base, self.falling, self.tool_side, self.began = {}, {}, {}, time.time()

    def run(self):
        self._look()
        self._judge_record()
        for k, (arrival, move) in enumerate(zip(self.order.arrivals, self.moves)):
            self._judge_move(arrival, move)
            self._judge_tools(arrival, move)
            self._judge_tightening(arrival)
            self._judge_tipping(arrival)
            if arrival.last:
                self._judge_falls(arrival)
        self._judge_finished()
        for (i, j), gap in self.solids.coarse.items():
            why = f'two wide pieces, seen only with rays further apart than the fit ({self.solids.fit:g})'
            self.report.unsure(why, f'{self.name(i)} past {self.name(j)} ({gap:.2f})')
        return self

    def name(self, piece):
        return self.solids.names[piece]

    # ------------------------------------------------------------ looking at the solids
    def _look(self):
        solids, order = self.solids, self.order
        directions, rows = self._directions(), json.dumps(self.record.get('rows'))
        self.contacts = solids.keep(('contacts', str(directions)),
                                    lambda: joints.contacts(solids, directions, self.jobs))
        self.measured = solids.keep(('joints', rows), lambda: joints.measure_joints(order, self.jobs))
        self.ties = joints.judge_joints(order, self.measured, self.report)
        order.shares = solids.keep(('overlaps', rows), lambda: joints.measure_overlaps(order, self.contacts.shares,
                                                                                        self.measured))
        joints.judge_overlaps(order, self.report)
        joints._shared.update(order=order, arrivals=order.arrivals)
        self.moves = []
        for move, known, coarse, looks in joints.spread(_arrive, list(range(len(order.arrivals))), self.jobs):
            self.moves.append(move)
            solids.known.update(known)
            solids.coarse.update(coarse)
            solids.looks += looks

    def _directions(self):
        """The three main axes, and every way things fall in this order."""
        downs = [np.asarray(step['down'], float) for step in self.record['steps'] if 'down' in step]
        return [(0., 0., 1.), (1., 0., 0.), (0., 1., 0.), *(tuple(down / np.linalg.norm(down)) for down in downs)]

    # ------------------------------------------------------------ what the record leaves out
    def _judge_record(self):
        no_tool = [str(row.get('kind')) for row in self.order.rows
                   if joints_named(row) and not row.get('tool') and self.order.match(row.get('pieces', []))]
        if no_tool:
            self.report.refuse(f'NO TOOL   {len(no_tool)} kinds are screwed, pressed or snapped in and their rows name '
                               f'no tool: {", ".join(no_tool)}. Give one, or say what does it instead')
        for row in self.order.rows:
            kind = row.get('kind')
            if row.get('soft'):
                self._judge_soft(kind, row)
            elif 'spring' in str(kind).lower() and not row.get('bought'):
                self.report.unsure('called a spring, and its row says neither soft nor with what force', kind)
        if not self.order.rows:
            self.report.unsure('no rows given: threads, soft parts, tools and joints are unknown', 'the whole machine')
        for name in self.record.get('ignore', []):
            self.report.unsure('left out by "ignore" in the order file', name)
        for i, row in self.order.row_of.items():
            if row.get('undo') is False:
                self.report.unsure('goes in and does not come out again', self.name(i))

    def _judge_soft(self, kind, row):
        """A spring at its working length pushes back, and something has to press it while it goes in."""
        if 'force' not in row:
            self.report.unsure('soft, and its row does not say with what force it pushes back', kind)
        elif float(row['force']) > 0 and not row.get('pressed_by'):
            self.report.refuse(f'SPRINGS   "{kind}" pushes back with {float(row["force"]):g} N as drawn, and its row '
                               'does not say what presses it ("pressed_by")')

    # ------------------------------------------------------------ one arrival
    def _judge_move(self, arrival, move):
        report, step = self.report, arrival.step
        self.base.setdefault(arrival.bench, arrival.pieces)
        if move['state'] == 'blocked':
            report.refuse(blocked_line(move))
        if move['state'] == 'not judged':
            report.unsure(move['why'], move['body'])
        if 'apart' in move:
            report.unsure('a way that turns, tried only at places along it',
                          f'{move["body"]} (its furthest corner goes {move["apart"]:.2f} between two tries)')
        if arrival.grouped:
            word = 'bought as one' if self.order.bought(arrival.pieces[0]) else 'arrive as one body'
            report.unsure(f'{word}: {step["together"]}', move['body'])
        from_below = np.dot(last_direction(move.get('way')), arrival.down) < -.5 and arrival.there
        if from_below and 'down' not in step and move['state'] != 'blocked':
            report.unsure('comes in from below with the bench standing as before: if it is turned over, give "down"',
                          move['body'])

    def _judge_tools(self, arrival, move):
        if arrival.grouped or arrival.unit:
            return
        now, way = arrival.there + arrival.pieces, last_direction(move.get('way'))
        for i in arrival.pieces:
            tool = self.order.field(i, 'tool')
            self.tool_side[i] = tuple(-np.asarray(way, float))
            if isinstance(tool, str):
                self.tools['said'] += 1
                self.report.unsure('a tool in words, so its room was not looked at', f'{self.name(i)}: {tool}')
            elif tool:
                hits, swing = tool_room(self.order, i, self.tool_side[i], now)
                move['swing'] = swing
                self.tools['cannot' if hits else 'reach'] += 1
                if hits:
                    self.report.refuse(no_room_line(arrival, tool, self.name(i), hits, swing))

    def _judge_tightening(self, arrival):
        """While a screw is tightened, what it goes into must not turn with it."""
        if arrival.grouped or arrival.unit:
            return
        now, base = arrival.there + arrival.pieces, self.base[arrival.bench]
        for i in arrival.pieces:
            partners = [j for j, joint in self.order.joints.get(i, {}).items()
                        if joint.kind == 'thread' and joint.piece == i and j in now and j in self.ties[i]]
            if not partners or arrival.step.get('held_with'):
                continue
            turning = stand.Turning(self.order, now, base, self.ties)
            axis = self.solids.round_axis(i)
            if any(self._tool_still_reaches(j, now) for j in partners):
                continue
            held, names = [turning.held(j, axis, without=(i,)) for j in partners], ', '.join(map(self.name, partners))
            if True in held:
                continue
            if None in held:
                self.report.unsure('too small or too far to see whether it turns with the screw that goes in', names)
                continue
            self.report.refuse(f'SPINS     step {arrival.id}: {names} turns with {self.name(i)} while it is tightened. '
                               'Nothing holds it and no tool reaches it ("held_with" names what does)')

    def _tool_still_reaches(self, piece, now):
        """Can its own tool still hold it, from the side it came in by?"""
        if not isinstance(self.order.field(piece, 'tool'), dict) or piece not in self.tool_side:
            return False
        return not tool_room(self.order, piece, self.tool_side[piece], now)[0]

    def _judge_tipping(self, arrival):
        """Is it laid down with its weight over the edge, and nothing to stop it?"""
        order, pieces = self.order, arrival.pieces
        if not arrival.there or arrival.step.get('by_hand') or arrival.step.get('held_with'):
            return
        if any(order.field(i, 'soft') or self.ties[i] & set(arrival.there) for i in pieces):
            return
        over = stand.tips_over(order, pieces, arrival.there, arrival.down)
        if over:
            self.report.refuse(f'TIPS      step {arrival.id}: the weight of {arrival.body} hangs {over:.2f} beyond '
                               'what it stands on, and nothing keeps it from going over')

    def _judge_falls(self, arrival):
        """After a step, everything on the bench has to stay where it is when things fall."""
        order, now = self.order, arrival.there + arrival.pieces
        down = self.solids.key(arrival.down)
        kept = stand.supported(now, self.base[arrival.bench], self.contacts.stops.get(down, {}), self.ties)
        loose = [i for i in now if i not in kept and not order.field(i, 'soft')]
        hand = arrival.step.get('by_hand')
        in_hand = [i for i in loose if hand and order.brought.get(i) == arrival.id]
        for i in loose:
            if i in in_hand:
                continue
            if (arrival.bench, i) not in self.falling:
                self.report.refuse(f'FALLS     step {arrival.id}: nothing keeps {self.name(i)} from falling along '
                                   f'{say(down)}')
            self.falling[(arrival.bench, i)] = arrival.id
        for i in in_hand:
            self.report.unsure(f'held by hand: {hand}', self.name(i))
        if len(in_hand) > stand.HANDS and not arrival.step.get('held_with'):
            self.report.refuse(f'HANDS     step {arrival.id}: {len(in_hand)} loose pieces held at once by "{hand}". '
                               'Name the fixture ("held_with"), or bring them a few at a time')

    # ------------------------------------------------------------ the finished machine
    def _judge_finished(self):
        order, end = self.order, self.order.finished
        self.end = end
        touching = set().union(*(set(found) for found in self.contacts.stops.values())) | set(self.ties)
        for i in end:
            if i not in touching and len(end) > 1:
                self.report.refuse(f'FLOATS    {self.name(i)} touches nothing')
        if self.record.get('unfinished') or not end:
            return
        self._judge_loose(touching)
        self._judge_turning()

    def _judge_loose(self, touching):
        free = collections.defaultdict(list)
        for direction in map(self.solids.key, AXES):
            kept = stand.supported(self.end, self.end[:1], self.contacts.stops[direction], self.ties)
            for i in self.end:
                if i not in kept and i in touching and not self.order.field(i, 'soft'):
                    free[i].append(direction)
        movers = [i for i in free if self.order.field(i, 'moves')]
        carried = stand.supported(free, movers, {}, self.ties)      # glued to a rotor, it goes where the rotor goes
        for i, directions in free.items():
            if i in carried and i not in movers:
                self.report.unsure('goes where a piece that is free on purpose goes', self.name(i))
            elif self.order.field(i, 'moves'):
                self.report.unsure(f'free on purpose: {self.order.field(i, "moves")}', self.name(i))
            else:
                ways = ', '.join(map(say, directions[:3]))
                self.report.refuse(f'LOOSE     {self.name(i)} is never held: in the finished machine it can go along '
                                   f'{ways}')
        self.loose = set(free)

    def _judge_turning(self):
        order, turning = self.order, stand.Turning(self.order, self.end, self.end[:1], self.ties)
        asked = [i for i in self.end if self._must_say_whether_it_turns(i)]
        joints._shared.update(turning=turning)
        for i, stops in zip(asked, joints.spread(_stops, asked, self.jobs)):
            turning.seen[(i, None)] = stops
        for i in self.end:
            if order.field(i, 'soft'):
                continue
            for load in as_list(order.field(i, 'passes')):
                fails, said = stand.judge_load(order, i, load, turning, self.contacts.stops)
                if fails:
                    self.report.refuse(f'SLIPS     {self.name(i)} {said}')
                else:
                    self.report.unsure('a load whose sum is the crew\'s own', f'{self.name(i)} {said}')
            held = turning.held(i) if i in asked else True
            if held is None:
                self.report.unsure('too small or too far to see whether it turns', self.name(i))
            elif not held:
                self.report.unsure('free to turn where it stands, and its row does not say that it may ("turns")',
                                   self.name(i))

    def _must_say_whether_it_turns(self, i):
        """Everything but what is fast to the first piece, soft, loose, or said to move or turn."""
        fast = stand.supported(self.end, self.end[:1], {}, self.ties)
        said = any(self.order.field(i, field) for field in ('soft', 'moves', 'turns'))
        return not (said or i in fast or i in self.loose)

    # ------------------------------------------------------------ the first line, by piece
    def counted(self):
        """Every piece once, by how it first came in. A piece in a body that is blocked anywhere counts as blocked."""
        how = {}
        for arrival, move in zip(self.order.arrivals, self.moves):
            for i in arrival.pieces:
                if i not in how or move['state'] == 'blocked':
                    how[i] = self._how(arrival, move, i)
        count = collections.Counter(how.values())
        count['never brought'] = len(self.solids.names) - len(how)
        return count

    def _how(self, arrival, move, piece):
        if self.order.bought(piece) and len(arrival.pieces) > 1:
            return 'inside bought units'
        if move['state'] == 'blocked':
            return 'blocked'
        if arrival.grouped or arrival.unit:
            return 'only as part of a group'
        if move['state'] == 'not judged':
            return 'not judged'
        if move['state'] == 'first':
            return 'first on a bench'
        return 'by a way that turns' if 'turning' in move else 'by a clear straight way'

    def verdict(self):
        word = {'refused': 'REFUSED', 'not all judged': 'NOTHING REFUSED, NOT ALL JUDGED',
                'clear': 'EVERY STRAIGHT WAY IS CLEAR'}[self.report.outcome]
        count, kinds = self.counted(), len({id(row) for row in self.order.row_of.values()})
        pieces = ', '.join(f'{n} {how}' for how, n in count.items() if n)
        tools = ', '.join(f'{self.tools[key]} {text}' for key, text in
                          (('reach', 'reach'), ('cannot', 'cannot'), ('said', 'only in words')) if self.tools[key])
        blocked = sum(move['state'] == 'blocked' for move in self.moves)
        return (f'{word}: {len(self.report.refused)} refusals, {blocked} of {len(self.moves)} moves blocked. '
                f'{len(self.solids.names)} pieces of {kinds} kinds: {pieces}. '
                f'Tools: {tools or "none looked at"}')

    def second_line(self):
        solids = self.solids
        corners = np.array([[v.min(0), v.max(0)] for v, _ in solids.meshes])
        size = corners[:, 1].max(0) - corners[:, 0].min(0)
        return (f'The machine is {" x ".join(f"{x:.4g}" for x in size)} in the order\'s units; no error smaller than '
                f'{solids.fit:g} can be seen (fit {solids.fit:g}, touch {solids.touch:g}, play {solids.play:g}). '
                f'{solids.looks} looks, {time.time() - self.began:.0f} s')

    def lines(self, joints_shown=8):
        yield self.verdict()
        yield self.second_line()
        yield from alike_once(self.report.refused)
        found = list(joints.joint_lines(self.order, self.measured))
        if found:
            yield f'JOINTS, declared beside measured, the furthest apart first ({len(found)} in all)'
            yield from ('  ' + line for line in found[:joints_shown])
        if self.report.unseen:
            yield 'NOT JUDGED'
        for why, what in self.report.unseen.items():
            yield f'  {why}: {len(what)}: {", ".join(what[:8])}{" ..." if len(what) > 8 else ""}'

    def as_json(self):
        return dict(verdict=self.verdict(), settings=self.second_line(), refused=self.report.refused,
                    not_judged=dict(self.report.unseen), moves=self.moves,
                    joints=list(joints.joint_lines(self.order, self.measured)))


# ---------------------------------------------------------------- small things
def alike_once(lines, shown=2):
    """Forty springs that fail in one way are one fault to read. ORDER.checked.json keeps every line."""
    alike = collections.OrderedDict()
    for line in lines:
        alike.setdefault(re.sub(r'\d+', '#', line), []).append(line)
    for same in alike.values():
        if len(same) <= shown + 1:
            yield from same
            continue
        yield from same[:shown]
        yield f'          and {len(same) - shown} more like these, named in the .checked.json'


def as_list(value):
    return [] if value is None else value if isinstance(value, list) else [value]


def joints_named(row):
    return [(field, row[field]) for field in ('thread', 'held', 'snap') if row.get(field)]


def blocked_line(move):
    way = move.get('way') or (0, 0, 0)
    first = way[0] if np.ndim(way[0]) else way
    by = ', '.join(move['by'][:6]) + (' and more' if len(move['by']) > 6 else '')
    line = f'BLOCKED   step {move["step"]}: '
    if move.get('aside') and 'turning' not in move:
        line += f'(with {move["aside"]} pulled aside) '
    if 'turning' in move:
        return line + f'{move["body"]} meets {by} at place {move["turning"]} of its turning way'
    line += f'{move["body"]} cannot come in along {say(first)}'
    line += ' (the best of the ways tried)' if move.get('nearest') else ''
    line += f', because of {by}'
    return line + (f'. It could come along {say(move["instead"])}' if move.get('instead') else '')


def no_room_line(arrival, tool, name, hits, swing):
    what = tool.get('name', 'tool')
    by = ', '.join(hits[:6])
    if swing is None:
        return f'NO ROOM   step {arrival.id}: the {what} cannot reach {name}, because of {by}'
    return (f'NO ROOM   step {arrival.id}: the {what} cannot swing on {name} (free swing {swing:.0f} degrees), '
            f'because of {by}')
