"""Where every piece stands. One frame for all: the engine's, millimetres, origin at the centre of the injector face, +Z to the vehicle,
+X to the oxygen turbopump. A part is drawn in its own frame (axis = its own +Z, its seat at z = 0) and placed by one row for each piece.
  python3 places.py            write the places that follow from the table alone: elements, tie bolts, stud circles. Rows that a section
                               has changed by hand (column by = something else than `table`) are kept
  python3 places.py --check    count: has every kind of every section as many rows as parts.csv has pieces? exit 1 while one is short
places/<SECTION>.csv: id, piece, x, y, z, ax, ay, az (where the part's own +Z points), turn_deg (about that axis), by
Piece numbers run from +X, counterclockwise seen from the vehicle, inside row first: INJ-J01.117. Calculated, never built."""
import csv, math, os, sys
from build_numbers import H, values
C=['id','piece','x','y','z','ax','ay','az','turn_deg','by']; D=os.path.join(H,'places')
TIES=((27.18,(30.,)),(72.55,(7.5,52.5)),(110.01,(30.,)),(132.35,(5.,55.)),(151.37,(21.43,38.57)),(153.06,(4.29,55.71)))     # radius, angles in each sixth, at a ring spacing of 20.55
def elements(v): return [(k,k*v['s_pitch']*math.cos(2*math.pi*i/(6*k)),k*v['s_pitch']*math.sin(2*math.pi*i/(6*k))) for k in range(1,int(v['n_rows'])+1) for i in range(6*k)]
def ties(v): s=v['s_pitch']/20.55; return [(r*s*math.cos(math.radians(a+60*k)),r*s*math.sin(math.radians(a+60*k))) for r,A in TIES for a in sorted(a+60*k for k in range(6) for a in A) for k in (0,)]
def seed(v):
    o={}
    def put(i,xy,z,up=1.,turn=lambda n:0.): o.setdefault(i[:3],[]).extend(dict(zip(C,(i,n+1,f'{x:.3f}',f'{y:.3f}',f'{z:.3f}',0,0,int(up),f'{turn(n):.2f}','table'))) for n,(x,y) in enumerate(xy))
    el=[(x,y) for _,x,y in elements(v)]
    put('INJ-J01',el,v['L_recess']); put('INJ-J03',el[:len(el)-48],0-0+10.); put('INJ-J08',el[-48:],10.); put('INJ-J06',ties(v),-1.); put('INJ-J05',[(0,0)],0.)
    ring=lambda x,bc,n: [(x+bc/2*math.cos(2*math.pi*(i+.5)/n),bc/2*math.sin(2*math.pi*(i+.5)/n)) for i in range(int(n))]
    for i,x,s,z,up in (('MCC-F01',0,'mcc',v['z_mcc'],-1),('INJ-F01',0,'cap',v['z_lid'],1),('GIM-S02',0,'gim',v['z_dome_top'],1),('OPB-F01',v['X_O'],'opb',v['z_tin_O'],1),('OPB-F04',v['X_O'],'opi',v['z_opb_inj'],1),('FPB-F01',v['X_F'],'fpb',v['z_tin_F'],1),('FPB-F04',v['X_F'],'fpi',v['z_fpb_inj'],1)):
        bc=v.get('bc_'+s,280. if s=='gim' else None); put(i,ring(x,bc,v['nb_'+s]),z,up)
    return o
def read(sec):
    f=os.path.join(D,sec+'.csv'); return list(csv.DictReader(open(f))) if os.path.exists(f) else []
def count(parts):
    """per section: (pieces placed, pieces wanted, kinds that are short or over)"""
    o={}
    for s in sorted({p['section'] for p in parts}):
        n={}; [n.__setitem__(r['id'],n.get(r['id'],0)+1) for r in read(s)]; W={p['id']:int(p['count']) for p in parts if p['section']==s}
        o[s]=(sum(min(n.get(i,0),w) for i,w in W.items()),sum(W.values()),[i for i,w in W.items() if n.get(i,0)!=w]+[i for i in n if i not in W])
    return o
if __name__=='__main__':
    v=values(); parts=list(csv.DictReader(open(os.path.join(H,'parts.csv'))))
    if '--check' not in sys.argv:
        os.makedirs(D,exist_ok=True); W={p['id']:int(p['count']) for p in parts}
        for s,R in seed(v).items():
            old=[r for r in read(s) if r['by']!='table']; keep={r['id'] for r in old}; R=[r for r in R if r['id'] not in keep]
            for i in {r['id'] for r in R}:
                if sum(r['id']==i for r in R)!=W[i]: raise SystemExit(f"{i}: the table gives {sum(r['id']==i for r in R)} places, parts.csv has {W[i]} pieces")
            with open(os.path.join(D,s+'.csv'),'w',newline='') as f: c=csv.DictWriter(f,C); c.writeheader(); c.writerows(R+old)
        E=[(0.,0.)]+[(x,y) for _,x,y in elements(v)]; T=ties(v)
        print(f"tie bolts: {len(T)}, nearest element axis {min(math.hypot(x-a,y-b) for x,y in T for a,b in E):.2f} mm, nearest other bolt {min(math.hypot(x-a,y-b) for x,y in T for a,b in T if (x,y)!=(a,b)):.1f} mm")
        P=[(r*math.cos(t/40*math.pi/3),r*math.sin(t/40*math.pi/3)) for r in range(0,176,3) for t in range(41)]; print(f"   farthest point of the plate from a bolt {max(min(math.hypot(x-a,y-b) for a,b in T) for x,y in P):.1f} mm")
    K=count(parts); a=sum(q[0] for q in K.values()); b=sum(q[1] for q in K.values())
    print(' '.join(f'{s} {q[0]}/{q[1]}' for s,q in K.items())); print(('ok   ' if a==b else 'RED  '),a,'of',b,'pieces have a place'); sys.exit(0 if a==b else 1)
