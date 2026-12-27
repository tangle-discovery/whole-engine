"""Turns the tables into the lists that the prover reads (bench.py parts, bench.py prove). Nobody types those lists by hand.
  python3 lists.py               write arrivals.csv (one row for each kind: how it comes in) and proof/<SEC>/parts.csv, joints.csv, order.json
  python3 lists.py --check       write nothing; count what is still open; exit 1 while a way or a gap is open
proof/<SEC>/joints.csv holds one row for each real pair: joints.csv may name several like parts in one row, and gives clearances on diameter;
the prover measures one gap at the nearest place, so a clearance on diameter becomes half of it at least 0 to all of it (a loose part lies
against one side), and an interference becomes a bite of half of it. The solids are drawn cold, standing and unloaded: where joints.csv has
rest limits, those are used and not the running ones.
arrivals.csv belongs to the section teams: a row whose column `by` is not `table` is kept as it stands. Calculated, never built."""
import csv, json, os, re, sys
from build_numbers import H
rd=lambda f: list(csv.DictReader(open(os.path.join(H,f))))
AX={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}
C=['id','arrival','chapter','bench','pieces','x','y','z','length_mm','tool','locates_on','held_by','together','by']
def vector(way):
    """direction of travel, or None when the words do not give one"""
    m=re.match(r'([+-])([XYZ])\b',way)
    if m: s=1 if m[1]=='+' else -1; return tuple(s*c for c in AX[m[2]])
    m=re.search(r'from ([+-])([XYZ])\b',way)
    if m: s=-1 if m[1]=='+' else 1; return tuple(s*c for c in AX[m[2]])
    if re.match(r'(from above|along the (motor )?axis|along the screw)',way) or 'orifices' in way: return (0,0,-1)
    return None
def arrivals(P,J,O):
    D={p['id']:p for p in P}; mate={i:set(p['mates'].split(';')) for i,p in D.items()}; first={}
    for j in J:
        for a in j['part_a'].split(';'):
            for b in j['part_b'].split(';'): first.setdefault(frozenset((a,b)),j)
        for a in re.findall(r'\b[A-Z]{3}-[A-Z]+\d+\b',j['seal']+' '+j['fasteners']):
            for b in (j['part_a']+';'+j['part_b']+';'+j['fasteners']).split(';'): first.setdefault(frozenset((a,b)),j)
    there=[]; out=[]; units=re.compile(r'arriv|unit')
    rank=lambda n: 3 if re.search(r'[Ll]ock|wire|[Ss]trap',n) else 2 if re.search(r'^Nut|[Nn]ut,|, nut',n) else 1 if re.search(r'^(Stud|Screw|Washer|Dowel)',n) else 0
    for o in O:
        left=o['adds'].split(';'); n=0
        while left:
            k=min(left,key=lambda i:(not(mate[i]&set(there)) and bool(there),rank(D[i]['name']),left.index(i))); left.remove(k); n+=1
            on=[(first[frozenset((k,m))]['id'],m) for m in there if m in mate[k] and frozenset((k,m)) in first]; w=vector(o['way']); whole=D[k].get('one_solid_with','')
            out.append(dict(zip(C,(k,f"{o['step']}.{n:02d}",o['step'],o['bench'],D[k]['count'],*(w or ('','','')),'','',' on '.join(on[0]) if on else ('first on its bench' if n==1 or o['bench']!='engine' else ''),'',('one solid with '+whole) if whole else ('bought as a unit' if D[k]['make_or_buy']=='buy' and re.search(r'pair|assembl|unit|motor|hose|valve$',D[k]['name']) else ''),'table'))))
            there.append(k)
    return out
def limits(j):
    """(kind, least, most, on) for the prover, or None while the row has no measurable gap"""
    f=lambda k: float(j[k]) if j.get(k) not in (None,'') else None
    lo,hi=(f('rest_min_mm'),f('rest_max_mm')) if f('rest_min_mm') is not None else (f('gap_min_mm'),f('gap_max_mm')); run='running' in j['kind'] or 'sliding' in j['kind'] or 'stop gap' in j['kind']; kind='moving' if run else 'fixed'
    if j['fit']=='one piece': return ('one solid',0,0,'')
    if lo is None:
        if re.search(r'flat|face|cone|coned|thread|screw|swag|weld|braz|bond|contact|bolt|clamp|seat|hook|strap|tie|lace|plug|pin',(j['kind']+' '+j['fit']+' '+j['locating_feature']).lower()): return ('fixed',-.01 if re.search('weld|braz|bond',j['kind']) else 0,.02,'')
        return None
    if j['gap_is'].startswith('diam'): return (kind,round(min(lo,0)/2,4),round(max(hi,0),4),'round')
    return (kind,lo if run else round(min(lo,0),4),hi,'' if j['gap_is'].startswith('axial') else 'round')
def pairs(P,J):
    mate={p['id']:set(p['mates'].split(';')) for p in P}; whole={(p['id'],m) for p in P for m in p.get('one_solid_with','').split(';') if m}; o=[]; open_=[]; seen={}
    for j in J:
        l=limits(j); A,B=j['part_a'].split(';'),j['part_b'].split(';')
        for a in A:
            for b in B:
                if a==b or (len(A)*len(B)>1 and b not in mate[a] and a not in mate[b]) or (a,b) in whole or (b,a) in whole: continue
                if l is None or 'OPEN' in j['growth_from_rest_to_running']: open_.append((j['id'],a,b)); 
                if l is None or l[0]=='one solid': continue
                q=(*sorted((a,b)),l[3])
                if q in seen: o[seen[q]].update(least=min(o[seen[q]]['least'],l[1]),most=max(o[seen[q]]['most'],l[2]),joint=o[seen[q]]['joint']+';'+j['id']); continue
                seen[q]=len(o); o.append(dict(a=a+'.*',b=b+'.*',kind=l[0],least=l[1],most=l[2],on=l[3],joint=j['id'],state=('running' if j['gap_min_mm'] and not j['rest_min_mm'] else 'rest') if l[0]=='moving' else 'at 20 C'))
        for m in set(re.findall(r'\b[A-Z]{3}-[A-Z]+\d+\b',j['seal']+' '+j['fasteners'])):
            for b in A+B:
                if m!=b and (b in mate.get(m,()) or m in mate[b]) and (*sorted((m,b)),'') not in seen and (*sorted((m,b)),'round') not in seen: seen[(*sorted((m,b)),'')]=len(o); o.append(dict(a=m+'.*',b=b+'.*',kind='fixed',least=-.8 if re.search(r'[Ss]crew|[Ss]tud|[Nn]ut|bolt',next(p['name'] for p in P if p['id']==m)) else 0,most=.02,on='',joint=j['id'],state='at 20 C'))
    return sorted(o,key=lambda q:(q['joint'],q['a'],q['b'],q['on'])),open_        # sorted: the same table gives the same bytes
def main(write):
    P,J,O=rd('parts.csv'),rd('joints.csv'),rd('order.csv'); f=os.path.join(H,'arrivals.csv'); old={r['id']:r for r in csv.DictReader(open(f))} if os.path.exists(f) else {}
    A=[old[a['id']] if old.get(a['id'],{}).get('by','table')!='table' else a for a in arrivals(P,J,O)]; Q,op=pairs(P,J)
    if write:
        c=csv.DictWriter(open(f,'w',newline=''),C); c.writeheader(); c.writerows(A)
        for s in sorted({p['section'] for p in P}):
            d=os.path.join(H,'proof',s); os.makedirs(d,exist_ok=True); w=[q for q in Q if q['a'][:3]==s and q['b'][:3]==s]
            c=csv.DictWriter(open(os.path.join(d,'joints.csv'),'w',newline=''),list(Q[0])); c.writeheader(); c.writerows(w)
            c=csv.DictWriter(open(os.path.join(d,'parts.csv'),'w',newline=''),['part','file','count']); c.writeheader(); c.writerows({'part':p['id']+'.*','file':f"placed/{p['id']}.step",'count':p['count']} for p in P if p['section']==s and not p['one_solid_with'])
            json.dump({'units':'mm','steps':[{'id':a['arrival'],'bench':a['bench'],'add':[a['id']+'.*'],**({'way':[a['x'],a['y'],a['z']]} if a['x']!='' else {}),**({'together':a['together']} if a['together'] else {})} for a in A if a['id'][:3]==s]},open(os.path.join(d,'order.json'),'w'),indent=1)
        # two more folders for the judge, so that no joint and no kind stays outside: the pairs that cross a section, and the kinds that are cut from another part's body
        for s in ('BETWEEN','CUT'):
            d=os.path.join(H,'proof',s); os.makedirs(d,exist_ok=True); there={x[:-2] for q in Q if q['a'][:3]!=q['b'][:3] for x in (q['a'],q['b'])} if s=='BETWEEN' else {p['id'] for p in P if p['one_solid_with']}
            w=[q for q in Q if q['a'][:-2] in there and q['b'][:-2] in there]        # with the rows inside a section too: those parts stand beside each other here as well
            c=csv.DictWriter(open(os.path.join(d,'joints.csv'),'w',newline=''),list(Q[0])); c.writeheader(); c.writerows(w)
            c=csv.DictWriter(open(os.path.join(d,'parts.csv'),'w',newline=''),['part','file','count']); c.writeheader(); c.writerows({'part':p['id']+'.*','file':f"placed/{p['id']}.step",'count':p['count']} for p in P if p['id'] in there)
    way=sum(a['x']=='' for a in A); tool=sum(not a['length_mm'] for a in A); lone=[a['id'] for a in A if not a['locates_on']]
    print(f"{len(A)} arrivals in {len(O)} chapters: {len(A)-way} with a first direction from the chapter, {way} open; length and tool filled for {len(A)-tool}; {len(lone)} arrive on the engine with nothing yet to sit on: {', '.join(lone[:12])}")
    print(f"{len(Q)} pairs for the prover from {len(J)} joint rows, {sum(q['kind']=='moving' for q in Q)} of them moving; {len(op)} pairs open (no measurable gap, or a rest gap without its sum): {', '.join(sorted({q[0] for q in op}))[:400]}"); return 1 if way or tool or op else 0
if __name__=='__main__': sys.exit(main('--check' not in sys.argv))
