"""Ask the engine. The seed of the play `the-asker` (../plays/6-ask-any-part.json).
  python3 ask.py OTP-R04            a part: what it is, what it touches, when it arrives, what fails first, every number it reads through its joints
  python3 ask.py J-A11              a joint                python3 ask.py D2_O       a number: where it comes from, what reads it
  python3 ask.py pc=250 [k=v ..]    a change: every row that moves, the first limit that breaks on the way there and at which value, the joints,
                                    parts and steps it touches, and what this program could not answer. Never silent: a row it cannot recalculate is named
  python3 ask.py --all 0 40         its own questions: each master pushed to both ends of its range; answers go to asked.csv; ranks the surprises
A surprise is a limit that breaks in a section that never reads the number that was changed. A part or a joint answers at once, a change in some twenty seconds. Nothing but Python 3. Calculated, never built."""
import csv, os, re, sys, time
from build_numbers import H, compute, outside, rows, values, show, owned
rd=lambda f: list(csv.DictReader(open(os.path.join(H,f))))
W=lambda t: set(re.findall(r'\b[A-Za-z_]\w*\b',t or ''))
P,J,O=rd('parts.csv'),rd('joints.csv'),rd('order.csv'); NAME={p['id']:p for p in P}; STEP={i:o['step'] for o in O for i in o['adds'].split(';')}
SECS=lambda r: {x for x in r['read_by'].split(',') if x}
def closure(R,keys):
    """symbols that hang on keys through the formulas"""
    hit=set(keys); more=True; solved=any(r['symbol'] in keys and r['role']=='master' for r in R)
    while more:
        more=False
        for r in R:
            if r['symbol'] not in hit and r['role']=='derived' and W(r['formula'])&hit: hit.add(r['symbol']); more=True
    return hit
def touched(moved):
    """joints whose size hangs on a moved number, their parts, their steps"""
    js=[j for j in J if W(j['nominal_from'])&moved]; ps=sorted({i for j in js for i in (j['part_a']+';'+j['part_b']).split(';')}|{p['id'] for p in P if W(p['count_from'])&moved}); return js,ps,sorted({STEP[i] for i in ps if i in STEP})
def change(over,quiet=False):
    R=rows(); base={r['symbol']:r for r in R}
    for k in over:
        if k not in base: raise SystemExit(f'{k} is no row of numbers.csv; python3 build_numbers.py lists them')
        if base[k]['role']!='master': raise SystemExit(f"{k} is calculated, not chosen: {base[k]['formula'] or 'verdicts.py'}. Change what it is made of")
    v0=values()
    if not quiet: print('Change: '+', '.join(f"{k} from {show(v0[k])} to {show(x)} {base[k]['unit']}" for k,x in over.items()),flush=True)       # the engine is solved up to seven times after this line
    red0={q[0] for q in outside(*compute()[:2])}
    def at(f,seen={}):
        if f in seen: return seen[f]
        try: r,v,_=compute({k:v0[k]+f*(x-v0[k]) for k,x in over.items()}); seen[f]=v,{q[0]:q for q in outside(r,v)}
        except (Exception,SystemExit) as e: seen[f]=None,{'NO SOLUTION':('NO SOLUTION',str(e)[:90])}
        return seen[f]
    v,out=at(1.); new=set(out)-red0; first=None; stepped=any(k.startswith('db_') or (base[k]['unit']=='-' and v0[k]==int(v0[k]) and x==int(x)) for k,x in over.items())
    if new and stepped: first=(1.,sorted(new))                             # threads and counts exist only in steps: there is no way between them to walk
    elif new:                                                              # walk toward the change until the first limit goes, then halve
        lo,hi=0.,1.
        for _ in range(5):
            m=(lo+hi)/2; b=set(at(m)[1])-red0; (lo,hi)=(lo,m) if b else (m,hi)
        first=(hi,sorted(set(at(hi)[1])-red0))
    moved={s for s in v0 if v and abs(v[s]-v0[s])>1e-3*max(abs(v0[s]),1e-9)}; js,ps,st=touched(moved|set(over)); LINK=set().union(*(W(j['nominal_from']) for j in J),*(W(p['count_from']) for p in P)); loose=sorted(k for k in moved|set(over) if k not in LINK and (base[k]['unit']=='mm' or k.startswith(('db_','nb_','n_','N_ch'))) and not k.startswith(('N_l','ncm')) and base[k]['role']=='master' or (k in moved and k not in LINK and base[k]['unit']=='mm')); blind=[r['symbol'] for r in R if r['role']=='verdict']
    own=set().union(*(SECS(base[k]) for k in over)); sur=[s for s in (first[1] if first else []) if s in base and not SECS(base[s])&own]
    if not quiet:
        print(f"{len(moved)} of {len(R)} numbers move; {len(js)} joints change size; {len(ps)} kinds of part are touched, arriving in {len(st)} of {len(O)} steps")
        if first: print(f"First limit to break, {100*first[0]:.0f} percent of the way: "+', '.join(f"{s} ({base[s]['name']})" if s in base else s for s in first[1]))
        else: print('No limit breaks that holds today')
        for s in sorted(new): q=out[s]; print('   out of range: '+(f"{s} {show(v[s])}, allowed {base[s]['low']} to {base[s]['high']}: {base[s]['name']}" if s in base and v else str(q[1])))
        big=sorted((s for s in moved if s not in over and abs(v0[s])>1e-9),key=lambda s:-abs(v[s]/v0[s]-1))[:12]; [print(f"   {s:14s} {show(v0[s]):>9s} -> {show(v[s]):>9s} {base[s]['unit']:8s} {base[s]['name'][:80]}") for s in big]
        print('   parts: '+', '.join(ps[:24])+(f' and {len(ps)-24} more' if len(ps)>24 else ''))
        if loose: print('   sizes that move and that no joint or part row names yet, with the sections that read them: '+', '.join(f"{k} ({base[k]['read_by'] or 'nobody'})" for k in loose))
        print('Not answered here: '+', '.join(blind)+' (python3 verdicts.py '+' '.join(f'{k}={x:g}' for k,x in over.items())+'); stress on the solids; the chance that a limit breaks when every assumption moves at once')
    return dict(moved=len(moved),first=first,new=sorted(new),surprise=sur,parts=len(ps),loose=loose)
def part(i):
    p=NAME[i]; print(f"{i} {p['name']}, {p['count']} pieces, {p['alloy']}. {p['function']}\nWet by {p['wetted_by']}; {p['motion']}; gives up first by: {p['fails_first_by']}. Arrives in step {STEP.get(i,'none')}")
    for j in J:
        if i in (j['part_a']+';'+j['part_b']).split(';'): g=(f"{j['gap_min_mm']} to {j['gap_max_mm']} mm {j['gap_is']}" if j['gap_min_mm'] else 'no gap in the row'); r=(f", at rest {j['rest_min_mm']} to {j['rest_max_mm']}" if j['rest_min_mm'] else ''); print(f"   {j['id']} {j['kind'][:60]}: {j['part_a']} on {j['part_b']}, {j['nominal_mm']} mm from {j['nominal_from']}, {g}{r}")
def number(k):
    R={r['symbol']:r for r in rows()}; r=R[k]; print(f"{k} = {r['value']} {r['unit']}, {r['name']}. {r['role']}, {r['kind']}; allowed {r['low'] or '-'} to {r['high'] or '-'}\n   from: {r['formula'] or 'a choice'}\n   {r['source']}\n   read by "+', '.join(s for s in R if k in W(R[s]['formula']))[:300]); js,ps,st=touched({k}); print(f"   joints {', '.join(j['id'] for j in js) or 'none'}; parts {', '.join(ps) or 'none'}; steps {', '.join(st) or 'none'}")
def own(a,b):
    """its own questions, from a to b; asked.csv keeps every answer"""
    M=[r for r in rows() if r['role']=='master' and r['low'] and r['high'] and r['symbol'] not in ('g0','R_u')]; Q=[(r['symbol'],float(r[e])) for r in M for e in ('low','high')]; f=os.path.join(H,'asked.csv'); t=time.time(); old=list(csv.DictReader(open(f))) if os.path.exists(f) else []; done={(o['symbol'],o['value']) for o in old}
    print(len(Q),'questions of its own;',len(old),'answered so far')
    for k,x in Q[a:b]:
        if (k,f'{x:g}') in done or time.time()-t>50: continue
        q=change({k:x},True); old.append(dict(symbol=k,value=f'{x:g}',numbers_moved=q['moved'],parts_touched=q['parts'],sizes_without_a_part=';'.join(q['loose']),breaks_first=';'.join(q['first'][1]) if q['first'] else '',at_percent=f"{100*q['first'][0]:.0f}" if q['first'] else '',all_broken=';'.join(q['new']),surprise=';'.join(q['surprise'])))
    with open(f,'w',newline='') as h: c=csv.DictWriter(h,list(old[0])); c.writeheader(); c.writerows(old)
    S=sorted((o for o in old if o['surprise']),key=lambda o:float(o['at_percent'])); print(len(old),'answered;',len(S),'surprises'); [print(f"   {o['symbol']} to {o['value']}: {o['surprise']} breaks {o['at_percent']} percent of the way") for o in S[:25]]
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__)
    elif a[0]=='--all': own(int(a[1]) if len(a)>1 else 0,int(a[2]) if len(a)>2 else 40)
    elif '=' in a[0]: change({k:float(x) for k,x in (q.split('=') for q in a)})
    elif a[0] in NAME: part(a[0])
    elif re.match(r'J-',a[0]): [print(k+': '+x) for j in J if j['id']==a[0] for k,x in j.items() if x]
    elif a[0] in values(): number(a[0])
    else: raise SystemExit(f'{a[0]} is no part, joint or number')
