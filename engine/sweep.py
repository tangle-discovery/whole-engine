"""How the balance answers when one assumption is wrong. Uses numbers.csv; jacket heat and pressure drop held at their solved values.
  python3 sweep.py         one change at a time        python3 sweep.py mc 60     all assumptions drawn at once, 10 / 50 / 90 % values
Calculated, never built."""
import random, sys
from build_numbers import values
from balance import cycle
v=values(); base=dict(v)
def run(**k):
    q={**base,**k}; r=cycle(q)
    if not r['closed']: return None
    S=r['S']; return [r['PRo'],r['PRf'],S['O2']['p']/1e5,S['O5']['p']/1e5,S['F2']['p']/1e5,S['F7']['p']/1e5,r['Po']/1e6,r['Pf']/1e6,S['O6']['T'],S['F8']['T']]
H=['PR ox','PR fuel','LOX pump bar','ORPB bar','CH4 pump bar','FRPB bar','P ox MW','P fuel MW','ox exhaust K','fuel exhaust K']
def line(t,**k):
    x=run(**k); print(f'{t:34s}','| '+' | '.join(f'{a:7.3f}' if i<2 else f'{a:7.1f}' for i,a in enumerate(x)) if x else '| no solution',flush=True)
if len(sys.argv)>1 and sys.argv[1]=='mc':
    random.seed(7); n=int(sys.argv[2]); out=[]; lost=0; w=dict(eta_po=.03,eta_pf=.03,eta_to=.03,eta_tf=.03,dT_fpb=35,dp_jacket=25,Q_jacket=8,dp_inj_O=.02,dp_inj_F=.02,dp_inj_opb=.03,dp_inj_fpb_O=.03,dp_line_O=.01,k_face=.012,f_rec_O=.01,f_rec_F=.015,f_leak_O=.007,f_leak_F=.008,T_opb=10,T_fpb=15)
    for _ in range(n):
        x=run(**{k:random.gauss(base[k],s) for k,s in w.items()}); out.append(x) if x else None; lost+=x is None
    print(f'{n} draws, {lost} without a solution. One standard deviation of each input:',w)
    for i,h in enumerate(H): c=sorted(o[i] for o in out); print(f'{h:16s} {c[int(.1*len(c))]:8.2f} {c[len(c)//2]:8.2f} {c[int(.9*len(c))]:8.2f}')
else:
    print(' '*34,'| '+' | '.join(H)); line('nominal')
    for p in (200,250,260,270,280,290,300): line(f'chamber {p} bar',pc=p)
    for T in (560,580,620,650,700,800): line(f'ox-rich gas {T} K',T_opb=T)
    for T in (825,850,900,950): line(f'fuel-rich gas {T} K',T_fpb=T)
    E=('eta_po','eta_to','eta_pf','eta_tf')
    for k in E: line(k+' 3 points lower',**{k:v[k]-.03})
    line('all four 3 points lower',**{k:v[k]-.03 for k in E}); line('all four 5 points lower',**{k:v[k]-.05 for k in E}); line('the same with 650 K and 925 K',T_opb=650,T_fpb=925,**{k:v[k]-.05 for k in E})
    line('shortfall 0 K (equilibrium)',dT_fpb=0); line('shortfall 150 K',dT_fpb=150); line('jacket 40 bar more',dp_jacket=v['dp_jacket']+40); line('jacket heat 25 % more',Q_jacket=v['Q_jacket']*1.25)
    line('injector drops 6 %',dp_inj_O=.06,dp_inj_F=.06); line('face loss of a liquid injector 3.1 %',k_face=1.031); line('oxygen at 70 K',T_O1=70)
