"""Results of the slower programs, held in numbers.csv as rows of role `verdict`: rotor damping and movement (turbopumps.py T8), blade
tones (T4), joint angles of the inlet ducts (ducts_metals.py D3). A stored result goes stale when a master moves, so it is recalculated here.
  python3 verdicts.py              compare every verdict row with a fresh calculation, exit 1 if one is stale
  python3 verdicts.py --write      write the fresh values into numbers.csv (then run build_numbers.py). Keeper of the tables only
  python3 verdicts.py pc=250       the same rows on a changed engine; writes nothing
Calculated, never built."""
import csv, json, math, os, subprocess, sys, tempfile
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
T8='''import sys; sys.argv=['x','T0']
import json, turbopumps as t
v=t.v; o={}
for s,rot,metal in (('O',t.Oo,'K500'),('F',t.Ff,'IN718')):
    om=v['om_'+s]; lo=v['z_disc_O'] if s=='O' else v['z_disc2_F']
    for k,gap in (('ld_',1.),('ld2_',2.)):
        S,_,_=t.supports(s,1.,t.BU[s],gap=gap); q,zs=t.rotor(rot['stations'],rot['discs'],S,metal,om); o[k+s]=min(x[1] for x in q if 8e3<x[0]<30e3 and abs(x[2][zs.index(float(lo))])>.3*max(abs(x[2])))
    S,_,_=t.supports(s,1.,t.BU[s]); zi=(v[f'z_ind_{s}_LE']+v[f'z_ind_{s}_TE'])/2; zm=v['z_imp_O'] if s=='O' else v['z_imp1_F']; b=v['b_hub_'+s]/2
    y=t.solve_rotor(s,S,om,{zm:{'O':8e3,'F':6e3}[s],zi:{'O':27e3,'F':9.4e3}[s]}); o['x_ring_'+s]=y(zm-b)
    if s=='O': o['x_brg_O']=y(v['z_brg_O_PE'])
g=lambda *a: t.stage('',*a,False)['f1']
o['f_bl_O']=g(t.uO,v['phi_t_O'],v['psi_t_O'],.5,v['r_m_O'],v['h_bl_O'],int(v['n_b_O']),int(v['n_v_O']),v['T_O'],t.dpO,.70,.8,.24,8440.,170e9,1.,v['N_O'])
o['f_bl1_F']=g(t.uF,v['phi_t_F'],v['psi_t_F'],.5,v['r_m_F'],t.h1,int(v['n_b1_F']),int(v['n_v1_F']),v['T_F']/2,.5*(v['p_F7']-t.pm)*t.BAR,.70,.8,.24,8250.,170e9,1.,v['N_F'])
o['f_bl2_F']=g(t.uF,v['phi_t_F'],v['psi_t_F'],.5,v['r_m_F'],v['h_bl_F'],int(v['n_b2_F']),int(v['n_v2_F']),v['T_F']/2,.5*(t.pm-v['p_F8'])*t.BAR,.70,.8,.24,8250.,170e9,1.,v['N_F'])
print('@@'+json.dumps(o))'''
def fresh(table=None):
    env={**os.environ,**({'TABLE':table} if table else {})}; run=lambda *a: subprocess.run([sys.executable,*a],cwd=H,env=env,capture_output=True,text=True)
    r=run('-c',T8)
    if '@@' not in r.stdout: raise SystemExit(r.stderr[-1500:])
    o=json.loads(r.stdout.split('@@')[1])
    for l in run('ducts_metals.py','D3').stdout.splitlines():
        for s,n in (('O','oxygen, CHOSEN'),('F','methane, CHOSEN')):
            if n in l: o['ang_duct_'+s]=max(float(x) for x in l.split('worst angles')[1].replace('deg','').replace(',',' ').split() if x.replace('.','').isdigit())
    return o
if __name__=='__main__':
    import build_numbers as BN
    a=sys.argv[1:]; over=dict((k,float(x)) for k,x in (q.split('=') for q in a if '=' in q)); tab=None
    if over:
        R,v,_=BN.compute(over); tab=os.path.join(tempfile.mkdtemp(),'numbers.csv')
        for r in R: r['value']=repr(v[r['symbol']])
        with open(tab,'w',newline='') as f: c=csv.DictWriter(f,BN.COLS); c.writeheader(); c.writerows(R)
    R=BN.rows(); o=fresh(tab); bad=0
    for r in R:
        if r['role']!='verdict': continue
        x=float(r['value']); y=o.pop(r['symbol']); st=abs(y-x)>.02*max(abs(x),.02); lim=(r['low'] and y<float(r['low'])) or (r['high'] and y>float(r['high'])); bad+=bool(st and not over)+bool(lim)
        print(f"{r['symbol']:12s} stored {BN.show(x):>8s} fresh {BN.show(y):>8s} {r['unit']:4s} {'MOVED' if st else 'holds'}{'  OUT OF RANGE' if lim else ''}  {r['name'][:90]}")
        if '--write' in a and not over: r['value']=BN.show(y)
    if o: print('calculated but in no row:',o); bad+=1
    if '--write' in a and not over:
        with open(BN.F,'w',newline='') as f: c=csv.DictWriter(f,BN.COLS); c.writeheader(); c.writerows(R)
        print('written; now build_numbers.py'); sys.exit(0)
    sys.exit(1 if bad else 0)
