"""Sums behind SIMULATION-AND-PROOF.md. Reads the shared table, writes nothing. Calculated, never built.
python3 proof_sums.py            screening sums (seconds)
python3 proof_sums.py rotor      damped shaft modes (own matrices, not those of rotor.py)
python3 proof_sums.py bush       the same with the turbopump lead's damper bush at the hot end
python3 proof_sums.py jacket     three grids of the coolant march
python3 proof_sums.py spread 250 1   the balance with drawn inputs at 250 bar; 0 independent efficiencies, 1 one cause for all four
Properties marked NIST are read from the NIST Chemistry WebBook at the state named."""
import sys, math, csv, os
from math import pi, sqrt, log10, log
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
v={}
for r in csv.DictReader(open(os.path.join(HERE,os.environ.get('TABLE','numbers.csv')))):
    try: v[r['symbol']]=float(r['value'])
    except ValueError: pass
def head(t): print('\n'+t)
def out(k,*a): print('  %-46s'%k,*[('%.4g'%x if isinstance(x,float) else x) for x in a])

# viscosity in Pa s, NIST
MU=dict(O2=208e-6,O5=41.2e-6,O6=36.2e-6,F2=123.6e-6,F7=33e-6)

def walls():
    head('1 WALLS: how small is a wall unit, how smooth is smooth')
    rows=[('oxygen impeller, blade','rho_O2','O2',200,.12),('oxygen impeller, rim','rho_O2','O2',v['u2_O'],pi*.256/6),('methane impeller, blade','rho_F2','F2',250,.11),
          ('oxygen-rich vane','rho_O5','O5',330,.030),('oxygen-rich blade','rho_O6','O6',300,.024),('methane-rich blade','rho_F7','F7',350,.020)]
    for n,rh,mu,w,L in rows:
        nu=MU[mu]/v[rh]; Re=w*L/nu; cf=.455/log10(Re)**2.58; lv=nu/(w*sqrt(cf/2)); ks=5.863*.8e-6; cfr=(1.89+1.62*log10(L/ks))**-2.5
        print(f'  {n:26s} Re {Re:.1e}  wall unit {lv*1e9:4.0f} nm  smooth up to ks {5*lv*1e6:.2f} um  at Ra 0.8 um: ks+ {w*sqrt(cfr/2)*ks/nu:4.0f}, friction x{cfr/cf:.2f}')
    # cooled channel at the throat: state from cooling.py
    rho,mu,V,w,h,k=302.2,3.957e-5,108.3,1.283e-3,8e-3,15e-6; Dh=2*w*h/(w+h); Re=rho*V*Dh/mu
    f=(-1.8*log10((k/Dh/3.7)**1.11+6.9/Re))**-2; f0=(-1.8*log10(6.9/Re))**-2; ut=V*sqrt(f/8); lv=mu/rho/ut
    print(f'  channel at the throat: Dh {Dh*1e3:.2f} mm Re {Re:.2e} f {f:.4f} (smooth {f0:.4f}, x{f/f0:.2f}) wall unit {lv*1e9:.0f} nm ks+ {k/lv:.0f} pressure fall {f/Dh*.5*rho*V*V/1e5/1e2:.2f} bar/cm')
    out('minimal rough-wall box, 300 x 1000 units, um',300*lv*1e6,1000*lv*1e6); out('box that holds six grains of 15 um, um',90.)

def cavitation():
    head('2 SUCTION')
    for n,rl,rv,L,cp,T,ps,ui in (('oxygen',1142.6,4.47,213.1e3,1.70e3,90.2,v['NPSP_O'],v['u_ind_O']),('methane',422.8,1.816,510.8e3,3.48e3,111.7,v['NPSP_F'],v['u_ind_F'])):
        dT=rv*L/rl/cp; dp=L*rv/T/(1-rv/rl); w2=ui**2*1.01
        print(f'  {n}: tip cavitation number {ps*1e5/(.5*rl*w2):.4f}; cooling at equal volumes of vapour and liquid {dT:.2f} K = {dT*dp/1e5:.3f} bar, {dT*dp/1e5/ps*100:.1f} % of the suction pressure')

def counts():
    head('3 COUNTS: k Zs = n Zr + m, m nodal diameters; m = 0 breathes, m = 1 shakes the shaft')
    def f(Zr,Zs,ks): return ' '.join('k%d:m%d'%(k,min(abs(k*Zs-n*Zr) for n in range(200))) for k in ks)
    for lab,Zr,Zs in [('oxygen pump, 12 blade tips, %d vanes'%s,12,s) for s in (11,15,10,14)]+[('methane pump, 12 blade tips, %d vanes'%s,12,s) for s in (13,15,10,14)]+[('oxygen turbine 43/31',43,31),('methane turbine 47/31',47,31),('methane turbine 47/37',47,37),('methane turbine 53/37',53,37),('proposed oxygen 29/37',29,37),('proposed methane 31/43',31,43),('proposed methane 29/37',29,37)]: print(f'  {lab:42s}',f(Zr,Zs,range(1,7)))
    out('main blades only (6): 11, 13, 15, 10, 14',' | '.join(f(6,s,(1,2,3,4)) for s in (11,13,15,10,14)))
    out('blade passing at the vanes Hz, O and F',12*v['N_O']/60,12*v['N_F']/60)
    out('vane harmonic felt by the wheel Hz (11, 13)',11*v['N_O']/60,13*v['N_F']/60)

def ring_growth():
    head('4 DAMPER RING GAP')
    for n,rho,E,D,om,c in (('oxygen, K-500',8440,183e9,v['D_ring_O'],v['om_O'],v['c_ring_O']),('methane, Ti-5Al-2.5Sn',4480,125e9,v['D_ring_F'],v['om_F'],v['c_ring_F'])):
        r=D/2e3; g=rho*om**2*r**3/E*1e3; print(f'  {n}: free thin ring grows {g:.3f} mm, solid disc rim {g*.17:.3f} mm, running gap {c} mm')
    for n,lo,mid,hi in (('oxygen J-A11',.12,.15,.18),('methane J-F12, J-F13',.10,.12,.15)): out(n+' stiffness over the gap band, K as 1/c',mid/lo,mid/hi)

def wheel():
    head('5 OXYGEN WHEEL')
    rho,nu,a,b,om=8440,.32,.009,v['r_hub_t_O']/1e3,v['om_O']; rim=.35*v['s_bl_O']*1e6
    k=lambda w:rim*(w/om)**2*b*b/(b*b-a*a)
    H=lambda r,w:((3+nu)/8*rho*w*w*(a*a+b*b+(a*b/r)**2-(1+3*nu)/(3+nu)*r*r)+k(w)*(1+(a/r)**2))/1e6
    S=lambda r,w:((3+nu)/8*rho*w*w*(a*a+b*b-(a*b/r)**2-r*r)+k(w)*(1-(a/r)**2))/1e6
    for x in (1,1.15,1.2): print(f'  speed {x:.2f}: bore hoop {H(a,x*om):.0f}  at r 60 mm hoop {H(.06,x*om):.0f} radial {S(.06,x*om):.0f}, edge of a hole there {3*H(.06,x*om)-S(.06,x*om):.0f} MPa; mean hoop {v["s_disc_O"]*x*x:.0f}; yield {v["Sy_K500_hot"]:.0f}')
    # mean hoop by a second route: half the wheel against its own pull, uniform thickness
    I=rho*om**2*(b**3-a**3)/3; out('mean hoop by half-body balance MPa',(I+rim*b)/(b-a)/1e6)
    out('burst over running speed, 0.85 of Su on the mean',sqrt(.85*v['Su_K500_hot']/v['s_disc_O']))

def heat_times():
    head('6 THERMAL')
    c=(3*(1-.3**2))**.25/(4*(1-.3**2))
    for n,E,al,dT,r,t in (('oxygen shaft in its dam zone',175e9,13.8e-6,v['t_O6']-108,.0365,.028),('oxygen dam, 1.5 mm shell',179e9,13.9e-6,430,.0896,.0015),('methane shaft',200e9,13.5e-6,v['t_F8']-142,.031,.024),('methane dam, 1.5 mm shell',205e9,13e-6,680,.0892,.0015)):
        g=dT/.06   # thin shell, slope of temperature starts at one section: M = D b a r T'/2, stress = (3(1-n2))^(1/4)/(4(1-n2)) E a T' sqrt(r t)
        print(f'  {n}: {dT:.0f} K over 60 mm; bending where the slope starts {c*E*al*g*sqrt(r*t)/1e6:.0f} MPa')
    for n,L,k,rho,cp in (('copper hot wall 0.7 mm',.7e-3,315,8750,420),('718 jacket 11 mm',11e-3,11.4,8190,435),('half a turbine blade 2.5 mm',2.5e-3,20,8440,460),('K-500 casing 20 mm',20e-3,17.5,8440,420),('half the wheel 20 mm',20e-3,20,8440,460),('shaft 35 mm',35e-3,17.5,8440,420)): out('settling time s, '+n,L*L*rho*cp/k)
    L=60e-3; a=17.5/(8440*420); out('dam 60 mm long: L2/(pi2 alpha) s',L*L/a/pi**2)

def wet():
    head('7 WET MODES of an impeller disc: mass of fluid against mass of metal, per area')
    for n,rf,rs,t,a in (('oxygen, K-500 disc 10 mm',v['rho_O2'],8440,.010,.128),('methane, titanium disc 8 mm',v['rho_F2'],4480,.008,.1115)):
        for m in (2,3):
            kk=m/(.8*a); free=rf/kk; gap=lambda g:rf/(kk*math.tanh(kk*g))
            print(f'  {n}, {m} diameters: open fluid x{1/sqrt(1+2*free/(rs*t)):.2f}; 5 mm gap on one side x{1/sqrt(1+(free+gap(.005))/(rs*t)):.2f}; 5 mm both sides x{1/sqrt(1+2*gap(.005)/(rs*t)):.2f}')

def piston():
    head('7b BALANCE PISTON: a pocket of liquid between two gaps. Damping = A2 R - K C R, so K must stay below A2/C = A rho c2 / depth')
    # state of the pocket from NIST: oxygen 199.9 bar, 110 K; methane 468.6 bar, 145 K. Static stiffness from turbopumps.py
    for n,o,i,K,rho,c in (('oxygen',v['D_bp_O'],v['D_bpi_O'],5992e6,1094.5,859.4),('methane',v['D_bp_F'],v['D_bpi_F'],2634e6,420.5,1463.1)):
        A=pi/4*(o**2-i**2)/1e6; print(f'  {n}: area {A*1e4:.1f} cm2; shut pocket 3 mm deep {A*rho*c*c/.003/1e6:.0f} MN/m against {K/1e6:.0f} of the gaps; deepest stable pocket {A*rho*c*c/K*1e3:.2f} mm, volume {A*A*rho*c*c/K*1e6:.0f} cm3 with every hole joined to it')
    out('sound at blade passing: wave length m, O and F',1030/(12*v['N_O']/60),1617/(12*v['N_F']/60))

def element():
    head('8 INJECTOR ELEMENT')
    lip=(12.48-9.482)/2; du=v['v_fu']-v['v_ox']; uc=(sqrt(v['rho_F9'])*v['v_fu']+sqrt(v['rho_O7'])*v['v_ox'])/(sqrt(v['rho_F9'])+sqrt(v['rho_O7']))
    out('post lip mm',lip); out('convection speed of the shear layer m/s',uc); out('lip wake tone at St 0.2, Hz',.2*uc/(lip/1e3))
    out('Re of the oxygen-rich jet',v['rho_O7']*v['v_ox']*9.482e-3/3.6e-5)
    n=.025*.025*.06/(1e-4)**3; cells=1.3*n; dt=.5*1e-4/(1250+300); T=8*.15/v['v_fu']; st=T/dt
    out('cells at 0.1 mm round the lip and flame, with coarse rest',cells); out('time step s, time simulated s, steps',dt,T,st); return cells*st

def cost(les):
    head('9 COST')
    cpu=lambda c,f=2.5:c/1e9*100/3600*7.20*f     # node 192 cores, 10e6 cell-iterations/s, 7.20 USD/h, factor 2.5 for real fluid and coupled solver
    gpu=lambda c,f=5:c/1.1e8*f/3600*3.0           # H100: 1.1e8 cell-steps/s for 8 equations, 3 stages; factor 5 for real fluid and species; 3 USD/h
    jobs=[('pump passage, steady, 3 grids x 5 flows',cpu(19e6*3000*5),19e6*3000*5),('inducer, cavitating, whole, one suction pressure, 10 turns',cpu(25e6*720*5*10),25e6*36000),('oxygen pump whole, sliding, 6 turns',cpu(60e6*360*10*6),60e6*21600),
          ('side cavity, 6 gaps',cpu(8e6*5000*6),8e6*30000),('turbine stage, one passage, 3 grids x 5 points',cpu(28e6*4000*5),28e6*20000),('turbine whole ring, 3 turns',cpu(74*3e6*43*40*5*3),74*3e6*25800),
          ('hot wall and channel, 3 grids x 5 stations',cpu(24e6*5000*5),24e6*25000)]
    for n,u,c in jobs: print(f'  {n:58s} {c:.1e} cell-iterations  {u:7.0f} USD  {u/7.2:6.0f} node hours')
    u=gpu(les); print(f'  {"injector element, large eddies":58s} {les:.1e} cell-steps       {u:7.0f} USD  {u/3:6.0f} card hours')
    out('all of the above once USD',sum(j[1] for j in jobs)+u)

def luck():
    head('10 LUCK')
    from math import comb
    n,k=120,2; p=k/n; z=1.96; d=1+z*z/n; c=(p+z*z/2/n)/d; h=z*sqrt(p*(1-p)/n+z*z/4/n/n)/d; out('no solution in 2 of 120 draws: share, 95 % band',p,c-h,c+h)
    for n in (5,10,20): print(f'  {n} points, 1 in 5 hit by luck: need', next(k for k in range(n+1) if sum(comb(n,j)*.2**j*.8**(n-j) for j in range(k,n+1))<.05),'hits for less than 5 %')

def spread(pc,common,n=200):
    """sweep.py's draws again, with the four efficiency errors independent (common 0) or one error for all (common 1)"""
    import random
    from build_numbers import values
    from balance import cycle
    b=dict(values()); b['pc']=pc; g=random.Random(11); lost=0; O=[]; F=[]
    w=dict(eta_po=.03,eta_pf=.03,eta_to=.03,eta_tf=.03,dT_fpb=35,dp_jacket=25,Q_jacket=8,dp_inj_O=.02,dp_inj_F=.02,dp_inj_opb=.03,dp_inj_fpb_O=.03,dp_line_O=.01,k_face=.012,f_rec_O=.01,f_rec_F=.015,f_leak_O=.007,f_leak_F=.008,T_opb=10,T_fpb=15)
    for _ in range(n):
        z=g.gauss(0,1); q={**b,**{k:b[k]+s*(z if common and k.startswith('eta_') else g.gauss(0,1)) for k,s in w.items()}}
        r=cycle(q)
        if r['closed']: O.append(r['S']['O2']['p']/1e5); F.append(r['S']['F2']['p']/1e5)
        else: lost+=1
    O.sort(); F.sort(); t=lambda c:' / '.join('%.0f'%c[int(f*len(c))] for f in (.1,.5,.9))
    print(f'  chamber {pc:.0f} bar, {"one cause for all four efficiencies" if common else "independent efficiencies"}: {n} draws, {lost} without a solution; oxygen pump 10/50/90 % {t(O)} bar, methane pump {t(F)} bar',flush=True)

def rotor_modes(bush=False):
    head('11 DAMPED SHAFTS (whirl as x + iy, Timoshenko elements, 18 divisions, plain-ring theory for the rings)')
    import numpy as np, rotor as R
    from build_numbers import values
    w=values()
    def ring(dp,D,L,c,rho,mdot,om,xi=.1):
        V=mdot/rho/(pi*D*c); sig=(dp/(.5*rho*V*V)-1-xi)/2; lam=sig*c/L; T=L/V; a=1+xi; q=a+2*sig
        m0=a*sig**2/q**2; m1=(a*a*sig+a*(2.33+2*xi)*sig**2+3.33*a*sig**3+1.33*sig**4)/q**3; m2=(.33*a*a*(2*xi-1)*sig+a*(1+2*xi)*sig**2+2*a*sig**3+1.33*sig**4)/q**4
        S=pi*(D/2)*dp/lam; return dict(K0=S*m0,K=S*(m0-.25*m2*(om*T)**2),k=S*.25*m1*om*T,C=S*m1*T,cc=S*m2*om*T*T,M=S*m2*T*T)   # k at mean swirl 1/4
    def mats(rot,n=18):
        st,discs=rot['stations'],rot['discs']; E,G,rho=R.E_[rot['metal']]; z0,z1=st[0][0],st[-1][0]
        zs=sorted({round(z0+(z1-z0)*i/n,3) for i in range(n+1)}|{float(s[0]) for s in st}|{float(d[0]) for d in discs}|{float(s[0]) for s in rot['springs']}); N=len(zs); K,M,Y=(np.zeros((2*N,2*N)) for _ in range(3))
        for i in range(N-1):
            l=(zs[i+1]-zs[i])/1e3; mid=(zs[i]+zs[i+1])/2; s=[q for q in st if q[0]<=mid][-1]; do,di=s[1]/1e3,s[2]/1e3; A=pi/4*(do**2-di**2); I=pi/64*(do**4-di**4); ph=12*E*I/(.89*G*A*l*l); c=E*I/((1+ph)*l**3); j=slice(2*i,2*i+4)
            K[j,j]+=c*np.array([[12,6*l,-12,6*l],[6*l,(4+ph)*l*l,-6*l,(2-ph)*l*l],[-12,-6*l,12,-6*l],[6*l,(2-ph)*l*l,-6*l,(4+ph)*l*l]])
            r=rho*I/(30*l)*np.array([[36,3*l,-36,3*l],[3*l,4*l*l,-3*l,-l*l],[-36,-3*l,36,-3*l],[3*l,-l*l,-3*l,4*l*l]])
            M[j,j]+=rho*A*l/420*np.array([[156,22*l,54,-13*l],[22*l,4*l*l,13*l,-3*l*l],[54,13*l,156,-22*l],[-13*l,-3*l*l,-22*l,4*l*l]])+r; Y[j,j]+=2*r
        at=lambda z:zs.index(float(z))
        for z,kg,Ip,Id in discs: i=2*at(z); M[i,i]+=kg; M[i+1,i+1]+=Id; Y[i+1,i+1]+=Ip
        return at,K,M,Y
    def roots(rot,om,seals,cb,kxy,kb=None):
        at,K,M,Y=mats(rot); n=len(K); K=K.astype(complex); D=-1j*om*Y; 
        for z,k in rot['springs']:
            i=2*at(z)
            if z in seals: s=seals[z]; K[i,i]+=s['K']-1j*s['k']; D[i,i]+=s['C']-1j*s['cc']; M[i,i]+=s['M']
            else: K[i,i]+=(kb or k); D[i,i]+=cb
        for z,x in kxy.items(): K[2*at(z),2*at(z)]-=1j*x
        Mi=np.linalg.inv(M); l=np.linalg.eigvals(np.block([[np.zeros((n,n)),np.eye(n)],[-Mi@K,-Mi@D]]))
        return sorted((x.imag*30/pi,-2*pi*x.real/x.imag) for x in l if 50<x.imag<9000)
    Ro,Rf=R.rotors(w)
    O=ring(w.get('x_dp_ring',.6)*(w['p_O2']-w['p_O1'])*1e5,w['D_ring_O']/1e3,w['L_ring_O']/1e3,w['c_ring_O']/1e3,w['rho_O2'],w['leak_wear_O'],w['om_O'])
    F=ring(w.get('x_dp_ring',.6)/2*(w['p_F2']-w['p_F1'])*1e5,w['D_ring_F']/1e3,w['L_ring_F']/1e3,w['c_ring_F']/1e3,w['rho_F2'],w['leak_wear_F']/2,w['om_F'])
    if bush:
        # the turbopump lead's damper bush (turbopumps.py, T8): place mm, then K, C, cross at drawn and at doubled gap; rings at doubled gap take his leaks
        O2=ring(w.get('x_dp_ring',.6)*(w['p_O2']-w['p_O1'])*1e5,w['D_ring_O']/1e3,w['L_ring_O']/1e3,2*w['c_ring_O']/1e3,w['rho_O2'],(14.6 if 'x_dp_ring' in w else 18.95),w['om_O']); F2=ring(w.get('x_dp_ring',.6)/2*(w['p_F2']-w['p_F1'])*1e5,w['D_ring_F']/1e3,w['L_ring_F']/1e3,2*w['c_ring_F']/1e3,w['rho_F2'],5.64,w['om_F'])
        for n,rot,om,z,cases in (('oxygen',Ro,w['om_O'],165.,(('drawn gaps',O,(135e6,115e3,58e6)),('all gaps doubled',O2,(115e6,54e3,18e6)))),('methane',Rf,w['om_F'],136.,(('drawn gaps',F,(99e6,52e3,37e6)),('all gaps doubled',F2,(83e6,24e3,12e6))))):
            rb=dict(rot,springs=list(rot['springs'])+[(z,0.)])
            for tag,sl,(K,C,k) in cases:
                r=[]
                for b in (0,1.5,2.4,4.0):
                    kx={w['z_disc_O']:b*w['T_O']/(2*w['r_m_O']/1e3*w['h_bl_O']/1e3)} if n=='oxygen' else {w[q]:b*w['T_F']/2/(2*w['r_m_F']/1e3*w['h_bl_F']/1e3) for q in ('z_disc1_F','z_disc2_F')}
                    x=min((q for q in roots(rb,om,{**{q[0]:sl for q in rot['springs'][2:]},z:dict(K=K,C=C,k=k,cc=0,M=0)},1.5e3,kx) if 7000<q[0]<30000),key=lambda q:q[1]); r.append('%.0f %+.2f'%x)
                print(f'  {n}, damper bush, {tag}: least damped mode rpm and decrement at tip coefficient 0 / 1.5 / 2.4 / 4.0:',' | '.join(r),flush=True)
        return
    for n,rot,om,s,f in (('oxygen',Ro,w['om_O'],O,(round(w['nc1_O']),round(w['nc2_O']))),('methane',Rf,w['om_F'],F,(round(w['nc1_F']),round(w['nc2_F'])))):
        for t in f: print(f'  {n}: rotor.py critical {t}, own matrices whirl at that spin',round(min((q[0] for q in roots(rot,t*pi/30,{},0,{})),key=lambda x:abs(x-t)))); 
        print(f'  {n} ring, plain theory at the shared leak: K still {s["K0"]/1e6:.0f}, at speed {s["K"]/1e6:.0f}, cross {s["k"]/1e6:.0f} MN/m, C {s["C"]/1e3:.0f} kN s/m, M {s["M"]:.1f} kg; shared K {w["k_seal_"+n[0].upper().replace("M","F")]:.0f}',flush=True)
        for q in (1,s['K0']/1e6/w['k_seal_'+('O' if n=='oxygen' else 'F')],.5): 
            rr=dict(rot); a,b=R.rotors(w,seals=q); x=R.beam(**(a if n=='oxygen' else b))[0][1]; N=w['N_O' if n=='oxygen' else 'N_F']; print(f'    second critical at {q:.2f} of the shared stiffness {x:.0f} rpm, {100*(x/N-1):.0f} % over running speed',flush=True)
        zs=[q[0] for q in rot['springs'][2:]]
        def kx(b): return {w['z_disc_O']:b*w['T_O']/(2*w['r_m_O']/1e3*w['h_bl_O']/1e3)} if n=='oxygen' else {w[z]:b*w['T_F']/2/(2*w['r_m_F']/1e3*w['h_bl_F']/1e3) for z in ('z_disc1_F','z_disc2_F')}
        first=lambda c,b,kb=None:min((q for q in roots(rot,om,{z:s for z in zs},c,kx(b),kb) if 7000<q[0]<30000),key=lambda q:q[1])
        print('    tip force coefficient 1 is',{z:round(x/1e6,2) for z,x in kx(1).items()},'MN/m')
        for b in (0,1.5,2.4,4.0):
            r=[first(c,b) for c in (0,1e4,2e4,4e4)]; print(f'    coefficient {b}: first mode {r[0][0]:.0f} rpm, log decrement at bearing damping 0/10/20/40 kN s/m:',' '.join('%+.2f'%q[1] for q in r),flush=True)
        for kb in (30e6,150e6): print(f'    both ball supports {kb/1e6:.0f} MN/m, coefficient 2.4, 20 kN s/m: %.0f rpm %+.2f'%first(2e4,2.4,kb),flush=True)

def jacket():
    head('12 GRID of the coolant march')
    from build_numbers import compute
    import cooling as K
    R,w,o=compute(); m,cy,ch,ct=(o[k] for k in ('m','cycle','chamber','contour')); S=cy['S']; res=[]
    for k in (.5,1,2):
        p=ct['pts']; c=dict(ct); c['pts']=p[::2] if k==.5 else p if k==1 else [p[0]]+[q for a,b in zip(p,p[1:]) for q in ((a[0]+(b[0]-a[0])/2,a[1]+(b[1]-a[1])/2),b)]
        p0=S['F2']['p']/(1+m['dp_line_F']); q=K.march(m,c,cy['m_ff'],p0-m['dp_ring']*1e5*.5,S['F2']['h'],ch['Haw'],ch['H8'],ch['cpw'],ch['c']['T'],ch['gam_s']); hot=[x for x in q if x['z']>ct['zj']]
        res.append((q[-1]['Q'],p0/1e5+.5*m['dp_ring']-q[-1]['p'],max(x['Twg'] for x in hot))); print('  ',len(q),'steps: heat MW, pressure loss bar, hottest wall K',['%.3f'%x for x in res[-1]],flush=True)
    for i,n in ((1,'pressure loss'),(2,'hottest wall')):
        a,b,c=(r[i] for r in res); p=log(abs((b-a)/(c-b)))/log(2); print(f'  {n}: order {p:.2f}, grid band {125*abs((c-b)/c)/(2**p-1):.2f} %')

if __name__=='__main__':
    a=sys.argv[1:]
    if not a:
        print('Calculated, never built.'); walls(); cavitation(); counts(); ring_growth(); wheel(); heat_times(); wet(); piston(); cost(element()); luck()
    if 'rotor' in a: rotor_modes()
    if 'bush' in a: rotor_modes(True)
    if 'jacket' in a: jacket()
    if a[0:1]==['spread']: spread(float(a[1]),int(a[2]))
