"""Why can the chamber pressure not simply rise, and what would have to be rebuilt so that it can.
  python3 step_up.py               the ladder: each pressure with the sizes that hold it, solved again, and what is still out of range (half a minute)
  python3 step_up.py 250           writes sisters/250bar/numbers.csv, a complete table every program reads: TABLE=sisters/250bar/numbers.csv
Each rung also runs the slow programs (both rotors, all blade tones, the inlet ducts: verdicts.py) and the rules between rows (build_tables.shapes).
Without them 250 bar seemed to hold with thirteen changes: the oxygen wheel then rang at 33.5 times a turn under 37 vanes, and the first methane
wheel at 19.7 under a ring of 18 flames. 41 vanes and longer methane blades (phi_t_F 0.40) cure both.
The same part programs must rebuild from that table: this is the first of the three changes an outsider makes (COMMISSION 7, point 7).
Film costs impulse: 0.12 percent for each percent of film (COMBUSTION 7.3), carried in eta_mr. Strength rows of the hot metals are for 600 and
875 K; every kelvin more is owed a creep sum. Calculated, never built."""
import csv, os, sys, tempfile
from build_numbers import H, COLS, compute, outside, show
S250=dict(pc=250,T_fpb=905,f_film=.07,eta_mr=.988,t_hw=.6,h_ch_t=6.2,d_shaft_F=53,D_dome_F=150,d_tb_O=30,d_bore_O=32,db_pO=30,bc_pO=430,nb_pF=22,bc_pF=384,phi_t_F=.40,n_v_O=41)
S260=dict(S250,pc=260,T_fpb=925,T_opb=650,f_film=.075,eta_mr=.9876,t_jacket=12.5,L_recess=2.5,phi_t_F=.39,D_bpi_F=184)
S270=dict(S260,pc=270,T_opb=650,f_film=.08,eta_mr=.987,h_ch_t=7.7,D_bpi_O=210,D_bpi_F=184,t_jk_top=23)
LADDER={'230 as drawn':{},'240 as drawn':dict(pc=240),'250 as drawn':dict(pc=250),'250 changed':S250,'260 changed':S260,'270 changed':S270}
def write(p,R,v,over,note=False):
    for r in R:
        if r['symbol'] in over and note: r['source']=f"Step to {over['pc']:g} bar, was {show(float(r['value']))}. "+r['source']
        r['value']=show(v[r['symbol']]) if r['role']!='master' else (str(over[r['symbol']]) if r['symbol'] in over else r['value'])
    with open(p,'w',newline='') as f: c=csv.DictWriter(f,COLS); c.writeheader(); c.writerows(R)
def rung(over,to=None):
    """solve, run the slow programs on the result, solve again with their answers: rows, values, what is out of range"""
    import verdicts; from build_tables import shapes
    R,v,_=compute(over); p=to or os.path.join(tempfile.mkdtemp(),'numbers.csv'); write(p,[dict(r) for r in R],v,over); y=verdicts.fresh(p); R,v,_=compute(over,y)
    if to: write(to,R,v,over,True)
    return R,v,[f'{q[0]} {show(q[1])}' for q in outside(R,v)]+shapes(v)[0]
if __name__=='__main__':
    if len(sys.argv)>1:
        if sys.argv[1]!='250': raise SystemExit('only the 250 bar table is worked out')
        d=os.path.join(H,'sisters','250bar'); os.makedirs(d,exist_ok=True); R,v,out=rung(S250,os.path.join(d,'numbers.csv')); print('sisters/250bar/numbers.csv written, with its twelve slow verdicts; out of range: '+(', '.join(out) or 'nothing'))
    else:
        for n,c in LADDER.items():
            R,v,out=rung(c); k=len(c)-1; print(f"{n+(f', {k} sizes' if k>0 else ''):24s} pumps {v['p_O2']:.0f} and {v['p_F2']:.0f} bar, copper {v['T_wg']:.0f} K, {v['N_liner_3']:.0f} to {v['N_liner']:.0f} cycles, whirl {v['ld_O']:.2f} and {v['ld_F']:.2f}, sea level {v['F_sl']:.0f} kN, vacuum impulse {v['Isp_vac']:.1f} s; out of range: "+(', '.join(out) or 'nothing'),flush=True)
