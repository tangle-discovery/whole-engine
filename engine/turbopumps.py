"""Sums behind TURBOPUMPS.md: both turbopumps, part by part. Reads the shared table, writes nothing.
  python3 turbopumps.py            all sections
  python3 turbopumps.py T3 T7      only those
Screening formulas for a desk: they size the solids and say what a field solution must confirm. Calculated, never built."""
import math, sys, random
import numpy as np
if not hasattr(np,'trapezoid'): np.trapezoid=np.trapz  # numpy before 2.0
from build_numbers import values, As
import thermo as T
import rotor as Ro
v=values(); pi=math.pi; BAR=1e5
only=[a for a in sys.argv[1:] if a[0]=='T']
def head(k,t):
    global on; on=(not only) or k in only
    if on: print(f'\n== {k} {t}')
def say(*a):
    if on: print('  ',*a)
A=lambda d:pi/4*(d/1e3)**2                                                 # circle area, m2, from mm
K500=dict(E=179e9,nu=.32,rho=8440.,a_cold=(v['sh_K500']/100)/(293-90),a_hot=14.7e-6,k_cold=13.,k_hot=22.)
IN718=dict(E=200e9,nu=.29,rho=8190.,a_cold=(v['sh_718']/100)/(293-112),a_hot=14.4e-6,k_cold=7.5,k_hot=19.)
mu={'O':1.6e-4,'F':1.0e-4}                                                 # Pa s, liquid at pump conditions; assumed, NIST class values
# ------------------------------------------------------------------ pumps
def inducer(s,Q,rho,u,D,nu,n,psi,NPSP,Lax,phi):
    c=phi*u; ti=t_=4.; r=D/2e3; out={}
    for name,rr in (('tip',1.),('rms',math.sqrt((1+nu*nu)/2)),('hub',nu*1.0001)):
        fl=math.degrees(math.atan(phi/rr)); out[name]=fl
    fl=out['tip']; be=fl/(1-.425); inc=be-fl; wedge=be-math.degrees(math.atan(1.10*phi))
    lead=2*pi*r*math.tan(math.radians(be)); chord=Lax/1e3/math.sin(math.radians(be)); pitch=2*pi*r/n; wrap=Lax/1e3/lead*360
    cut=psi*u*u/.80/(u*math.sqrt((1+nu*nu)/2)); say(f'{s}: axial speed {c:.1f} m/s, tip speed {u:.1f} m/s; flow angle tip {fl:.2f}, rms {out["rms"]:.2f}, hub {out["hub"]:.1f} deg')
    say(f'   tip blade angle {be:.2f} deg (incidence over blade angle 0.425), incidence {inc:.2f}, room for the wedge {wedge:.2f} deg; lead {lead*1e3:.1f} mm; chord {chord*1e3:.0f}, pitch {pitch*1e3:.0f} mm, solidity {chord/pitch:.2f}; wrap {wrap:.0f} deg over {Lax:.0f} mm')
    rrms=r*math.sqrt((1+nu*nu)/2); urm=u*rrms/r; b2=math.degrees(math.atan(1.12*c/(urm-cut)))
    b1=math.degrees(math.atan(lead/(2*pi*rrms)))
    say(f'   head {psi*u*u/1e3:.2f} kJ/kg, rise {rho*psi*u*u/1e5:.1f} bar; swirl behind it at the rms radius {cut:.1f} m/s; blade there turns from {b1:.1f} to {b2:.1f}+ deg; swirl at the hub by free vortex {cut*rrms/(r*nu):.0f} m/s against hub speed {u*nu:.0f}')
    dz=2*pi*r/n*math.sin(math.radians(be)); say(f'   least axial gap to the impeller, one blade gap (SP-8052 eq. 76): {dz*1e3:.1f} mm')
    sig=(NPSP*1e5+.5*rho*c*c)/(.5*rho*(u*u+c*c)); K=(NPSP*1e5-.5*rho*c*c)/(.5*rho*(u*u+c*c)); phiopt=math.sqrt(K/(2*(1+K))); say(f'   blade cavitation number {K:.4f}; Brumfield best flow coefficient at that number {phiopt:.3f}, ours {phi}')
    clr=.45; say(f'   tip gap 0.45 mm covers {2*pi*r*clr/1e3/(pi*r*r*(1-nu*nu))*100:.2f} % of the flow area (limit 3 %, good 1 to 1.5 %)')
    ax=psi*u*u*rho*pi*r*r*(1-nu*nu)*.8; say(f'   blade axial load about {ax/1e3:.0f} kN, side load rule 30 % of it: {.3*ax/1e3:.0f} kN'); return dict(cut=cut,rrms=rrms,urm=urm,be=be)
def impeller(s,gH,etah,u2,D2,b2,Z,phi2,k_b,r1m,cu1,u1):
    """whole head including the inducer appears as swirl at the exit; eta_h hydraulic"""
    cu2=(gH/etah)/u2; cm2=phi2*u2; slip=lambda b:math.sqrt(math.sin(b))/Z**.7
    lo,hi=math.radians(10),math.radians(80)
    for _ in range(60):
        b=(lo+hi)/2; f=1-phi2/math.tan(b)-slip(b)-cu2/u2
        if f<0: lo=b
        else: hi=b
    b=math.degrees(b); w2=math.hypot(u2-cu2,cm2); c2=math.hypot(cu2,cm2); say(f'{s}: exit swirl {cu2:.1f}, meridional {cm2:.1f}, absolute {c2:.1f} m/s at {math.degrees(math.atan(cm2/cu2)):.1f} deg; relative {w2:.1f} m/s; blade angle {b:.1f} deg from the tangent with slip {slip(math.radians(b))*u2:.1f} m/s (Wiesner, {Z} blades at the rim)')
    return cu2,cm2,c2,w2,b
# ------------------------------------------------------------------ T1
head('T1','inducers')
Lo=v['z_ind_O_TE']-v['z_ind_O_LE']; Lf=v['z_ind_F_TE']-v['z_ind_F_LE']
io=inducer('oxygen',v['Q_O'],v['rho_O1'],v['u_ind_O'],v['D_ind_O'],v['nu_ind_O'],3,v['psi_ind_O'],v['NPSP_O'],Lo,v['phi_ind_O'])
fi=inducer('methane',v['Q_F'],v['rho_F1'],v['u_ind_F'],v['D_ind_F'],v['nu_ind_F'],3,v['psi_ind_F'],v['NPSP_F'],Lf,v['phi_ind_F'])
for s,O,rec,leak,N in (('oxygen','O',v['f_rec_O'],v['leak_wear_O'],v['N_O']),('methane','F',v['f_rec_F'],v['leak_wear_F'],v['N_F'])):
    say(f'{s}: rotating cavitation at 1.1 to 1.25 times speed means {N*1.1/60:.0f} to {N*1.25/60:.0f} Hz on the casing, {N*.1/60:.0f} to {N*.25/60:.0f} Hz on the blades')
# ------------------------------------------------------------------ T2
head('T2','impellers and diffusers')
Z=12; eh=.87
r1=math.sqrt((v['D_ind_O']**2+v['d_shaft_O']**2)/2)/2e3; cuo=io['cut']*io['rrms']/r1; u1=r1*v['om_O']
cu2,cm2,c2,w2,bO=impeller('oxygen',v['gH_O']*1e3,eh,v['u2_O'],v['D2_O'],v['b2_O'],Z,.14,.9,r1,cuo,u1)
cm1=v['m_pump_O']*(1+v['f_rec_O'])/v['rho_O1']/(pi/4*(v['D_ind_O']**2-v['d_shaft_O']**2)*1e-6)/.9; w1=math.hypot(u1-cuo,cm1)
say(f'   eye: rms radius {r1*1e3:.1f} mm, blade speed {u1:.0f}, swirl {cuo:.0f}, axial {cm1:.0f}, relative {w1:.0f} m/s at {math.degrees(math.atan(cm1/(u1-cuo))):.1f} deg; w2/w1 {w2/w1:.2f}')
ph=v['p_ind_O']*1e5+v['rho_O2']*(.5*(v['u2_O']**2-u1**2)+.5*(w1**2-w2**2))*.93-.5*v['rho_O1']*(cm1**2+cuo**2)
say(f'   static pressure at the rim from the velocity triangles {ph/1e5:.0f} bar (table: {v["p_rim_O"]:.0f}); share of the rise {(ph/1e5-v["p_ind_O"])/(v["p_O2"]-v["p_ind_O"]):.2f} against R_imp {v["R_imp"]}')
Rcalc_O=(ph/1e5-v['p_ind_O'])/(v['p_O2']-v['p_ind_O'])
p_side=ph/1e5; To=v['T_O']; zb=12; F=To/((v['D2_O']/2e3+r1)/2)/zb; Lb=(v['D2_O']/2e3-r1)/math.sin(math.radians(bO)); say(f'   blade load: tangential {F/1e3:.1f} kN per blade over a length of {Lb*1e3:.0f} mm; mean pressure difference {F/math.sin(math.radians(90-bO))/(Lb*.5*(v["b2_O"]+28)/1e3)/1e5:.0f} bar')
u2F=v['u2_F']; r1F=math.sqrt((v['D_ind_F']**2+v['d_shaft_F']**2)/2)/2e3; 
fu2,fm2,fc2,fw2,bF=impeller('methane, one stage',v['gH_F']*1e3/2,eh,u2F,v['D2_F'],v['b2_F'],Z,.13,.9,r1F,0,r1F*v['om_F'])
rhoF=(v['rho_F1']+v['rho_F2'])/2
say(f'   first stage exit width at mean density: {1e3*v["m_pump_F"]*(1+v["f_rec_F"])/(rhoF*pi*v["D2_F"]/1e3*.9*.13*u2F):.2f} mm; second {v["b2_F"]:.2f} mm')
for s,D2,c_u,c_m,c_,rho,n,b2,p2,m,a in (('oxygen',v['D2_O'],cu2,cm2,c2,v['rho_O2'],v['n_dif_O'],v['b2_O'],v['p_O2'],v['m_pump_O'],1200.),('methane second',v['D2_F'],fu2,fm2,fc2,v['rho_F2'],v['n_dif_F'],v['b2_F'],v['p_F2'],v['m_pump_F'],1500.)):
    r3=1.06*D2/2e3; cu3=c_u*D2/2e3/r3; b3=b2*1.0; A_eff=2*pi*r3*b3/1e3; cm3=m/rho/A_eff; al=math.degrees(math.atan(cm3/cu3)); W=m/rho/n/(math.hypot(cu3,cm3)*.92)/(b3/1e3)
    say(f'{s} diffuser: vane nose at {2e3*r3:.1f} mm, flow {math.hypot(cu3,cm3):.0f} m/s at {al:.1f} deg, throat {W*1e3:.2f} mm wide by {b3:.2f} mm, {n:.0f} passages; Mach {math.hypot(cu3,cm3)/a:.2f}; dynamic pressure {.5*rho*(cu3**2+cm3**2)/1e5:.0f} bar')
    r4=1.32*D2/2e3; Lp=(r4-r3)/math.sin(math.radians(al+6)); AR=1.9; say(f'   vanes to {2e3*r4:.0f} mm, passage about {Lp*1e3:.0f} mm long, area ratio {AR} opens at {2*math.degrees(math.atan((W*(AR-1)/2)/Lp)):.1f} deg full angle; speed out {math.hypot(cu3,cm3)/AR:.0f} m/s; volute throat speed 45/55')
    Zb=6; say('   pressure pattern round the diffuser, blades 6k against vanes n*m: '+', '.join(f'{6*k}/{int(n)*q}: {abs(6*k-q*int(n))}' for k in (1,2,3,4) for q in (1,2) if abs(6*k-q*int(n))<4))
    say(f'   blade passing {6*v["N_O" if s=="oxygen" else "N_F"]/60:.0f} and {12*v["N_O" if s=="oxygen" else "N_F"]/60:.0f} Hz; vane passing seen by the impeller {n*v["N_O" if s=="oxygen" else "N_F"]/60:.0f} Hz')
# ------------------------------------------------------------------ T3 axial balance
def axial(s,R=None,ks=None,rx=.5,dseal=None,pbr=0.,**o):
    """all axial forces on one rotor in N, + toward the turbine (+Z). rx: share of the turbine pressure drop taken by the rotor rows.
    dseal: diameter of the hot shaft seal; pbr: bearing room pressure, bar, on the annulus between piston drain seal and hot seal"""
    w=dict(v); w.update(o); R=w['R_imp'] if R is None else R; ks=w['k_sw'] if ks is None else ks
    def ring(p_rim,rho,om,rr,ri,ro,n=40):                                  # integral of p over a ring, p falls inward with swirl
        f=0.
        for i in range(n):
            r=ri+(ro-ri)*(i+.5)/n; f+=(p_rim*BAR-.5*rho*(ks*om)**2*(rr*rr-r*r))*2*pi*r*(ro-ri)/n
        return f
    if s=='O':
        pr=w['p_ind_O']+R*(w['p_O2']-w['p_ind_O']); m=w['m_pump_O']*(1+w['f_rec_O']); ds=dseal or w.get('d_hs_O',w['d_shaft_O']+6)
        up=dict(eye=w['p_O1']*BAR*A(w['D_ind_O'])+w['p_ind_O']*BAR*(A(w['D_ring_O'])-A(w['D_ind_O'])),shroud=ring(pr,w['rho_O2'],w['om_O'],w['D2_O']/2e3,w['D_ring_O']/2e3,w['D_bp_O']/2e3),stream=m*w['phi_ind_O']*w['u_ind_O'])
        dp=(w['p_O5']-w['p_O6'])*BAR; dn=dict(blades=rx*dp*2*pi*w['r_m_O']*w['h_bl_O']*1e-6,rim=rx*dp*(A(2*w['r_hub_t_O'])-A(w['D_dome_O'])),shaft=w['p_O6']*BAR*A(ds),drain=w['p_ind_O']*BAR*(A(w['D_bpi_O'])-A(ds)))
        a=A(w['D_bp_O'])-A(w['D_bpi_O']); pd=w['p_ind_O']; pl=ring(pr,w['rho_O2'],w['om_O'],w['D2_O']/2e3,w['D_bp_O']/2e3-1e-6,w['D_bp_O']/2e3)/(2*pi*w['D_bp_O']/2e3*1e-6)/BAR
    else:
        pi_,pm=w['p_ind_F'],w['p_mid_F']; r1=(w['rho_F1']+w['rho_F2'])/2; pr1=pi_+R*(pm-pi_); pr2=pm+R*(w['p_F2']-pm); ds=dseal or w.get('d_hs_F',w['d_shaft_F']+6); om=w['om_F']; r2=w['D2_F']/2e3
        up=dict(eye=w['p_F1']*BAR*A(w['D_ind_F'])+pi_*BAR*(A(w['D_ring_F'])-A(w['D_ind_F'])),stream=w['m_pump_F']*(1+w['f_rec_F'])*w['phi_ind_F']*w['u_ind_F'],
          first=ring(pr1,r1,om,r2,w['D_ring_F']/2e3,r2)-ring(pr1,r1,om,r2,w['D_b1_F']/2e3,r2)-pi_*BAR*(A(w['D_b1_F'])-A(w['d_shaft_F']+6)),
          second=pm*BAR*(A(w['D_ring_F'])-A(w['d_shaft_F']+6))+ring(pr2,r1,om,r2,w['D_ring_F']/2e3,w['D_bp_F']/2e3))
        dp=(w['p_F7']-w['p_F8'])*BAR; dn=dict(turbine=rx*dp*(2*pi*w['r_m_F']*w['h_bl_F']*1e-6+A(2*w['r_hub_t_F'])-A(w['D_dome_F'])+A(1.5*w['r_hub_t_F'])),shaft=w['p_F8']*BAR*A(ds),drain=pm*BAR*(A(w['D_bpi_F'])-A(ds)))
        a=A(w['D_bp_F'])-A(w['D_bpi_F']); pd=pm; pl=ring(pr2,r1,om,r2,w['D_bp_F']/2e3-1e-6,w['D_bp_F']/2e3)/(2*pi*w['D_bp_F']/2e3*1e-6)/BAR
    need=sum(up.values())-sum(dn.values()); return dict(up=up,dn=dn,need=need,a=a,pd=pd,pl=pl,x=(need/a/BAR-pd)/(pl-pd),cap=(pl-pd)*BAR*a)
def piston(s,x,g1,D1,D2,cap,rho,pl,pd):
    """two gaps in series, their sum fixed by the shim: x = a^2/(1+a^2), a = g1 D1/(g2 D2)"""
    a=math.sqrt(x/(1-x)); g2=g1*D1/(D2*a); G=g1+g2; X=lambda g:(lambda q:q*q/(1+q*q))(g*D1/((G-g)*D2)); d=1e-4; k=cap*(X(g1+d)-X(g1-d))/(2*d*1e-3); lk=.6*pi*D1*g1*1e-6*math.sqrt(2*rho*(pl-pd)*(1-x)*BAR); return g2,G,X,k,lk
head('T3','axial forces and the balance piston')
rng=random.Random(7)
for s,mr,rho,D1,D2,g1,Rc,sh in (('O',None,v['rho_O2'],v['D_bp_O'],v['D_bpi_O'],v['g_bp_O'],Rcalc_O,84.),('F',None,v['rho_F2'],v['D_bp_F'],v['D_bpi_F'],v['g_bp_F'],.70,70.)):
    q=axial(s); say({'O':'oxygen','F':'methane'}[s]+' rotor, kN: away from inlet '+', '.join(f'{k} {f/1e3:.0f}' for k,f in q['up'].items())+f" = {sum(q['up'].values())/1e3:.0f}; toward inlet "+', '.join(f'{k} {f/1e3:.0f}' for k,f in q['dn'].items())+f" = {sum(q['dn'].values())/1e3:.0f}; piston must push {q['need']/1e3:.0f}")
    say(f"   chamber {q['need']/q['a']/BAR:.0f} bar between {q['pd']:.0f} and {q['pl']:.0f}: x = {q['x']:.3f} (table {v['x_bp_'+s]}); force range {q['cap']/1e3:.0f} kN; spare up {(1-q['x'])/q['x']*100:.0f} %, down 100 % of the part above drain")
    g2,G,X,k,lk=piston(s,q['x'],g1,D1,D2,q['cap'],rho,q['pl'],q['pd']); say(f'   gaps {g1:.3f} and {g2:.3f} mm, sum {G:.3f} mm; stiffness {k/1e6:.0f} MN/m; leak {lk:.2f} kg/s; force at g1 = 0.03 mm: x {X(.03):.2f}, at g2 = 0.03 mm: x {X(G-.03):.2f}')
    M=(v['kg_ind_O']+v['kg_imp_O']+v['kg_disc_O']+14.) if s=='O' else (v['kg_ind_F']+2*v['kg_imp_F']+2*v['kg_disc_F']+9.); fa=math.sqrt(k/M)/2/pi; N=v['N_'+s]/60; say(f'   rotor about {M:.0f} kg: axial mode {fa:.0f} Hz against shaft speed {N:.0f} Hz')
    # chamber as a spring of liquid: time constant against the motion
    a_=859. if s=='O' else 1463.; Vc=q['a']*3e-3; say(f'   chamber 3 mm deep: volume {Vc*1e6:.0f} cm3; pumping stiffness of the shut chamber {rho*a_**2*q["a"]**2/Vc/1e6:.0f} MN/m')
    q2=axial(s,R=Rc,dseal=sh); say(f"   with R {Rc:.2f} and the true seal circle {sh:.0f} mm: x = {q2['x']:.3f}")
    xs=[]
    for _ in range(600 if on else 0):
        t=axial(s,R=rng.triangular(.62,.80,.70),ks=rng.triangular(.35,.60,.48),rx=rng.triangular(.40,.60,.50),dseal=sh); xs.append(t['x'])
    xs.sort(); xs=xs or [0.]*600; say(f'   600 draws (static share .62 to .80, swirl .35 to .60, rotor share of the turbine drop .40 to .60): x 5 % {xs[30]:.2f}, middle {xs[300]:.2f}, 95 % {xs[570]:.2f}; outside 0.1 to 0.9: {sum(not .1<x<.9 for x in xs)/6:.1f} %')
    for nm,kw in (('static share + 0.05',dict(R=v['R_imp']+.05)),('swirl 0.4',dict(ks=.4)),('swirl 0.6',dict(ks=.6)),('rotor takes 0.4 of the drop',dict(rx=.4)),('wear ring 1 mm wider',{'D_ring_'+s:v['D_ring_'+s]+1})): say(f"      {nm}: x {axial(s,**kw)['x']-q['x']:+.3f}")
    # single gap alternative: radial land at the rim, only the inner gap moves
    cr=.10; X1=lambda g2:1/(1+(.75*g2*D2/(cr*D1))**2) ; gg=cr*D1/(.75*D2)*math.sqrt((1-q['x'])/q['x']); kk=q['cap']*(X1(gg-1e-4)-X1(gg+1e-4))/2e-4/1e-3; say(f'   alternative, rim land radial and fixed at 0.10 mm, inner gap alone moves: inner gap {gg:.3f} mm, stiffness {kk/1e6:.0f} MN/m')
# ------------------------------------------------------------------ T4 turbine stages
def tri(u,phi,psi,R):
    """repeating stage, angles from the axis in degrees; swirl positive with rotation"""
    cx=phi*u; w3=psi*u/2+R*u; cu2=psi*u-(w3-u)                               # wu3 = w3 magnitude (against rotation), cu3 = u - w3
    cu3=u-w3; cu2=psi*u+cu3; d=lambda y:math.degrees(math.atan(y/cx)); return dict(cx=cx,cu2=cu2,cu3=cu3,a2=d(cu2),b2=d(cu2-u),b3=d(w3),a3=d(cu3),c2=math.hypot(cx,cu2),w2=math.hypot(cx,cu2-u),w3=math.hypot(cx,w3),c3=math.hypot(cx,cu3))
def section(cx,b_in,b_out,tmax,te,n=240):
    """one blade section as a polygon: camber from the inlet to the exit angle (deg, exit negative side), axial chord cx mm, thickness tmax mm at 35 % of the camber line, trailing edge te mm"""
    xs=[]; y=0.; L=[0.]; P=[(0.,0.)]; TH=[]
    for i in range(n+1):
        s=i/n; a=b_in+(b_out-b_in)*(1-(1-s)**1.6); TH.append(math.radians(a))
        if i: P.append((P[-1][0]+math.cos((TH[-1]+TH[-2])/2),P[-1][1]+math.sin((TH[-1]+TH[-2])/2)))
    k=cx/P[-1][0]; P=[(a*k,b*k) for a,b in P]; up=[]; lo=[]
    for i,(x,y) in enumerate(P):
        s=i/n; t=(2.9690*math.sqrt(s)-1.2600*s-3.5160*s*s+2.8430*s**3-1.0150*s**4)*tmax/2*1.0; t=max(t*(1-s*.0),0)+te/2*s; q=TH[i]; up.append((x-t*math.sin(q),y+t*math.cos(q))); lo.append((x+t*math.sin(q),y-t*math.cos(q)))
    p=up+lo[::-1]; a=cxg=cyg=Ixx=Iyy=Ixy=0.
    for (x0,y0),(x1,y1) in zip(p,p[1:]+p[:1]):
        c=x0*y1-x1*y0; a+=c/2; cxg+=(x0+x1)*c/6; cyg+=(y0+y1)*c/6; Ixx+=(y0*y0+y0*y1+y1*y1)*c/12; Iyy+=(x0*x0+x0*x1+x1*x1)*c/12; Ixy+=(x0*y1+2*x0*y0+2*x1*y1+x1*y0)*c/24
    cxg/=a; cyg/=a; Ixx-=a*cyg**2; Iyy-=a*cxg**2; Ixy-=a*cxg*cyg; s=1 if a>0 else -1; a,Ixx,Iyy,Ixy=a*s,Ixx*s,Iyy*s,Ixy*s
    m=(Ixx+Iyy)/2; d=math.hypot((Ixx-Iyy)/2,Ixy); return dict(poly=[(x-cxg,y-cyg) for x,y in p],A=a,Ixx=Ixx,Iyy=Iyy,Ixy=Ixy,Imin=m-d,Imax=m+d,chord=math.hypot(P[-1][0],P[-1][1]),tmax=tmax)
def bend(S,Fa,Ft,h,share=.5):
    """peak tension and compression at the root, MPa, for forces along x (axial) and y (tangential) in N spread over h mm. share .5 free tip, 1/3 guided tip"""
    Mx=Ft*h*share; My=Fa*h*share; D=S['Ixx']*S['Iyy']-S['Ixy']**2               # Mx bends in y, My in x
    q=[((My*S['Ixx']-Mx*S['Ixy'])*x+(Mx*S['Iyy']-My*S['Ixy'])*y)/D for x,y in S['poly']]; return max(q),min(q)
def zw(s,cx,ain,aout): return 2*s/cx*math.cos(math.radians(aout))**2*(math.tan(math.radians(ain))+math.tan(math.radians(aout)))
def stage(tag,u,phi,psi,R,rm,h,n_b,n_v,Tq,dp_rot,zwb,zwv,tfrac,rho_m,E,kpull,N,pr=True):
    t=tri(u,phi,psi,R); s=2*pi*rm/n_b; cx=zw(s,1,t['b2'],t['b3'])/zwb; S=section(cx,t['b2'],-t['b3'],tfrac*cx,max(.03*s*math.cos(math.radians(t['b3'])),.5)); Ft=Tq/(rm/1e3)/n_b; Fa=dp_rot*2*pi*rm*h*1e-6/n_b
    hi,lo=bend(S,Fa,Ft,h); hg,_=bend(S,Fa,Ft,h,1/3); ome=N*pi/30; pull=rho_m*ome**2*pi*((rm+h/2)**2-(rm-h/2)**2)*1e-6/(2*pi)/1e6*kpull
    f1=3.516/2/pi*math.sqrt(E*S['Imin']*1e-12/(rho_m*S['A']*1e-6*(h/1e3)**4)); f1*=.80                                    # root flexibility knocks a stubby blade down by about a fifth
    f1s=math.sqrt(f1**2+1.6*(N/60)**2); q=.5*rho_m; r=dict(t=t,s=s,cx=cx,S=S,Ft=Ft,Fa=Fa,hi=hi,lo=lo,hg=hg,pull=pull,f1=f1s,throat=s*math.cos(math.radians(t['b3'])))
    if pr: say(f"{tag}: {n_b} blades, pitch {s:.1f} mm, axial chord {cx:.1f}, true chord {S['chord']:.1f}, thickness {S['tmax']:.1f} mm, area {S['A']:.0f} mm2, least inertia {S['Imin']:.0f} mm4; force {Ft/1e3:.2f} kN round, {Fa/1e3:.2f} kN down; root bending free tip {hi:.0f} / {lo:.0f} MPa, guided tip {hg:.0f}; pull {pull:.0f} MPa; first bending {f1s:.0f} Hz")
    return r
head('T4','turbine stages')
uO=v['uC0_O']*v['C0_O']; tO=tri(uO,v['phi_t_O'],v['psi_t_O'],.5); say(f"oxygen-rich stage: blade speed {uO:.1f}, axial {tO['cx']:.1f} m/s; vane exit {tO['a2']:.1f} deg, {tO['c2']:.0f} m/s; blade inlet {tO['b2']:.1f}, exit {tO['b3']:.1f} deg, relative {tO['w3']:.0f} m/s; exhaust swirl {tO['cu3']:.0f} m/s; Mach {tO['c2']/v['a_O5']:.2f}")
KE=.5*tO['c3']**2/(st:=.5*v['C0_O']**2); say(f"   exhaust kinetic energy {.5*tO['c3']**2/1e3:.1f} kJ/kg, {KE*100:.1f} % of the ideal drop")
n_v,n_b=int(v['n_v_O']),int(v['n_b_O']); sv=2*pi*v['r_m_O']/n_v; say(f"   vanes {n_v}: pitch {sv:.1f} mm, axial chord at Zweifel 0.80 {zw(sv,1,0,tO['a2'])/.80:.1f} mm, throat {sv*math.cos(math.radians(tO['a2'])):.2f} mm")
dpO=.5*(v['p_O5']-v['p_O6'])*BAR
for nb in (43,37,31,29,23): stage('   oxygen',uO,v['phi_t_O'],v['psi_t_O'],.5,v['r_m_O'],v['h_bl_O'],nb,n_v,v['T_O'],dpO,.85,.8,.20,8440.,170e9,1.,v['N_O'])
say('   the same, thicker section and higher solidity (Zweifel 0.70, thickness 0.24 of axial chord)')
for nb in (43,37,31,29): stage('   oxygen',uO,v['phi_t_O'],v['psi_t_O'],.5,v['r_m_O'],v['h_bl_O'],nb,n_v,v['T_O'],dpO,.70,.8,.24,8440.,170e9,1.,v['N_O'])
uF=v['uC0_F']*v['C0_F']; tF=tri(uF,v['phi_t_F'],v['psi_t_F'],.5); say(f"methane-rich stage, each of two: blade speed {uF:.1f}, axial {tF['cx']:.1f} m/s; vane exit {tF['a2']:.1f} deg, {tF['c2']:.0f} m/s; blade exit {tF['b3']:.1f} deg; Mach {tF['c2']/v['a_F7']:.2f}")
pm=math.sqrt(v['p_F7']*v['p_F8']); h1=v['h_bl_F']*(v['rho_F8']/v['rho_F7'])**.5; say(f'   pressure between the stages {pm:.0f} bar; first blade height {h1:.1f} mm at density {math.sqrt(v["rho_F7"]*v["rho_F8"]):.0f} kg/m3')
for nb in (47,53,61): stage('   first methane',uF,v['phi_t_F'],v['psi_t_F'],.5,v['r_m_F'],h1,nb,31,v['T_F']/2,.5*(v['p_F7']-pm)*BAR,.85,.8,.20,8190.,170e9,1.,v['N_F'])
for nb in (53,47,43): stage('   second methane',uF,v['phi_t_F'],v['psi_t_F'],.5,v['r_m_F'],v['h_bl_F'],nb,37,v['T_F']/2,.5*(pm-v['p_F8'])*BAR,.85,.8,.20,8190.,170e9,1.,v['N_F'])
def shapes(V,B,rpm,up=4):
    return ', '.join(f'{k}x{V}: {min(abs(k*V-m*B) for m in range(0,3*V))} diam. at {k*V*rpm/6e4:.1f} kHz' for k in range(1,up+1))
for V,B in ((31,43),(31,29),(37,29),(41,29),(43,31),(37,31)): say(f'   oxygen {V} vanes, {B} blades: '+shapes(V,B,v['N_O']))
for V,B in ((31,47),(37,53),(37,47)): say(f'   methane {V} vanes, {B} blades: '+shapes(V,B,v['N_F']))
say('blade counts chosen, blade leaned so that its own pull bends it back')
for nm,u_,ph,ps,rm_,h_,nb,Tq,dp_,rho_m,N,lean in (('oxygen',uO,v['phi_t_O'],v['psi_t_O'],v['r_m_O'],v['h_bl_O'],29,v['T_O'],dpO,8440.,v['N_O'],1.5),('methane first',uF,v['phi_t_F'],v['psi_t_F'],v['r_m_F'],h1,31,v['T_F']/2,.5*(v['p_F7']-pm)*BAR,8250.,v['N_F'],.6),('methane second',uF,v['phi_t_F'],v['psi_t_F'],v['r_m_F'],v['h_bl_F'],29,v['T_F']/2,.5*(pm-v['p_F8'])*BAR,8250.,v['N_F'],.6)):
    b=stage('',u_,ph,ps,.5,rm_,h_,nb,37,Tq,dp_,.70,.8,.24,rho_m,170e9,1.,N,False); Fc=rho_m*b['S']['A']*1e-6*h_/1e3*(N*pi/30)**2*rm_/1e3; M=math.hypot(b['Ft'],b['Fa'])*h_/2e3; rel=Fc*lean/1e3/M; say(f"{nm}: {nb} blades, pull {Fc/1e3:.1f} kN, gas moment {M:.0f} N m, a lean that puts the middle of mass {lean} mm off the root takes {rel*100:.0f} % away: root {b['hi']*(1-rel)+b['pull']:.0f} MPa with the pull, against {b['hi']+b['pull']:.0f} upright")
# ------------------------------------------------------------------ T5 wheels and impellers
def disc(prof,rho,E,nu,om,p_rim,al=0.,Tr=None,p_bore=0.,n=600):
    """thin rotating disc of thickness t(r): prof = [(r mm, t mm)], radial pull p_rim (Pa) at the rim, temperature Tr(r). Finite volume on u; returns r, radial, hoop (MPa)"""
    r0,r1=prof[0][0]/1e3,prof[-1][0]/1e3; r=np.linspace(r0,r1,n+1); t=np.interp(r*1e3,[a for a,_ in prof],[b for _,b in prof])/1e3; h=r[1]-r[0]; C=E/(1-nu*nu); th=np.array([al*(Tr(x)-Tr(r1)) if Tr else 0. for x in r])
    M=np.zeros((n+1,n+1)); b=np.zeros(n+1); rm=(r[1:]+r[:-1])/2; tm=(t[1:]+t[:-1])/2; tth=(th[1:]+th[:-1])/2
    for i in range(n+1):                                                      # d(r t sr)/dr - t sh + rho w2 r2 t = 0, over the cell round node i
        w=0.
        if i<n:
            q=rm[i]*tm[i]*C; M[i,i+1]+=q*(1/h+nu/(2*rm[i])); M[i,i]+=q*(-1/h+nu/(2*rm[i])); b[i]+=q*(1+nu)*tth[i]; w+=h/2
        else: b[i]-=r[i]*t[i]*p_rim
        if i>0:
            q=rm[i-1]*tm[i-1]*C; M[i,i]-=q*(1/h+nu/(2*rm[i-1])); M[i,i-1]-=q*(-1/h+nu/(2*rm[i-1])); b[i]-=q*(1+nu)*tth[i-1]; w+=h/2
        else: b[i]-=r[i]*t[i]*p_bore
        lo=i-1 if i>0 else i; hi=i+1 if i<n else i; d=r[hi]-r[lo]
        M[i,i]-=w*t[i]*C/r[i]; M[i,hi]-=w*t[i]*C*nu/d; M[i,lo]+=w*t[i]*C*nu/d; b[i]-=w*t[i]*C*(1+nu)*th[i]; b[i]-=w*t[i]*rho*om**2*r[i]**2
    u=np.linalg.solve(M,b); du=np.gradient(u,r); sr=C*(du+nu*u/r-(1+nu)*th)/1e6; sh=C*(u/r+nu*du-(1+nu)*th)/1e6; m=np.trapezoid(2*pi*r*t*rho,r); av=np.trapezoid(sh*t,r)/np.trapezoid(t,r); return dict(r=r*1e3,sr=sr,sh=sh,u=u*1e3+0*r,mass=m,avg=av)
def at(D,x,k): return float(np.interp(x,D['r'],D[k]))
head('T5','turbine wheels and impellers')
d0=disc([(1e-3,10),(100,10)],8000.,2e11,.3,2000.,0.); say(f"solver check, solid flat disc: middle {d0['sh'][3]:.1f} MPa, closed form {(3.3/8)*8000*200**2/1e6:.1f}")
d0=disc([(20,10),(100,10)],8000.,2e11,.3,2000.,0.); say(f"solver check, flat disc with a bore: {d0['sh'][0]:.1f} MPa, closed form {3.3/4*8000*2000**2*(.1**2+(1-.3)/3.3*.02**2)/1e6:.1f}")
WO=[(9,58),(30,58),(42,40),(56,27),(80,25),(90,28),(98.6,28)]; bl=stage('',uO,.45,v['psi_t_O'],.5,v['r_m_O'],v['h_bl_O'],29,37,v['T_O'],dpO,.70,.8,.24,8440.,170e9,1.,v['N_O'],False)
def pullrim(b,nb,rho,om,rm,h,rh,w): return nb*rho*b['S']['A']*1e-6*h/1e3*om**2*rm/1e3/(2*pi*rh/1e3*w/1e3)
for nm,k,dT in (('running speed, even temperature',1.,0.),('running speed, rim 120 K hotter than bore',1.,120.),('115 % speed, rim 120 K hotter',1.15,120.),('running speed, rim 150 K colder than bore (gas gone)',1.,-150.)):
    om=k*v['om_O']; D=disc(WO,8440.,170e9,.32,om,pullrim(bl,29,8440.,om,v['r_m_O'],v['h_bl_O'],98.6,28.),K500['a_hot'],(lambda x,d=dT:d*(x*1e3/98.6)**2)); a,b=at(D,68,'sr'),at(D,68,'sh'); say(f"oxygen wheel, {nm}: bore hoop {D['sh'][0]:.0f}, web at 68 mm radial {a:.0f} hoop {b:.0f}, rim hoop {D['sh'][-1]:.0f} MPa; edge of a hole there about {max(3*b-a,3*a-b):.0f}; mean hoop {D['avg']:.0f}; rim grows {D['u'][-1]*1:.3f} mm by load; {D['mass']:.1f} kg + blades")
    if k==1 and dT==0: base=D
say(f"   burst speed over running speed {math.sqrt(.85*v['Su_K500_hot']/base['avg']):.2f} (0.85 of the hot strength on the mean hoop stress), yield {math.sqrt(v['Sy_K500_hot']/base['avg']):.2f}")
WF=[(7,46),(22,46),(32,32),(44,22),(62,20),(70,23),(77.8,23)]
for nm,nb,b,h in (('first methane wheel',31,stage('',uF,.45,v['psi_t_F'],.5,v['r_m_F'],h1,31,43,v['T_F']/2,.5*(v['p_F7']-pm)*BAR,.70,.8,.24,8250.,170e9,1.,v['N_F'],False),h1),('second methane wheel',29,stage('',uF,.45,v['psi_t_F'],.5,v['r_m_F'],v['h_bl_F'],29,37,v['T_F']/2,.5*(pm-v['p_F8'])*BAR,.70,.8,.24,8250.,170e9,1.,v['N_F'],False),v['h_bl_F'])):
    for k in (1.,1.15):
        om=k*v['om_F']; D=disc(WF,8250.,175e9,.32,om,pullrim(b,nb,8250.,om,v['r_m_F'],h,77.8,23.),14.4e-6,lambda x:100*(x*1e3/77.8)**2); a_,b_=at(D,54,'sr'),at(D,54,'sh'); say(f"{nm} at {k*100:.0f} %: bore hoop {D['sh'][0]:.0f}, web {a_:.0f}/{b_:.0f}, hole edge about {max(3*b_-a_,3*a_-b_):.0f}, mean hoop {D['avg']:.0f} MPa; {D['mass']:.1f} kg + blades {nb*8250*b['S']['A']*1e-6*h/1e3:.2f}")
# impellers: back disc plus dead load of blades and shroud
def imp(nm,prof,rho,E,om,D2,b2,shr,nbl,tb,Sy):
    r2=D2/2e3; r=[p[0] for p in prof]; D=disc(prof,rho,E,.32,om,0.); extra=1.0+shr; say(f"{nm}: tip {om*r2:.0f} m/s, rho u2 squared {rho*(om*r2)**2/1e6:.0f} MPa; back disc alone bore hoop {D['sh'][0]:.0f}, with blades and shroud hung on it about {D['sh'][0]*extra:.0f} MPa; at 115 % {D['sh'][0]*extra*1.3225:.0f}; yield {Sy:.0f}; rim grows {D['u'][-1]:.3f} mm; free shroud ring at the rim would see {rho*(om*r2)**2*.83/1e6:.0f}"); return D
imp('oxygen impeller, K-500',[(9,58),(35,58),(50,40),(80,20),(110,10),(128,6)],8440.,179e9,v['om_O'],v['D2_O'],v['b2_O'],.35,12,3.,v['Sy_K500_cold'])
imp('methane impeller, Ti-5Al-2.5Sn',[(32,45),(40,45),(55,26),(80,13),(111.5,5)],4480.,118e9,v['om_F'],v['D2_F'],v['b2_F'],.35,12,2.5,1100.)
# ------------------------------------------------------------------ T6 damper rings and T7 rotors
def fric(k,h,Re): return .0055*(1+(2e4*k/(2*h)+1e6/max(Re,1.))**(1/3))      # Moody's fit, Darcy factor, hydraulic diameter twice the gap
def ring(dp,D,L,c,rho,mu_,om,ks,kr=.8e-6,xi=.25,swirl=None,pre=0.):
    """bulk flow through a plain annulus with a rough stator, short-seal theory after Black, Jenssen and Childs. dp Pa, sizes m. swirl: mean swirl over surface speed; found from the wall friction when None"""
    R=D/2; V=math.sqrt(2*dp/rho/(1+xi+2.)); cf=.5
    for _ in range(200):
        Wr=math.hypot(V,R*om*(1-cf)); Ws=math.hypot(V,R*om*cf); fr=fric(kr,c,rho*2*c*Wr/mu_); fs=fric(ks,c,rho*2*c*Ws/mu_); q=fr*Wr*(1-cf)-fs*Ws*cf; cf=min(.99,max(.01,cf+.3*q/(fr*Wr+fs*Ws))); lam=(fr*Wr+fs*Ws)/2/V/4; sig=lam*L/c; V=.5*V+.5*math.sqrt(2*dp/rho/(1+xi+2*sig))
    T_=L/V; dv=1-math.exp(-(fr*Wr+fs*Ws)/V*L/(8*c)*1.) ; csw=pre+(cf-pre)*(1-(1-math.exp(-sig))/max(sig,1e-9)) if swirl is None else swirl
    b=V/(R*om); be=1/(1+4*b*b); m0=-.25; B=1+4*b*b*be*(1+m0); E_=(1+xi)/(2*(1+xi+B*sig)); q=pi*R*dp/lam; den=1+xi+2*sig
    m_0=2*sig*sig*E_*(1-m0)/den; m_1=2*sig*sig*(E_/sig+B/2*(1/6+E_))/den; m_2=sig*(1/6+E_)/den
    return dict(K=q*(m_0-m_2*(om*T_*csw)**2),C=q*m_1*T_,k=q*m_1*T_*om*csw,M=q*m_2*T_*T_,V=V,leak=rho*V*2*pi*R*c,sig=sig,cf=csw,cinf=cf,lam=lam)
head('T6','damper rings')
psi_=6894.757; inch=.0254; rl=1.05e-4*4.44822/inch**4*1.; rl=1.05e-4*.45359237*386.09/inch**3
for nm,g,D,L,dp,ks,Kp,Cp,rat,Lk in (('inlet, damping',6,2.898,.66,2006,10,106,57,.23,5.18),('inlet, smooth',6,2.898,.66,2006,.032,151,53,.50,7.90),('outlet, damping',4,3.3371,.88,6505,10,447,388,.22,5.09),('outlet, smooth',4,3.3371,.88,6505,.032,935,302,.50,8.51)):
    x=ring(dp*psi_,D*inch,L*inch,g*1e-3*inch,rl,2.5e-8*psi_,30367*pi/30,ks*1e-3*inch,kr=.032e-3*inch,swirl=rat)
    say(f"SSME preburner pump {nm:16s}: published K {Kp*.17513:6.1f} MN/m, C {Cp*.17513:5.1f} kN s/m, leak {Lk*.45359:.2f} kg/s | ours K {x['K']/1e6:6.1f}, C {x['C']/1e3:5.1f}, leak {x['leak']:.2f}, limit swirl {x['cinf']:.2f}")
def pring(s,st=1,R=None):
    R=v['R_imp'] if R is None else R
    if s=='O': pr=v['p_ind_O']+R*(v['p_O2']-v['p_ind_O']); return pr-.5*v['rho_O2']*(v['k_sw']*v['om_O'])**2*((v['D2_O']/2e3)**2-(v['D_ring_O']/2e3)**2)/BAR-v['p_ind_O']
    a,b=(v['p_ind_F'],v['p_mid_F']) if st==1 else (v['p_mid_F'],v['p_F2']); rho=(v['rho_F1']+v['rho_F2'])/2; return a+R*(b-a)-.5*rho*(v['k_sw']*v['om_F'])**2*((v['D2_F']/2e3)**2-(v['D_ring_F']/2e3)**2)/BAR-a
KS=60e-6                                                                     # effective roughness of the hole pattern; set so that the inlet damping ring of the SSME comes out between its published stiffness and damping
dO,dF1,dF2=pring('O'),pring('F',1),pring('F',2); dO2=pring('O',R=Rcalc_O)
say(f"pressure across the oxygen ring {dO:.0f} bar with R 0.72, {dO2:.0f} with R {Rcalc_O:.2f}; the table takes {.6*(v['p_O2']-v['p_O1']):.0f}. Methane {dF1:.0f} and {dF2:.0f} bar; the table takes {.3*(v['p_F2']-v['p_F1']):.0f}")
RG={}
for ks in (20e-6,60e-6,150e-6):
  for nm,dp,D,L,c,rho,m_,om in (('oxygen',dO2,v['D_ring_O'],v['L_ring_O'],v['c_ring_O'],v['rho_O2'],mu['O'],v['om_O']),('methane',dF1,v['D_ring_F'],v['L_ring_F'],v['c_ring_F'],430.,mu['F'],v['om_F'])):
    for w,cc in (('new',c),('worn by half its gap',1.5*c),('gap doubled',2*c)):
        x=ring(dp*BAR,D/1e3,L/1e3,cc/1e3,rho,m_,om,ks); y=ring(dp*BAR,D/1e3,L/1e3,cc/1e3,rho,m_,om,ks,pre=.5); RG[(nm,ks,w)]=(x,y); say(f"{nm} ring, pattern {ks*1e6:.0f} um, {w}: K {x['K']/1e6:.0f} MN/m, C {x['C']/1e3:.0f} kN s/m, cross {x['k']/1e6:.0f} MN/m with a swirl brake and {y['k']/1e6:.0f} without, added mass {x['M']:.1f} kg, leak {x['leak']:.2f} kg/s at {x['V']:.0f} m/s")
def rotor(st,discs,sup,metal,Om,n=22):
    """complex coordinates; sup: (z mm, K, C, k cross, M) ; returns [(rpm, log decrement, shape)] of forward modes at spin Om"""
    E,G,rho=Ro.E_[metal]; z0,z1=st[0][0],st[-1][0]; zs=sorted({round(z0+(z1-z0)*i/n,3) for i in range(n+1)}|{float(s[0]) for s in st}|{float(d[0]) for d in discs}|{float(s[0]) for s in sup}); N=len(zs); K=np.zeros((2*N,2*N),complex); M=np.zeros((2*N,2*N),complex); C=np.zeros((2*N,2*N),complex)
    for i in range(N-1):
        l=(zs[i+1]-zs[i])/1e3; mid=(zs[i]+zs[i+1])/2; s=[q for q in st if q[0]<=mid][-1]; do,di=s[1]/1e3,s[2]/1e3; A_=pi/4*(do**2-di**2); I=pi/64*(do**4-di**4); ph=12*E*I/(.89*G*A_*l*l); c=E*I/((1+ph)*l**3)
        k=c*np.array([[12,6*l,-12,6*l],[6*l,(4+ph)*l*l,-6*l,(2-ph)*l*l],[-12,-6*l,12,-6*l],[6*l,(2-ph)*l*l,-6*l,(4+ph)*l*l]]); m=rho*A_*l/420*np.array([[156,22*l,54,-13*l],[22*l,4*l*l,13*l,-3*l*l],[54,13*l,156,-22*l],[-13*l,-3*l*l,-22*l,4*l*l]]); r=rho*I/(30*l)*np.array([[36,3*l,-36,3*l],[3*l,4*l*l,-3*l,-l*l],[-36,-3*l,36,-3*l],[3*l,-l*l,-3*l,4*l*l]])
        j=slice(2*i,2*i+4); K[j,j]+=k*(1+0j); M[j,j]+=m+r; C[j,j]+=-1j*Om*2*r
    at_=lambda z:zs.index(float(z))
    for z,kg,Ip,Id in discs: i=at_(z); M[2*i,2*i]+=kg; M[2*i+1,2*i+1]+=Id; C[2*i+1,2*i+1]+=-1j*Om*Ip
    for z,k,c,kx,m in sup: i=2*at_(z); K[i,i]+=k-1j*kx; C[i,i]+=c; M[i,i]+=m
    n2=2*N; Mi=np.linalg.inv(M); B=np.block([[np.zeros((n2,n2)),np.eye(n2)],[-Mi@K,-Mi@C]]); w,V=np.linalg.eig(B); o=[(x.imag*30/pi,-2*pi*x.real/x.imag,V[:n2:2,i]) for i,x in enumerate(w) if 2e2<x.imag*30/pi<9e4]; return sorted(o,key=lambda q:q[0]),zs
head('T7','rotors with the rings of T6')
kball=350e6; cb=1.5e3; kO=1/(1/(v['k_sup_O']*1e6)+0); kF=v['k_sup_F']*1e6
al=1.5; kaO=al*v['T_O']/(2*v['r_m_O']*v['h_bl_O']*1e-6); kaF=al*v['T_F']/2/(2*v['r_m_F']*v['h_bl_F']*1e-6); say(f'turbine tip force (Alford, coefficient 1.5): oxygen {kaO/1e6:.1f} MN/m; methane {kaF/1e6:.1f} per stage')
qi=v['rho_O2']*pi*(v['D2_O']/2e3)**2*v['b2_O']/1e3*v['om_O']**2; qf=430*pi*(v['D2_F']/2e3)**2*v['b2_F']/1e3*v['om_F']**2; imO=(-2.5*qi,3.1*qi/v['om_O'],1.1*qi); imF=(-2.5*qf,3.1*qf/v['om_F'],1.1*qf); say(f'impeller side forces (class values of tests in water, assumed): oxygen K {imO[0]/1e6:.0f}, cross {imO[2]/1e6:.1f} MN/m; methane {imF[0]/1e6:.0f}, {imF[2]/1e6:.1f}')
Oo,Ff=Ro.rotors(v); RES={}
for ks in (20e-6,60e-6,150e-6) if on else ():
  for w in ('new','worn by half its gap','gap doubled'):
    for br in (0,1):
        xo=RG[('oxygen',ks,w)][br]; xf=RG[('methane',ks,w)][br]
        so=[(v['z_brg_O_PE'],kO,cb,0,0),(v['z_brg_O_TE'],kO,cb,0,0),(v['z_imp_O']-v['b_hub_O']/2,xo['K'],xo['C'],xo['k'],xo['M']),(v['z_imp_O'],*imO,0),(v['z_disc_O'],0,0,kaO,0)]
        sf=[(v['z_brg_F_PE'],kF,cb,0,0),(v['z_brg_F_TE'],kF,cb,0,0),(v['z_imp1_F']-v['b_hub_F']/2,xf['K'],xf['C'],xf['k'],xf['M']),(v['z_imp2_F']-v['b_hub_F']/2,xf['K'],xf['C'],xf['k'],xf['M']),(v['z_imp1_F'],*imF,0),(v['z_imp2_F'],*imF,0),(v['z_disc1_F'],0,0,kaF,0),(v['z_disc2_F'],0,0,kaF,0)]
        a,_=rotor(Oo['stations'],[(z,m,2*0+Ip,Id) for z,m,Ip,Id in Oo['discs']],so,'K500',v['om_O']); b,_=rotor(Ff['stations'],Ff['discs'],sf,'IN718',v['om_F'])
        f=lambda q:' | '.join(f'{x[0]:.0f} rpm d {x[1]:.2f}' for x in q[:4]); say(f"pattern {ks*1e6:.0f} um, {w}, {'no swirl brake' if br else 'swirl brake'}: oxygen {f(a)} || methane {f(b)}")
# ------------------------------------------------------------------ T8 a damper bush at the turbine end, response to unbalance, side load
def supports(s,x=1.,bush=None,ks=60e-6,gap=1.,kb=None,pre=0.,kbs=None):
    """supports of one rotor at the share x of full speed; pressures follow speed squared, spin follows x. bush: (z, D mm, L mm, c mm, dp bar)"""
    if s=='O':
        a=ring(dO2*x*x*BAR,v['D_ring_O']/1e3,v['L_ring_O']/1e3,gap*v['c_ring_O']/1e3,v['rho_O2'],mu['O'],x*v['om_O'],ks,pre=pre); K=(kb or v['k_sup_O'])*1e6
        S=[(v['z_brg_O_PE'],K,cb,0,0),(v['z_brg_O_TE'],K,cb,0,0),(v['z_imp_O']-v['b_hub_O']/2,a['K'],a['C'],a['k'],a['M']),(v['z_imp_O'],imO[0]*x*x,imO[1]*x,imO[2]*x*x,0),(v['z_disc_O'],0,0,kaO*x*x,0)]; rho,m_,om=v['rho_O2'],mu['O'],v['om_O']
    else:
        a,a2=[ring(dF1*x*x*BAR,v['D_ring_F']/1e3,L/1e3,gap*v['c_ring_F']/1e3,430.,mu['F'],x*v['om_F'],ks,pre=pre) for L in (v['L_ring1_F'],v['L_ring_F'])]; K=(kb or v['k_sup_F'])*1e6
        S=[(v['z_brg_F_PE'],K,cb,0,0),(v['z_brg_F_TE'],K,cb,0,0)]+[(v[z]-v['b_hub_F']/2,q['K'],q['C'],q['k'],q['M']) for z,q in (('z_imp1_F',a),('z_imp2_F',a2))]+[(v[z],imF[0]*x*x,imF[1]*x,imF[2]*x*x,0) for z in ('z_imp1_F','z_imp2_F')]+[(v[z],0,0,kaF*x*x,0) for z in ('z_disc1_F','z_disc2_F')]; rho,m_,om=430.,mu['F'],v['om_F']
    b=None
    for q in (bush or ()):
        z,D,L,c,dp=q; w=ring(dp*x*x*BAR,D/1e3,L/1e3,gap*c/1e3,rho,m_,x*om,ks); S.append((z,w['K'],w['C'],w['k'],w['M'])); b=w if b is None else {**b,**{k:b[k]+w[k] for k in ('K','C','k','M')},'leak':b['leak'],'out':w['leak']}
    return S,a,b
V0=dict(v); Oo,Ff=Ro.rotors(v)                                          # shafts, rings and bearings exactly as the table has them
for q in (Oo,Ff): q['stations'][2]=(q['stations'][2][0],84. if q is Oo else 70.,q['stations'][2][2])
head('T8','turbine-end damper bush, unbalance, side loads')
def solve_rotor(s,sup,Om,force=None,w=None):
    """static (w None) or synchronous response to forces {z: N}; same matrices as rotor()"""
    o=Oo if s=='O' else Ff; metal='K500' if s=='O' else 'IN718'
    st,discs=o['stations'],o['discs']; E,G,rho=Ro.E_[metal]; z0,z1=st[0][0],st[-1][0]; n=22; pts={round(z0+(z1-z0)*i/n,3) for i in range(n+1)}|{float(q[0]) for q in st}|{float(d[0]) for d in discs}|{float(q[0]) for q in sup}|{float(z) for z in force}; zs=sorted(pts); N=len(zs); K=np.zeros((2*N,2*N),complex); M=K.copy(); C=K.copy()
    for i in range(N-1):
        l=(zs[i+1]-zs[i])/1e3; mid=(zs[i]+zs[i+1])/2; q=[q for q in st if q[0]<=mid][-1]; do,di=q[1]/1e3,q[2]/1e3; A_=pi/4*(do**2-di**2); I=pi/64*(do**4-di**4); ph=12*E*I/(.89*G*A_*l*l); c=E*I/((1+ph)*l**3)
        k=c*np.array([[12,6*l,-12,6*l],[6*l,(4+ph)*l*l,-6*l,(2-ph)*l*l],[-12,-6*l,12,-6*l],[6*l,(2-ph)*l*l,-6*l,(4+ph)*l*l]]); m=rho*A_*l/420*np.array([[156,22*l,54,-13*l],[22*l,4*l*l,13*l,-3*l*l],[54,13*l,156,-22*l],[-13*l,-3*l*l,-22*l,4*l*l]]); r=rho*I/(30*l)*np.array([[36,3*l,-36,3*l],[3*l,4*l*l,-3*l,-l*l],[-36,-3*l,36,-3*l],[3*l,-l*l,-3*l,4*l*l]]); j=slice(2*i,2*i+4); K[j,j]+=k; M[j,j]+=m+r; C[j,j]+=-1j*Om*2*r
    at_=lambda z:zs.index(float(z))
    for z,kg,Ip,Id in discs: i=at_(z); M[2*i,2*i]+=kg; M[2*i+1,2*i+1]+=Id; C[2*i+1,2*i+1]+=-1j*Om*Ip
    for z,k,c,kx,m in sup: i=2*at_(z); K[i,i]+=k-1j*kx; C[i,i]+=c; M[i,i]+=m
    F=np.zeros(2*N,complex)
    for z,f in force.items(): F[2*at_(z)]+=f
    D=K if w is None else K+1j*w*C-w*w*M; y=np.linalg.solve(D,F); return lambda z:float(np.interp(z,zs,np.abs(y[::2])))*1e3
BU={'O':[(147.,84.,30.,.10,380.),(172.,84.,12.,.10,150.)],'F':[(119.,70.,28.,.09,285.),(143.,70.,12.,.09,200.)]}                  # centre-fed bush: land toward the bearings, land toward the turbine (the hot labyrinth takes the rest)
if on:
  f=lambda q:' | '.join(f'{x[0]:.0f} rpm d {x[1]:+.2f}' for x in q[:5])
  for s,o,metal in (('O',Oo,'K500'),('F',Ff,'IN718')):
    nm={'O':'oxygen','F':'methane'}[s]; om=v['om_'+s]
    for tag,b,kb in (('no bush',None,None),('with bush',BU[s],None),('bush, carriers at half stiffness',BU[s],v['k_sup_'+s]/2),('bush, carriers at 1.5 times',BU[s],v['k_sup_'+s]*1.5)):
        for gap in (1.,1.5,2.):
            S,a,bb=supports(s,1.,b,gap=gap,kb=kb); q,_=rotor(o['stations'],o['discs'],S,metal,om); say(f"{nm}, {tag}, gaps x{gap}: {f(q)}"+(f"  [bush K {bb['K']/1e6:.0f} MN/m, C {bb['C']/1e3:.0f} kN s/m, cross {bb['k']/1e6:.0f}, toward the bearings {bb['leak']:.2f}, toward the turbine {bb['out']:.2f} kg/s]" if bb else ''))
    Mz=o['discs']; e=.6e-6 if s=='F' else .9e-6
    zt=v['z_disc_O'] if s=='O' else v['z_disc2_F']; zr=(v['z_imp_O']-v['b_hub_O']/2) if s=='O' else v['z_imp1_F']-v['b_hub_F']/2; zi=(v['z_ind_O_LE']+v['z_ind_O_TE'])/2 if s=='O' else (v['z_ind_F_LE']+v['z_ind_F_TE'])/2
    for b in (None,BU[s]):
        pk=[]; 
        for x in [i/40 for i in range(8,47)]:
            S,_,_=supports(s,x,b); w=x*om; y=solve_rotor(s,S,w,{zt:Mz[-1][1]*1.*5e-6*w*w,Mz[1][0]:Mz[1][1]*5e-6*w*w},w); pk.append((y(zt),x*v['N_'+s],y(zr)))
        p=max(pk); atN=min(pk,key=lambda q:abs(q[1]-v['N_'+s])); say(f"{nm}, {'bush' if b else 'no bush'}: 5 um of mass offset in wheel and impeller, in phase: largest wheel orbit {p[0]*1e3:.0f} um at {p[1]:.0f} rpm; at running speed wheel {atN[0]*1e3:.1f} um, ring {atN[2]*1e3:.1f} um")
    S,_,_=supports(s,1.,BU[s]); Fi={'O':27e3,'F':9.4e3}[s]; Fz={'O':8e3,'F':6e3}[s]; zm=v['z_imp_O'] if s=='O' else v['z_imp1_F']
    for t_,fo in (('impeller side load alone',{zm:Fz}),('inducer side load alone',{zi:Fi}),('both together',{zm:Fz,zi:Fi})):
        y=solve_rotor(s,S,om,fo); yb=[y(v['z_brg_'+s+'_'+e]) for e in ('PE','TE')]; say(f"{nm}: bearings move {yb[0]*1e3:.0f} and {yb[1]*1e3:.0f} um and carry {yb[0]*v['k_sup_'+s]:.1f} and {yb[1]*v['k_sup_'+s]:.1f} kN"); say(f"{nm}, {t_} {', '.join(f'{q/1e3:.1f} kN' for q in fo.values())}: inducer {y(zi)*1e3:.0f} um, damper ring {y(zr)*1e3:.0f} um, wheel {y(zt)*1e3:.0f} um")
v.update(V0)
# ------------------------------------------------------------------ T9 one-way shaft, bearings
head('T9','a shaft that goes in one way, and its bearings')
v2=dict(v); v2.update(d_shaft_O=72.,d_bore_O=28.,d_shaft_F=52.,d_bore_F=16.,d_hub_ind_O=48.,d_hub_ind_F=46.)
taus=lambda T_,D,d:16*T_*D/1e3/(pi*((D/1e3)**4-(d/1e3)**4))/1e6
say(f"shear in the shaft: oxygen 70/18 {taus(v['T_O'],70,18):.0f}, {v['d_shaft_O']:g}/{v['d_bore_O']:g} {taus(v['T_O'],v['d_shaft_O'],v['d_bore_O']):.0f} MPa; methane 56/14 {taus(v['T_F'],56,14):.0f}, {v['d_shaft_F']:g}/{v['d_bore_F']:g} {taus(v['T_F'],v['d_shaft_F'],v['d_bore_F']):.0f} MPa; DN oxygen 71 and 73 mm {71*v['N_O']/1e6:.2f} {73*v['N_O']/1e6:.2f}, methane 50 and 53 mm {50*v['N_F']/1e6:.2f} {53*v['N_F']/1e6:.2f}")
if on:
    for nm,w in (('as in the table',v),('one-way shaft',v2)):
        O_,F_=Ro.rotors(w); O_['stations'][2]=(O_['stations'][2][0],98. if w is v2 else O_['stations'][2][1],O_['stations'][2][2]); F_['stations'][2]=(F_['stations'][2][0],76. if w is v2 else F_['stations'][2][1],F_['stations'][2][2])
        for q in (1.,.5): 
            O1,F1=Ro.rotors(w,seals=q); O1['stations'],F1['stations']=O_['stations'],F_['stations']; say(f"{nm}, ring stiffness x{q}: oxygen {[round(x) for x in Ro.beam(**O1)[0][:3]]}, methane {[round(x) for x in Ro.beam(**F1)[0][:3]]} rpm")
def hertz(Q,Db,f,Rr,inner):
    """ball on a race: Q N, ball mm, groove radius f*Db, race radius Rr mm at the contact; steel race, nitride ball; peak pressure GPa and half width across the roll mm"""
    a=1/(Db/2); rho=[a,a,(1/Rr if inner else -1/Rr),-1/(f*Db)]; S=sum(rho); Fr=abs((rho[0]-rho[1]+rho[2]-rho[3])/S); Ry=1/(a-1/(f*Db)); Rx=1/(a+(1/Rr if inner else -1/Rr)); k=1.0339*(Ry/Rx)**.636; e=1.0003+.5968*Rx/Ry; Es=2/((1-.27**2)/310e3+(1-.29**2)/213e3); R=1/(1/Rx+1/Ry); a_=(6*k*k*e*Q*R/(pi*Es))**(1/3); b_=(6*e*Q*R/(pi*k*Es))**(1/3); return 1.5*Q/(pi*a_*b_)/1e3,a_
def balls(nm,bore,Db,n,N,Fa,Fr,al):
    dm=bore+45 if nm=='oxygen' else bore+35; dm=(bore+dm)/2; om=N*pi/30; ca=math.cos(math.radians(al)); wc=om/2*(1-Db/dm*ca); m=3200*pi/6*(Db/1e3)**3; Fc=m*dm/2e3*wc**2; Qi=(Fa/n)/math.sin(math.radians(al))+5*Fr/(n*ca); ao=math.degrees(math.atan2(Qi*math.sin(math.radians(al)),Qi*ca+Fc)); Qo=Qi*math.sin(math.radians(al))/math.sin(math.radians(ao)); pi_,ai=hertz(Qi,Db,.53,dm/2-Db/2*ca,True); po,ao_=hertz(Qo,Db,.52,dm/2+Db/2*ca,False)
    wb=om*dm/(2*Db)*(1-(Db/dm*ca)**2); ws=wb*math.sin(math.radians(al-ao))+om*.5*math.sin(math.radians(al)); hs=n*.05*Qi*ai/1e3*.6*abs(ws)*1.; rho=1150 if nm=='oxygen' else 430.; U=wc*dm/2e3; drag=n*.5*rho*(U*.5)**2*.45*pi/4*(Db/1e3)**2*U; fill=n*Db/(pi*dm)
    say(f"{nm} bore {bore}: {n} balls of {Db} mm on {dm:.1f}, fill {fill:.2f}, cage {wc*30/pi:.0f} rpm, ball centrifugal {Fc:.0f} N; axial {Fa:.0f} N, radial {Fr:.0f} N: worst ball inner {Qi:.0f} N {pi_:.2f} GPa, outer {Qo:.0f} N {po:.2f} GPa, outer angle {ao:.1f}; rubbing heat about {hs/1e3:.2f} kW, churning about {drag/1e3:.1f} kW per row"); return hs+drag
for nm,b_,Db,n in (('oxygen',71,11.,13),('oxygen',73,11.,13),('methane',50,9.,12),('methane',53,9.,13)):
    N=v['N_O'] if nm=='oxygen' else v['N_F']; H=[balls(nm,b_,Db,n,N,Fa,Fr,22) for Fa,Fr in ((1500,1000),(3000,3000))]; cp=1750 if nm=='oxygen' else 3700; md=.9 if nm=='oxygen' else .45; say(f"   two rows, both cases: {2*H[0]/1e3:.1f} to {2*H[1]/1e3:.1f} kW; with {md} kg/s the liquid warms {2*H[0]/md/cp:.1f} to {2*H[1]/md/cp:.1f} K")
# ------------------------------------------------------------------ T10 joints of the rotor
head('T10','face teeth, bolt, spline')
def curv(T_,OD,ID,al,mu_=.12):
    r=(OD+ID)/4e3; Ft=T_/r; Ar=pi/4*(OD**2-ID**2)/2*1e-6; sep=lambda m:Ft*math.tan(math.radians(al)-math.atan(m)); return Ft,Ft/Ar/1e6,sep(0),sep(mu_)
for nm,T_,OD,ID,al in (('oxygen, wheel, as in the table',v['T_O'],76,57,30),('oxygen, wheel, flange 104',v['T_O'],104,78,30),('oxygen, impeller ring as in the table',v['T_O'],70,52,30),('oxygen, impeller, 70/32 teeth at 20 deg',v['T_O'],70,32,20),('methane, as in the table',v['T_F'],62,46,30),('methane, flange 88',v['T_F'],88,66,30),('methane wheel to wheel, half the torque',v['T_F']/2,93.4,70,30)):
    Ft,t_,s0,s1=curv(T_,OD,ID,al); say(f"{nm}: {OD}/{ID} mm, flank {al} deg: tangential {Ft/1e3:.0f} kN, tooth shear {t_:.0f} MPa, parting force {s0/1e3:.0f} kN dry, {s1/1e3:.0f} with friction 0.12; SP-8101 size for this torque {1e3*(T_/9.03e6)**(1/3):.0f} mm")
for nm,d,Sy in (('oxygen M18 K-500',18,641),(f"oxygen, now M{v['d_tb_O']:g} K-500",v['d_tb_O'],641),('methane M14 718',14,1000),(f"methane, now M{v['d_tb_F']:g} 718",v['d_tb_F'],1000)):
    p=1.5; a_=pi/4*(d-.9382*p)**2; say(f"{nm}: {a_:.0f} mm2, preload at 0.65 of yield {.65*Sy*a_/1e3:.0f} kN")
say(f"push that closes the joint at speed: oxygen wheel {Fax:.0f} kN toward the shaft; impeller {v['Fax_p_O']-368-161:.0f} kN toward the shaft" if (Fax:=v['Fax_t_O']) else '')
for nm,T_,m,z,L in (('oxygen impeller',v['T_O'],2.,33,60),('methane impeller',v['T_F']/2,1.5,30,40)):
    d=m*z; Ft=2*T_/d*1e3; say(f"spline {nm}: module {m}, {z} teeth, pitch circle {d:.0f} mm, {L} mm long: flank pressure {Ft/(z*L*m*.9*.5):.0f} MPa on half the teeth, tooth shear {Ft/(pi*d/2*L*.5):.0f} MPa")
# ------------------------------------------------------------------ T11 leaks and heat between pump and turbine
head('T11','leaks and heat between the cold and the hot end')
def lab(p0,p1,R,Tt,D,c,n,liquid=None):
    """straight-through labyrinth: Martin for gas with carry-over 1.3, series orifices for liquid; mm, bar"""
    a_=pi*D*c*1e-6
    if liquid: return .75*a_*math.sqrt(2*liquid*max(0.,p0-p1)*1e5/n)*1.15
    q=min(1.,p1/p0); return 1.3*.75*a_*p0*1e5/math.sqrt(R*Tt)*math.sqrt((1-q*q)/(n-math.log(q)))
for D in (160,84,90): say(f"oxygen drain labyrinth at {D} mm, 0.16 mm, 5 teeth, liquid: room at 275 bar to drain 68 bar {lab(275,68,0,0,D,.16,5,1150):.1f} kg/s")
say(f"hot labyrinth at 84 mm, 0.13 mm, 6 teeth: exhaust gas inward to a 68 bar room {lab(v['p_O6'],68,260.,v['T_O6'] if 'T_O6' in v else 537,84,.13,6):.2f} kg/s; liquid outward from 275 to 257 bar {lab(275,v['p_O6'],0,0,84,.13,6,1100):.2f}, from 290 {lab(290,v['p_O6'],0,0,84,.13,6,1100):.2f}, from 320 {lab(320,v['p_O6'],0,0,84,.13,6,1100):.2f} kg/s")
say(f"methane: hot labyrinth 70 mm, 0.11 mm, 6 teeth, liquid outward from {v['p_mid_F']:.0f} bar to {v['p_F8']:.0f}: {lab(v['p_mid_F'],v['p_F8'],0,0,70,.11,6,420):.2f} kg/s; interstage bush 66 x 30 mm, gap 0.11: "+f"{ring(max(1.,(v['p_mid_F']-pring('F',1)*0-v['p_ind_F']-pring('F',1)))*BAR,.066,.030,.11e-3,430.,mu['F'],v['om_F'],3e-6)['leak']:.2f} kg/s")
# thermal dam: thin double cone, 95 K to 530 K
for nm,D,t,L,k,E,a_,dT in (('oxygen',180,2.5,40,17,179e9,14e-6,430),('methane',156,2.,36,14,205e9,13.8e-6,690)):
    q=k*pi*D/1e3*2*t/1e3*dT/(L/1e3); lam=(12*(1-.32**2))**.25/math.sqrt(D/2e3*t/1e3); d=a_*dT*D/2; M_lin=E*a_*(dT/(L/1e3))*math.sqrt(D/2e3*t/1e3)*.353/1e6; M_step=.0; say(f"{nm} thermal dam, two shells {t} mm thick and {L} mm long on {D} mm: carries {q/1e3:.2f} kW; radius differs by {d:.2f} mm end to end; bending at the ends for an even slope about {M_lin:.0f} MPa (coefficient 0.353), shell decay length {1e3/lam:.0f} mm")
# ------------------------------------------------------------------ T12 casings
head('T12','casings and bolting')
Sc=v['Su_K500_cold']/2.4 if 'Su_K500_cold' in v else 467.
for nm,p,D,S in (('oxygen volute throat at p90',v['p_O2_90'],v['d_vol_O'],467.),('methane volute throat at p90',v['p_F2_90'],v['d_vol_F'],560.),('oxygen exhaust collector',257*1.17,182,348.),('oxygen turbine housing',439*1.17,267,348.)): say(f"{nm}: {p:.0f} bar on {D:.0f} mm, allowable {S:.0f}: wall {p/10*D/2/(S-.6*p/10):.1f} mm")
for nm,p,Di,Do,n,l,t,S in (('oxygen',v['p_O2_90'],271,338,15,60,6.,467.),('oxygen, 11 vanes',v['p_O2_90'],271,338,11,60,6.,467.),('methane second',v['p_F2_90'],236,294,15,54,5.,560.)):
    F=p*1e5*pi/4*((Do/1e3)**2-(Di/1e3)**2); a_=n*l*t; say(f"{nm} diffuser: the liquid in the vane row pushes its two walls apart with {F/1e6:.2f} MN; {n} vanes of {l} x {t} mm carry {F/a_:.0f} MPa ({F/a_/S*100:.0f} % of allowable); inner face at volute pressure adds bending")
for nm,Ds,n,d,p,S in (('oxygen, table',v['Ds_pO'],v['nb_pO'],v['db_pO'],v['p_O2_90'],670),('oxygen, seal outside the vanes',352,30,27,v['p_O2_90'],670),('methane rear, table',v['Ds_pF'],v['nb_pF'],v['db_pF'],v['p_F2_90'],670),('methane front set, seal outside the crossover',322,30,24,416,670)):
    ph={24:3.,27:3.,22:2.5,30:3.5,33:3.5}[d]; as_=pi/4*(d-.9382*ph)**2; F=p*1e5*pi/4*(Ds/1e3)**2; bc=max(Ds+2*(.8*d+8),0)+d; say(f"{nm}: seal {Ds:.0f} mm at {p} bar parts the joint with {F/1e6:.2f} MN; {n} x M{d} at {S} MPa hold {n*as_*S/1e6:.2f} MN, factor {n*as_*S/F:.2f}; bolt circle about {bc:.0f} mm, pitch {pi*bc/n:.0f} mm = {pi*bc/n/d:.1f} d")
# ------------------------------------------------------------------ T13 running gaps
head('T13','gaps, cold to hot to speed')
def slab(L,k,rho,cp,h,Tg,T0,two,ts,n=24):
    """mean temperature of a slab heated on one face, the other shut (half thickness when heated on both)"""
    L=L/1e3; dx=L/n; a_=k/rho/cp; dt=.4*dx*dx/a_/(1+h*dx/k); q=np.full(n,float(T0)); o=[]; t=0.; it=iter(ts); nx=next(it)
    while True:
        while t>=nx:
            o.append(float(q.mean())); nx=next(it,None)
            if nx is None: return o
        g=np.diff(q)/dx*k; f=np.zeros(n); f[:-1]+=g; f[1:]-=g; f[0]+=h*(Tg-q[0])/(1+h*dx/2/k); q=q+dt*f/(rho*cp*dx); t+=dt
if on:
    ts=[0,.1,.3,1,2,4,8,15,30,60,120]
    for nm,Tg,al,k,rtip,rh,tb,td,th,hg,E,p,tw,om_,gr,rim in (('oxygen',575,14.7e-6,20,v['r_tip_O'],v['r_hub_t_O'],6.2,28,25,6e4,170e9,43.9e6,25,v['om_O'],.050,.01),('methane second wheel',840,14.4e-6,19,v['r_tip_F'],v['r_hub_t_F'],5.1,23,18,4e4,165e9,30e6,18,v['om_F'],.060,.01)):
        B=slab(tb/2,k,8300,460,hg,Tg,293,1,ts); D_=slab(td/2,k,8300,460,2e4 if nm=='oxygen' else 1.2e4,Tg-25,293,1,ts); H=slab(th,k,8300,460,3e4 if nm=='oxygen' else 2e4,Tg-10,293,0,ts); C=slab(6,k,8300,460,3e4 if nm=='oxygen' else 2e4,Tg-10,293,0,ts); pr=p*((rtip+9)/1e3)**2/(E*tw/1e3)*1e3
        for tag,X in (('thick housing sets the shroud',H),('thin ring on radial keys sets it',C)):
            say(f"{nm}, {tag}: change of tip gap at "+', '.join(f"{t:g} s {(al*(x-293)*(rtip+1)+(pr if X is H else .02)-al*(b-293)*(rtip-rh)-al*(d-293)*rh-gr-rim):+.2f}" for t,b,d,x in zip(ts,B,D_,X))+f' mm (pressure opens the housing {pr:.2f} mm, speed grows the rotor {gr+rim:.2f} mm)')
# ------------------------------------------------------------------ T14 centring at speed, piston runner, inducer root, small sums
head('T14','what grows, what comes loose, and small sums')
def runner(nm,prof,rho,E,om,Sy):
    D=disc(prof,rho,E,.32,om,0.); g=D['u'][0]; say(f"{nm}: bore hoop {D['sh'][0]:.0f} MPa ({D['sh'][0]*1.3225:.0f} at 115 %, yield {Sy:.0f}); bore radius grows {g*1e3:.0f} um; {D['mass']:.1f} kg"); return D
runner('oxygen runner, flat 12 mm',[(35,12),(122,12)],8440.,179e9,v['om_O'],860.); runner('oxygen runner, contoured 26 to 7 mm',[(35,26),(46,26),(62,14),(95,9),(122,7)],8440.,179e9,v['om_O'],860.)
runner('methane runner, flat 11 mm',[(27,11),(106.5,11)],8190.,205e9,v['om_F'],1170.); runner('methane runner, contoured 26 to 6 mm',[(27,26),(38,26),(54,13),(84,8),(106.5,6)],8190.,205e9,v['om_F'],1170.); runner('methane runner in Ti-5Al-2.5Sn, contoured',[(27,26),(38,26),(54,13),(84,8),(106.5,6)],4480.,118e9,v['om_F'],1100.)
gT=388/118e3*26*1e3; cT=(v['sh_718']/100-.0015)*26*1e3; say(f'titanium hub round a 718 shaft of 52 mm: speed opens the bore by {gT:.0f} um on radius, cold opens it by {cT:.0f} um more (shrinkage of the titanium taken as 0.15 %); 5 kg that far off its centre pull with {5*(gT+cT)*1e-6*v["om_F"]**2/1e3:.1f} kN')
for nm,F,D,nu_,wrap,Lax,t in (('oxygen inducer',90e3,v['D_ind_O'],.40,283,70,(8,10,12)),('methane inducer',31e3,v['D_ind_F'],.42,319,65,(5,6,7))):
    r=D/2; sp=r*(1-nu_); L=math.hypot(math.radians(wrap)*r*nu_,Lax); M=F/3*.55*sp/L*1.8; say(f"{nm}: {F/3e3:.0f} kN on each blade, span {sp:.0f} mm, root {L:.0f} mm long; with 1.8 for the loaded front part {M/1e3:.1f} N m per mm of root; root bending "+', '.join(f'{6*M/x/x:.0f} MPa at {x} mm' for x in t))
for s,m_,om in (('oxygen',44.,v['om_O']),('methane',31.,v['om_F'])): e=2.5/om*1e3; say(f'{s}: grade G 2.5 is {e:.2f} um of offset, {e*m_:.0f} g mm on the whole rotor of {m_:.0f} kg, {e*1e-6*m_*om*om:.0f} N turning at full speed')
for s,D_,L_,c_,rho,mu_,om,V_ in ((f"oxygen front ring, {v['L_ring_O']:g} long",v['D_ring_O'],v['L_ring_O'],.15,1150,mu['O'],v['om_O'],45),('oxygen bush, both lands',84,42,.10,1140,mu['O'],v['om_O'],70),('methane front ring, each',149.1,44,.12,430,mu['F'],v['om_F'],59)): U=om*D_/2e3; W=math.hypot(U/2,V_); f=fric(.8e-6,c_/1e3,rho*2*c_/1e3*W/mu_); say(f'{s}: surface speed {U:.0f} m/s, wall friction factor {f:.3f} at {W:.0f} m/s beside the rotor, drag {f/8*rho*W*U/2*pi*D_*L_*1e-6*U/1e3:.0f} kW')
say(f"steam in the oxygen-rich gas: {v['x_H2O_O']*100:.1f} mol %; dew point {v['T_dew_O']:.0f} K at {v['p_O6']:.0f} bar" if 'x_H2O_O' in v else '')
# ------------------------------------------------------------------ T15 the gap to cut, so that the running gap comes out right
head('T15','gaps on the bench against gaps at speed')
def grow(rho,E,om,R): return rho*(om*R/1e3)**2/E*R                          # free ring, mm on radius
for nm,rho,E,om,R,L,t,prof,run,cold in (('oxygen front ring',8440.,179e9,v['om_O'],v['D_ring_O']/2,55,6,[(20,58),(35,58),(50,40),(80,20),(110,10),(128,6)],.15,0.),('methane front ring',4480.,118e9,v['om_F'],v['D_ring_F']/2,55,5,[(32,45),(40,45),(55,26),(80,13),(111.5,5)],.12,(v['sh_718']-.15)/100*v['D_ring_F']/2)):
    D=disc(prof,rho,E,.32,om,0.); root=float(np.interp(R,D['r'],D['u']))*1.35; free=grow(rho,E,om,R); lam=1.285/math.sqrt(R*t); prof_=[free+(root-free)*math.exp(-lam*x)*math.cos(lam*x) for x in (0,L/4,L/2,3*L/4,L)]; mean=sum(prof_)/5
    say(f"{nm}, skirt {t} mm thick at {R:.1f} mm: free growth {free:.3f} mm, at the shroud {root:.3f}; along the skirt from the shroud to its lip "+', '.join(f'{x:.2f}' for x in prof_)+f"; mean {mean:.2f}; cold closes {cold:.3f}; bench gap {run+mean+cold:.2f} mm on radius for {run:.2f} running")
say(f"oxygen seal sleeve 84 mm: {grow(8440.,179e9,v['om_O'],42):.3f} mm; methane 70 mm, alloy 718: {grow(8190.,200e9,v['om_F'],35):.3f} mm; hot labyrinth the same")
