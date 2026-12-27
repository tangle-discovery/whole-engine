"""Keeps parts.csv, joints.csv, sections.csv, envelopes.csv and order.csv in step with numbers.csv, and says what is still missing.
  python3 build_tables.py            write nothing; print the checks; exit 1 while anything is red
  python3 build_tables.py --write    the keeper only: rewrite counts, nominal sizes, limits of fit and tagged numbers in the texts named in TEXTS
  python3 build_tables.py --miss     also list the mating pairs that no joint row covers
Section files <NAME>.parts.csv and <NAME>.joints.csv with the same columns are laid over the register: a known id replaces its row,
a new id is added, and all checks run on the sum. --merge writes the sum into parts.csv and joints.csv; then move the overlay away.
The first round of overlays is merged; it lies in history/section-overlays/ for the record.
In the texts named in TEXTS a number followed by its symbol in brackets and back quotes is kept equal to numbers.csv. ROUNDS.md, NEXT.md,
RULINGS.md, open.md, the plays and every section's own notes are records: they are read, never rewritten.
RED is expected at the start: mates without a joint row, open alloys, parts without a solid. Calculated, never built."""
import csv, glob, json, math, os, re, sys, itertools
import state
from build_numbers import values
H=os.path.dirname(os.path.abspath(__file__))
TEXTS=['ARCHITECTURE.md','TURBOPUMPS.md','COMBUSTION-AND-HEAT.md','DUCTS-VALVES-STRUCTURE-METALS.md','CAD-AND-PICTURE.md','SIMULATION-AND-PROOF.md','NERVES-AND-COAT.md','../COMMISSION.md','../SERIES.md']
def rd(f): return list(csv.DictReader(open(os.path.join(H,f))))
def wr(f,R):
    with open(os.path.join(H,f),'w',newline='') as h: c=csv.DictWriter(h,list(R[0])); c.writeheader(); c.writerows(R)
V=values()
def ev(e): return float(eval(e,{'__builtins__':{}},{**V,'max':max,'min':min,'sqrt':math.sqrt,'round':round}))
# ISO 286 limits, micrometres, by nominal size
UP=[6,10,18,30,50,80,120,180,250,315,400,500,630,800]
IT={5:[5,6,8,9,11,13,15,18,20,23,25,27,32,36],6:[8,9,11,13,16,19,22,25,29,32,36,40,44,50],7:[12,15,18,21,25,30,35,40,46,52,57,63,70,80],8:[18,22,27,33,39,46,54,63,72,81,89,97,110,125],9:[30,36,43,52,62,74,87,100,115,130,140,155,175,200]}
ES={'d':[-30,-40,-50,-65,-80,-100,-120,-145,-170,-190,-210,-230,-260,-290],'f':[-10,-13,-16,-20,-25,-30,-36,-43,-50,-56,-62,-68,-76,-80],'g':[-4,-5,-6,-7,-9,-10,-12,-14,-15,-17,-18,-20,-22,-24],'h':[0]*14}
EI={'k':[1,1,1,2,2,2,3,3,4,4,4,5,0,0],'m':[4,6,7,8,9,11,13,15,17,20,21,23,26,30],'n':[8,10,12,15,17,20,23,27,31,34,37,40,44,50],'p':[12,15,18,22,26,32,37,43,50,56,62,68,78,88]}
def fit(cls,d):
    """gap limits on diameter in mm for a hole-basis fit; negative is interference"""
    h,s=cls.split('/'); i=next(k for k,u in enumerate(UP) if d<=u); hole=IT[int(h[1:])][i]; t=IT[int(s[1:])][i]; c=s[0]
    es=ES[c][i] if c in ES else EI[c][i]+t; ei=es-t; return -es/1e3,(hole-ei)/1e3
BAD=r'718|Ti-|MP35N|X-750|Waspaloy|A286|15-5|Haynes (2[38]\d)|625|316|PEEK|Aluminium'
def over(f,R):
    out={r['id']:r for r in R}
    for g in sorted(glob.glob(os.path.join(H,'*.'+f))):
        for q in rd(os.path.basename(g)):
            if set(q)-set(R[0]): raise SystemExit(f"{os.path.basename(g)}: unknown column {sorted(map(str,set(q)-set(R[0])))}")
            out[q['id']]={**{k:'' for k in R[0]},**out.get(q['id'],{}),**{k:x for k,x in q.items() if x}}
    return list(out.values())
def texts(write):
    '''numbers written as 538.5 bar (`p_O2`) follow the table, with the decimals the writer chose'''
    n=0; old=[]
    for g in [os.path.join(H,f) for f in TEXTS if os.path.exists(os.path.join(H,f))]:
        t=open(g).read()
        def put(m):
            nonlocal n
            if m[3] not in V: raise SystemExit(f'{os.path.basename(g)}: no number called {m[3]}')
            d=len(m[1].split('.')[1]) if '.' in m[1] else 0; x=V[m[3]]; a=f'{x:,.{d}f}' if abs(x)>=1000 else f'{x:.{d}f}'; n+=1
            if a.replace('-0','0')!=m[1].replace('-0','0') and a!=m[1]: old.append(f'{os.path.basename(g)} {m[3]}: {m[1]} is now {a}')
            return a+m[2]+'(`'+m[3]+'`)'
        u=re.sub(r'(-?\d[\d,]*(?:\.\d+)?)((?: [^\s`|()\d,;][^\s`|(),;]{0,7}){0,2} )\(`(\w+)`\)',put,t)
        if write and u!=t: open(g,'w').write(u)
    return n,old
def main(write):
    P,J,S,E=over('parts.csv',rd('parts.csv')),over('joints.csv',rd('joints.csv')),rd('sections.csv'),rd('envelopes.csv'); red=[]; note=[]
    laid=bool(glob.glob(os.path.join(H,'*.parts.csv'))+glob.glob(os.path.join(H,'*.joints.csv')))
    ids=[p['id'] for p in P]; I=set(ids); sec={s['id'] for s in S}
    if len(I)!=len(ids): red.append('double part number: '+', '.join(sorted({i for i in ids if ids.count(i)>1})))
    stale=0
    for p in P:
        n=str(int(round(ev(p['count_from'])))) if p['count_from'] else p['count']; stale+=n!=p['count']; p['count']=n
        if p['section'] not in sec: red.append(p['id']+': unknown section '+p['section'])
        for m in p['mates'].split(';'):
            if m not in I: red.append(f"{p['id']}: mate {m} is not in the register")
        if 'ox-rich' in p['wetted_by'] and re.search(BAD,p['alloy']): red.append(f"{p['id']} {p['name']}: {p['alloy']} may not touch hot oxygen-rich gas")
        if p['wetted_by'].startswith('LOX') and re.search(r'Ti-|A286|15-5|Aluminium',p['alloy']): red.append(f"{p['id']} {p['name']}: {p['alloy']} in high pressure oxygen")
    whole={}
    for p in P:                                                            # a kind that is one solid with another keeps its own file, cut out on a stated plane; mass and clashes count the parent only
        for m in filter(None,p.get('one_solid_with','').split(';')):
            if m not in I: red.append(f"{p['id']}: one solid with {m}, which is not in the register")
            whole[p['id']]=m
    if set(whole)&set(whole.values()): red.append('one solid with a kind that is itself part of another: '+', '.join(sorted(set(whole)&set(whole.values()))))
    pairs=set()
    for j in J:
        PA,PB=j['part_a'].split(';'),j['part_b'].split(';')                # a row may hold several like pairs
        for k in PA+PB:
            if k not in I: red.append(f"{j['id']}: {k} is not in the register")
        for k in ('seal','fasteners'):
            for m in re.findall(r'\b[A-Z]{3}-[A-Z]+\d+\b',j[k]):
                if m not in I: red.append(f"{j['id']}: {m} is not in the register")
        [pairs.add(frozenset((a,b))) for a in PA for b in PB if a!=b]; [pairs.add(frozenset((m,b))) for m in re.findall(r'\b[A-Z]{3}-[A-Z]+\d+\b',j['seal']+' '+j['fasteners']) for b in PA+PB]
        f=[x for x in re.findall(r'\b[A-Z]{3}-[A-Z]+\d+\b',j['fasteners'])]; [pairs.add(frozenset((a,b))) for a in f for b in f if a!=b]
        d=ev(j['nominal_from']); old=(j['nominal_mm'],j['gap_min_mm'],j['gap_max_mm']); j['nominal_mm']=f'{d:.2f}'.rstrip('0').rstrip('.')
        if re.fullmatch(r'H\d/[a-z]\d',j['fit']): a,b=fit(j['fit'],d); j['gap_min_mm'],j['gap_max_mm'],j['gap_is']=f'{a:.3f}',f'{b:.3f}','diametral'
        stale+=old!=(j['nominal_mm'],j['gap_min_mm'],j['gap_max_mm'])
        j['between_sections']='yes' if len({k[:3] for k in PA+PB})>1 else 'no'
        fl=(j['fluid_inside']+' '+j['fluid_outside']).lower(); ox='oxygen' in fl; fu=('methane' in fl or 'combustion' in fl or 'fuel' in fl) and 'never methane' not in fl and 'no methane' not in fl and 'meets no joint' not in fl and 'no joint meets' not in fl and 'whole' not in fl and 'one propellant' not in fl and 'one gas' not in fl
        if ox and fu and j['seal'] and 'none' not in j['seal'] and 'one piece' not in j['fit'] and j['id'] not in('J-G03',): red.append(f"{j['id']}: a removable seal parts oxygen from methane")
    # envelopes: upright cylinders and boxes as cylinders; two sections may not share room unless the row says they meet
    B=[]
    for e in E:
        for k in ('x','y','z0','z1','r'):
            n=f"{ev(e[k+'_from']):.1f}"; stale+=n!=e[k]; e[k]=n
        B.append((e,*[float(e[k]) for k in ('x','y','z0','z1','r')]))
    for a in range(len(B)):
        for b in range(a+1,len(B)):
            p,q=B[a],B[b]
            if p[0]['section']==q[0]['section'] or q[0]['name'] in p[0]['meets'] or p[0]['name'] in q[0]['meets']: continue
            if min(p[4],q[4])-max(p[3],q[3])<=0: continue
            g=math.hypot(p[1]-q[1],p[2]-q[2])-p[5]-q[5]
            if g<0: red.append(f"room: {p[0]['name']} and {q[0]['name']} share {-g:.0f} mm")
            elif g<15: note.append(f"room: only {g:.0f} mm between {p[0]['name']} and {q[0]['name']}")
    mates={frozenset((p['id'],m)) for p in P for m in p['mates'].split(';')}; miss=mates-pairs; SO=state.solids(P); have={i for i,q in SO.items() if q[0]=='good'}; told={k:sum(q[0]==k for q in SO.values()) for k in ('good','refused','unread','missing')}
    kinds=len(P); n=sum(int(p['count']) for p in P); op=sum('*' in p['alloy'] for p in P)
    print(f'{kinds} kinds of part, {n} pieces, {len(J)} joints, {len(E)} envelopes, {len(S)} sections'); by={}
    for p in P: by.setdefault(p['section'],[0,0]); by[p['section']][0]+=1; by[p['section']][1]+=int(p['count'])
    print(' '.join(f'{k} {a}/{b}' for k,(a,b) in by.items()),f'| {len(whole)} kinds are one solid with another, {kinds-len(whole)} stand alone'); mk={}; [mk.__setitem__(p['make_or_buy'],mk.get(p['make_or_buy'],0)+1) for p in P]; print(mk,{k:sum(p['shape_published'].startswith(k) for p in P) for k in ('no','class','standard','parent')},op,'alloys marked open')
    # order: every kind arrives once, and something it touches is already there or comes with it
    O=rd('order.csv'); seen={}; mate={p['id']:set(p['mates'].split(';')) for p in P}
    for o in O:
        a=o['adds'].split(';')
        for k in a:
            if k not in I: red.append(f"order {o['step']}: {k} is not in the register")
            elif k in seen: red.append(f"order {o['step']}: {k} arrived already in {seen[k]}")
            seen[k]=o['step']
        for k in a:
            if k in I and not any(m in seen for m in mate[k]): red.append(f"order {o['step']}: {k} touches nothing that is there")
    late=I-set(seen)
    if late: red.append(f'order: {len(late)} kinds never arrive: '+', '.join(sorted(late)))
    print(f'{len(O)} steps bring {len(set(seen)&I)} of {kinds} kinds. Logic only: whether each way is free is for bench.py on the solids')
    for t in note: print('NOTE ',t)
    for t in red: print('RED  ',t)
    print(('RED  ' if miss else 'ok   '),f'{len(mates)-len(miss)} of {len(mates)} mating pairs have a joint row'); print(('RED  ' if kinds-len(have&I) else 'ok   '),f'{len(have&I)} of {kinds} kinds have a solid that was opened and measured; '+', '.join(f'{b} {a}' for a,b in told.items()))
    k,old=texts(write); print(('RED  ' if old and not write else 'ok   '),f'{k} numbers in the texts, {len(old)} '+('brought up to date' if write else 'old')); [print('      ',o) for o in old]
    if '--miss' in sys.argv: print(', '.join(sorted('/'.join(sorted(m)) for m in miss)))
    N=rd('numbers.csv')
    for s in S:
        new=(str(sum(e['section']==s['id'] for e in E)),str(sum(s['id'] in r['read_by'].split(',') for r in N)),str(by[s['id']][0]),str(by[s['id']][1])); K=('envelope_rows','numbers_read','part_kinds','pieces')
        stale+=new!=tuple(s[k] for k in K); s.update(zip(K,new))
    if write:
        wr('envelopes.csv',E); wr('sections.csv',S)
        if not laid or '--merge' in sys.argv: wr('parts.csv',P); wr('joints.csv',J)
    elif stale: print('RED  ',stale,'values are older than numbers.csv: the keeper runs --write'); red.append('stale')
    return 1 if red or miss or old or len(have&I)<kinds else 0
FPB_RINGS=(6,12,18,24,36)                                                  # COMBUSTION-AND-HEAT.md 4.2; proposal, the preburner owner may move them
def shapes(V=V):
    """rules on the numbers that no single row can see: (red, note)"""
    red=[]; note=[]; g=lambda *k: [V[x] for x in k]
    # an opening beside a lid or a stud circle must leave metal under it
    t,low=g('floor_cap','floor_mcc') if 'floor_mcc' in V else (99,99)
    for n,x in (('lid studs over the oxygen inlet slot',t),('chamber studs over the methane manifold',low)):
        if x<6: red.append(f'opening: {n}, only {x:.1f} mm of metal')
    if V['d_dome']+.2>=V['Ds_cap']-9: red.append('opening: the dome bore is as wide as the seal of its lid')
    # a blade tone that a repeated count passes at running speed: 15 percent on either side is kept clear
    for w,n,K in (('oxygen wheel','npt_bl_O',{'vanes':'n_v_O',**dict(zip(('flames of ring 1','ring 2','ring 3','ring 4','cold posts'),(6,8,22,24,24)))}),('methane wheel 1','npt_bl1_F',{'vanes':'n_v1_F',**dict(zip(('flames of ring 1','ring 2','ring 3','ring 4','cold posts'),FPB_RINGS))}),('methane wheel 2','npt_bl2_F',{'vanes':'n_v2_F'})):
        if n not in V: continue
        for k,c in K.items():
            c=V[c] if isinstance(c,str) else c
            if abs(c/V[n]-1)<.15: red.append(f'tones: {w} rings {V[n]:.1f} times a turn, {k} {c:g}')
    return red,note
def briefs():
    """a size named in a play field or a first drawing row carries its symbol, or the word assumed; a tagged number in a play must equal the table"""
    old=[]; n=0
    for f in sorted(glob.glob(os.path.join(H,'..','plays','*.json'))):
        q=json.load(open(f))
        for k in ('sentence','task','output','bar','better'):
            for m in re.finditer(r'(-?\d[\d,]*(?:\.\d+)?)((?: [^\s`|()\d,;][^\s`|(),;]{0,7}){0,2} )\(`(\w+)`\)',q.get(k,'')):
                n+=1; d=len(m[1].split('.')[1]) if '.' in m[1] else 0
                if m[3] not in V: old.append(f'{os.path.basename(f)} {k}: no number called {m[3]}')
                elif abs(round(V[m[3]],d)-float(m[1].replace(',','')))>.5*10**-d: old.append(f'{os.path.basename(f)} {k}: {m[1]}{m[2]}is {V[m[3]]:.{d}f} in the table ({m[3]})')
            old+=[f'{os.path.basename(f)} {k}: says {x}' for x in counts(q.get(k,''))]
    for f in ('COMMISSION.md','SERIES.md','README.md'): old+=[f'{f}: says {x}' for x in counts(open(os.path.join(H,'..',f)).read())]
    return n,old
def counts(t):
    """'N kinds .. M pieces' must be the register, one section, or up to three sections together; what does not fit is returned"""
    P=rd('parts.csv'); S={}
    for p in P: k,n=S.get(p['section'],(0,0)); S[p['section']]=(k+1,n+int(p['count']))
    ok={(len(P),sum(int(p['count']) for p in P))}|{(sum(S[s][0] for s in c),sum(S[s][1] for s in c)) for n in (1,2,3) for c in itertools.combinations(S,n)}; no=lambda s: int(s.replace(',',''))
    return [m[0] for m in re.finditer(r'(\d+) kinds(?: of part)?, ([\d,]+) pieces',t) if (no(m[1]),no(m[2])) not in ok]
if __name__=='__main__':
    w='--write' in sys.argv
    if w and os.environ.get('TABLE'): raise SystemExit('--write is refused while TABLE points at a sister engine')
    a=main(w); r,n=shapes(); b,old=briefs(); [print('NOTE ',t) for t in n]; [print('RED  ',t) for t in r]; print(('RED  ' if old else 'ok   '),f'{b} tagged numbers in the play fields, {len(old)} differ from the table'); [print('      ',t) for t in old]
    sys.exit(1 if a or r or old else 0)
