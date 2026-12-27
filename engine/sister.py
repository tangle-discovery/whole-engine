"""A smaller or larger sister of this engine: a first table to argue with, not a design.
  python3 sister.py 240            the same cycle at 240 kg/s; prints what falls out of its range; writes sisters/240/numbers.csv
  TABLE=sisters/240/numbers.csv python3 check.py       any program then reads the sister
At equal pressures and temperatures every flow area goes with the flow, so every length goes with its square root k, every speed of rotation with 1/k,
every force with k squared, every mass with k cubed. Stress, tip speed and pressure stay. Four things do not scale, and they are what a sister has to solve:
wall and channel of the copper (a printer and the flame set them), least gaps, roughness, and the wall of small screws. Limits given in mm or rpm scale along
with their size. Calculated, never built."""
import csv, os, sys
H=os.path.dirname(os.path.abspath(__file__)); m1=float(sys.argv[1]); R=list(csv.DictReader(open(os.path.join(H,'numbers.csv')))); D={r['symbol']:r for r in R}
k=(m1/float(D['mdot']['value']))**.5
FIX={'t_hw','t_hw_bell','t_bell_mid','t_bell_lip','t_close','w_rib_min','h_ch_t','ks_ch','w_bell_max','h_bell_j','h_bell_e'}              # set by printer and flame
HAND={'mdot':m1/float(D['mdot']['value'])}
POW={'mm':1,'um':1,'rpm':-1,'kg':3,'kg/s':2,'kN':2,'kN m':3,'N m':3,'MW':2,'MN/m':1,'kg m2':5}
def go(r,x):
    if not x or r['symbol'] in FIX or r['symbol'].startswith('n_') or r['symbol'].startswith('nb_') or r['symbol'].startswith('N_ch'): return x
    if r['symbol'].startswith('N_') and r['unit']!='rpm': return x
    f=HAND.get(r['symbol'],k**POW.get(r['unit'],0)); return f'{float(x)*f:.6g}'
for r in R:
    if r['role']=='master': r['value']=go(r,r['value'])
    for q in ('low','high'): r[q]=go(r,r[q])
from build_numbers import PITCH
n=round(float(D['N_ch']['value'])*k/12)*12
for r in R:
    if r['symbol'].startswith('db_'): r['value']=str(min((d for d in PITCH if d>=float(r['value'])-.2),default=max(PITCH)))          # the next thread anybody can buy
    if r['symbol']=='N_ch': r['value']=str(n); r['low']=r['high']=''
d=os.path.join(H,'sisters',sys.argv[1]); os.makedirs(d,exist_ok=True); f=os.path.join(d,'numbers.csv')
with open(f,'w',newline='') as h: c=csv.DictWriter(h,list(R[0])); c.writeheader(); c.writerows(R)
os.environ['TABLE']=os.path.join('sisters',sys.argv[1],'numbers.csv')
import subprocess
print(f'lengths x {k:.3f}, speeds x {1/k:.3f}, {n} channels in the copper'); sys.exit(subprocess.call([sys.executable,os.path.join(H,'build_numbers.py')]))
