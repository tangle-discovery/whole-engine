"""One table moves everything. Reads the master rows of numbers.csv, solves the coupled engine (balance.py, cooling.py, thermo.py),
evaluates every derived row from its own formula, checks every range and writes numbers.csv back.
  python3 build_numbers.py                 recompute and write
  python3 build_numbers.py pc=250 T_opb=650   what if: prints what moved by more than 1 % and what leaves its range; writes nothing
  python3 build_numbers.py --check         recompute, compare with the file, exit 1 if any value is stale or out of range.
                                           A row named in red.csv may stand out of range: it is printed each time with the play that owes the cure
  Rows of role `verdict` are results of slower programs (rotor, blade tones, duct motion): verdicts.py recalculates and compares them.
  TABLE=history/numbers-first-draft.csv python3 turbopumps.py    any program on the first draft: gives the "before" figures of the briefs
Solids and sums import values(): a dict symbol -> number. Never copy a number into another file. Calculated, never built."""
import csv, math, os, sys
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(H,os.environ.get('TABLE','numbers.csv')); sys.path.insert(0,H)
COLS=['group','symbol','name','value','unit','low','high','role','kind','formula','source','read_by']
def rows(): return list(csv.DictReader(open(F)))
def values(): return {r['symbol']:float(r['value']) for r in rows()}
PITCH={5:.8,6:1.,8:1.25,10:1.5,12:1.75,14:2.,16:2.,18:2.5,20:2.5,22:2.5,24:3.,27:3.,30:3.5}
def As(d): return .7854*(d-.9382*PITCH[int(d)])**2                      # tensile stress area of an ISO coarse thread, mm2
def compute(over=None,verdicts=None):
    import balance as B, thermo as T
    R=rows(); v={}; over=over or {}
    bad=set(over)-{r['symbol'] for r in R if r['role']=='master'}; slow=verdicts or {}
    if bad: raise SystemExit('not a master number: '+', '.join(sorted(bad)))
    for r in R:
        if r['role']!='derived': v[r['symbol']]=float(over.get(r['symbol'],slow.get(r['symbol'],r['value'])))    # masters, and the stored results of verdicts.py
    v['eta_cstar']=v['eta_er']*v['eta_mr']                               # the only derived number the solver needs beforehand
    m,cy,ch,ct,w=B.solve(v)
    if not cy['closed']: raise SystemExit('THE CYCLE DOES NOT CLOSE at these numbers: a turbine is asked for more work than its gas can give. See ARCHITECTURE.md, the fold.')
    S=cy['S']; k={'p':1e5,'T':1,'rho':1,'h':1e3,'w':1e3,'wis':1e3,'Z':1}; gas={'O':cy['gO'],'F':cy['gF']}
    st=lambda s,q:S[s][q]/k[q]
    def snd(s): return B.sound(gas[s[0]] if s in('O5','O6','O7','F7','F8','F9') else (T.LOX if s[0]=='O' else T.LCH4),S[s])
    hot=[q for q in w if q['z']>ct['zj']]; bell=[q for q in w if q['z']<=ct['zj']]
    wall={'liner':max(hot,key=lambda q:q['Twg']),'bell':max(bell,key=lambda q:q['Twg']),'throat':max(hot,key=lambda q:q['q']),'joint':hot[0],'end':w[-1],'fast':max(hot,key=lambda q:q['v']),'cold':max(hot,key=lambda q:q['Twc'])}
    import cooling as K, rotor as Ro
    def wall100(q,_c={}):                                                   # the throat once more with the whole heat of Bartz, same methane
        if id(v) not in _c:
            m1=dict(m); m1['k_bartz']=1.; h=[a for a in K.march(m1,ct,cy['m_ff'],S['F2']['p']/(1+m['dp_line_F'])-m['dp_ring']*B.BAR*.5,S['F2']['h'],ch['Haw'],ch['H8'],ch['cpw'],ch['c']['T'],ch['gam_s']) if a['z']>ct['zj']]; _c.clear(); _c[id(v)]=max(h,key=lambda a:a['q'])
        return _c[id(v)][q]
    def crit(which,mode):
        O_,F_=Ro.rotors(v); return Ro.beam(**(O_ if which=='O' else F_))[0][mode-1]
    fluid=lambda name,T_,p,q:{'LOX':T.LOX,'LCH4':T.LCH4}[name].st(T_,p*1e5)[q]/k[q]
    env=dict(sqrt=math.sqrt,pi=math.pi,sin=lambda a:math.sin(math.radians(a)),cos=lambda a:math.cos(math.radians(a)),tan=lambda a:math.tan(math.radians(a)),atan=lambda a:math.degrees(math.atan(a)),
      log10=math.log10,exp=math.exp,tanh=math.tanh,wall100=wall100,max=max,min=min,abs=abs,round=round,ceil=math.ceil,As=As,st=st,snd=snd,crit=crit,fluid=fluid,cyc=lambda q:cy[q],chm=lambda s,q:ch[s][q] if q else ch[s],cha=lambda q:ch[q],con=lambda q:ct[q],
      wall=lambda s,q:wall[s][q],face=lambda i:B.face(m,cy,ch)[i],mol=lambda g,s:gas[g].x.get(s,0.),mw=lambda g:1000/gas[g].N,psO=lambda T_:T.O2.psat(T_)/1e5,psF=lambda T_:T.CH4.psat(T_)/1e5,solved=lambda q:m[q],r_wall=lambda z:next(a[1]+(b[1]-a[1])*(z-a[0])/(b[0]-a[0]) for a,b in zip(ct['pts'],ct['pts'][1:]) if b[0]<=z<=a[0]))
    todo=[r for r in R if r['role']=='derived']                           # rows stay in reading order; a formula waits until its inputs exist
    while todo:
        late=[]; why=''
        for r in todo:
            try: v[r['symbol']]=float(eval(r['formula'],{'__builtins__':{}},{**env,**v}))
            except (NameError,KeyError) as e: late.append(r); why=f"{r['symbol']} = {r['formula']}: {type(e).__name__} {e}"
            except Exception as e: raise SystemExit(f"{r['symbol']} = {r['formula']}: {type(e).__name__} {e}")
        if len(late)==len(todo): raise SystemExit(why)
        todo=late
    return R,v,dict(m=m,cycle=cy,chamber=ch,contour=ct,wall=w)
def show(x):
    a=abs(x); return '0' if a==0 else f'{x:.4g}' if a<1000 else f'{x:.1f}' if a<1e5 else f'{x:.6g}'
def outside(R,v): return [(r['symbol'],v[r['symbol']],r['low'],r['high'],r['name']) for r in R if (r['low'] and v[r['symbol']]<float(r['low'])-1e-9) or (r['high'] and v[r['symbol']]>float(r['high'])+1e-9)]
def owned():
    f=os.path.join(H,'red.csv'); return {r['symbol']:r['owner'] for r in csv.DictReader(open(f))} if os.path.exists(f) else {}
if __name__=='__main__':
    a=sys.argv[1:]; over=dict((k,float(x)) for k,x in (q.split('=') for q in a if '=' in q)); old=rows(); R,v,_=compute(over)
    if over or '--check' in a:
        lim=.01 if over else 1e-3; n=0
        for r in old:
            x=float(r['value'] or 'nan'); y=v[r['symbol']]
            if not abs(y-x)<=lim*max(abs(x),1e-9): n+=1; print(f"{r['symbol']:16s} {show(x):>10s} -> {show(y):>10s} {r['unit']:8s} {r['name']}")
        o=outside(R,v)
        red=owned()
        for q in o: print('RED, OWED BY '+red[q[0]] if q[0] in red else 'OUT OF RANGE',q[0],show(q[1]),'allowed',q[2],'to',q[3],'|',q[4])
        bad_=[q for q in o if q[0] not in red]; print(f'{len(old)} numbers, {n} moved, {len(o)} out of range, {len(o)-len(bad_)} of them known and owed')
        if over: print('Not recalculated here:',sum(r['role']=='verdict' for r in old),'verdict rows. python3 verdicts.py',' '.join(q for q in a if '=' in q))
        sys.exit(1 if (n and not over) or bad_ else 0)
    with open(F,'w',newline='') as f:
        c=csv.DictWriter(f,COLS); c.writeheader()
        for r in R:
            if r['role']=='derived': r['value']=show(v[r['symbol']])
            c.writerow(r)
    o=outside(R,v); print(len(R),'numbers,',sum(r['role']=='master' for r in R),'masters,',len(o),'out of range'); [print('OUT OF RANGE',q[0],show(q[1]),q[2],q[3],q[4]) for q in o]
