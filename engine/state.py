"""What is really there, read from the files and never from a report.
  python3 state.py                  every section
  python3 state.py OTP --hours 5 --usd 40      one section, with its open points by name: this list goes into every hand-in
A solid counts only when proof/<SEC>/parts.checked.json, written by bench.py parts, calls it good and the file has not changed since
(same SHA-256). Text that can be read without a CAD kernel is read here too: an empty file, no solid inside, no name inside, nothing but
flat triangles, the same bytes under two part numbers. Exit 1 while a point is open. Calculated, never built."""
import csv, glob, hashlib, json, os, re, sys
from build_numbers import H, values
def rd(f): return list(csv.DictReader(open(os.path.join(H,f))))
sha=lambda f: hashlib.sha256(open(f,'rb').read()).hexdigest()
def read_step(f,i):
    """faults that need no kernel"""
    n=os.path.getsize(f)
    if n<400: return [f'{n} bytes: no solid']
    t=open(f,errors='replace').read(); o=[]
    if not t.lstrip().startswith('ISO-10303-21'): return ['not a STEP file']
    if not re.search(r'MANIFOLD_SOLID_BREP|BREP_WITH_VOIDS|FACETED_BREP',t): o.append('no closed solid inside')
    if i not in t: o.append('its part number is not in the file')
    a=len(re.findall(r'ADVANCED_FACE|FACE_SURFACE',t)); p=len(re.findall(r'=\s*PLANE\s*\(',t))
    if 'FACETED_BREP' in t or (a>200 and p>=a and not re.search(r'CYLINDRICAL_SURFACE|B_SPLINE_SURFACE|CONICAL_SURFACE|TOROIDAL_SURFACE|SPHERICAL_SURFACE',t)): o.append('drawn in flat triangles')
    return o
def solids(parts):
    """{id: (state, why)}: missing, refused, unread, good"""
    D=os.path.join(H,'solids'); have={os.path.basename(f)[:-5]:f for f in glob.glob(os.path.join(D,'*.step'))}; h={i:sha(f) for i,f in have.items()}; twin={}
    for i,x in h.items(): twin.setdefault(x,[]).append(i)
    seen={}
    for f in glob.glob(os.path.join(H,'proof','*','parts.checked.json')):
        q=json.load(open(f)); files=json.load(open(os.path.join(os.path.dirname(f),'files.json'))) if os.path.exists(os.path.join(os.path.dirname(f),'files.json')) else {}
        text=json.dumps(q.get('refused',[]))
        for i,x in files.items(): seen.setdefault(i,[]).append((x,i in text))        # one kind may be read in its section and again between sections: every reading counts
    o={}
    for p in parts:
        i=p['id']
        if i not in have: o[i]=('missing','no file'); continue
        w=read_step(have[i],i)
        if len(twin[h[i]])>1: K=[k for k in twin[h[i]] if k!=i]; w.append(f"same bytes as {', '.join(K[:3])}"+(f' and {len(K)-3} more' if len(K)>3 else ''))
        if w: o[i]=('refused','; '.join(w))
        elif i not in seen: o[i]=('unread','bench.py parts has not read it')
        elif any(x!=h[i] for x,_ in seen[i]): o[i]=('unread','changed since it was read')
        else: o[i]=('refused','bench.py refuses it') if any(bad for _,bad in seen[i]) else ('good','')
    return o
NEED=('part','solid_sha256','load_case','worst_place','method','inputs','result','unit','limit','limit_source','margin','rerun','written_by','read_by','verdict')
def packs(parts,v):
    """engine/packs/<ID>/verdict.json. inputs is {symbol: value used}; every value must still stand in numbers.csv; no two packs may share their reasoning"""
    o={}; said={}
    for p in parts:
        i=p['id']; f=os.path.join(H,'packs',i,'verdict.json')
        if not os.path.exists(f): o[i]=['no pack']; continue
        try: q=json.load(open(f))
        except ValueError: o[i]=['verdict.json cannot be read']; continue
        w=[f'no {k}' for k in NEED if q.get(k) in (None,'',{},[])]; s=os.path.join(H,'solids',i+'.step')
        if q.get('part')!=i: w.append('speaks of another part')
        if os.path.exists(s) and q.get('solid_sha256')!=sha(s): w.append('its solid has changed since')
        for k,x in (q.get('inputs') or {}).items():
            if k not in v: w.append(f'input {k} is no row of numbers.csv')
            elif abs(float(x)-v[k])>1e-3*max(abs(v[k]),1e-9): w.append(f'{k} was {x}, the table has {v[k]:g}')
        if q.get('written_by') and q.get('written_by')==q.get('read_by'): w.append('read by its own writer')
        t=re.sub(r'[\d\W]+',' ',str(q.get('method',''))+str(q.get('worst_place',''))+str(q.get('verdict',''))).strip()
        if t and t in said: w.append('word for word the pack of '+said[t])
        said.setdefault(t,i); o[i]=w
    return o
def main(a):
    import places as PL
    P=rd('parts.csv'); S=[x for x in a if re.fullmatch(r'[A-Z]{3}',x)] or sorted({p['section'] for p in P}); v=values(); so=solids(P); pk=packs(P,v); pc=PL.count(P); opened=0
    for s in S:
        Q=[p for p in P if p['section']==s]; g=lambda k: sum(so[p['id']][0]==k for p in Q); b=os.path.join(H,'proof',s,'parts.checked.json'); said=json.load(open(b)).get('verdict','') if os.path.exists(b) else 'joints not measured yet'
        n=sum(not pk[p['id']] for p in Q); d,w,short=pc[s]
        print(f"{s}: solids {g('good')} good, {g('refused')} refused, {g('unread')} unread, {g('missing')} missing of {len(Q)}; places {d} of {w}; packs {n} of {len(Q)}; {said}")
        L=[f"{p['id']} {p['name'][:40]}: solid {so[p['id']][0]}, {so[p['id']][1]}" for p in Q if so[p['id']][0]!='good']+[f"{p['id']}: pack, {'; '.join(pk[p['id']])}" for p in Q if pk[p['id']] and so[p['id']][0]=='good']+[f'{i}: places do not add up' for i in short if so.get(i,('',))[0]=='good']; opened+=len(L)
        if len(S)==1: [print('  OPEN',q) for q in L[:60]]; print(f'  {len(L)} points open in {s}'+(f', {len(L)-60} not shown' if len(L)>60 else ''))
    for k in ('--hours','--usd'):
        if k in a: print(k[2:],a[a.index(k)+1],'used')
    print(('RED   ' if opened else 'ok    ')+f'{opened} points open. For each: the last two attempts with their files, the next one, and start it now.' if opened else 'ok    nothing open'); return 1 if opened else 0
if __name__=='__main__': sys.exit(main(sys.argv[1:]))
