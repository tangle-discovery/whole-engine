"""Sums behind DUCTS-VALVES-STRUCTURE-METALS.md: ducts, valves, thrust structure, instruments, metals. Reads the shared tables.
  python3 ducts_metals.py              all sections
  python3 ducts_metals.py D3 V1        only those
  python3 ducts_metals.py T1           also writes DUCTS-VALVES-STRUCTURE-METALS.metals.csv; nothing else ever writes
Screening formulas: they size the solids and say what a field solution must confirm. Calculated, never built."""
import math, sys
import numpy as np
from build_numbers import values, As
import thermo as T
v=values(); pi=math.pi; rad=math.radians; only=[a for a in sys.argv[1:]]
p90=dict(O=v.get('p_O2_90',639.)/v['p_O2'],F=v.get('p_F2_90',751.)/v['p_F2'])                                          # 90 percent marks of ARCHITECTURE.md section 4.4 over the middle values
on=True
def head(k,t):
    global on; on=(not only) or k in only
    if on: print(f'\n== {k} {t}')
def say(*a):
    if on: print('  ',*a)
A=lambda d:pi/4*(d/1e3)**2                                                 # m2 from mm
q=lambda rho,w:.5*rho*w*w/1e5                                              # velocity head, bar
# metals: E GPa, yield and strength MPa at use, density, mean expansion 1/K cold and hot. Sources in the text, section 3
K5=dict(E=179.,rho=8440.,sy=690.,su=965.); I7=dict(E=200.,rho=8190.,sy=1034.,su=1275.); SS=dict(E=195.,rho=7950.,sy=205.,su=515.); M4=dict(E=179.,rho=8800.,sy=193.,su=482.)
I6=dict(E=205.,rho=8440.,sy=414.,su=827.)
allow=lambda m,kp=1.:min(m['sy']/1.105,m['su']/1.4)*kp/1.25                 # the rule of numbers.csv: NASA-STD-5012C factors, 1.25 kept for bending and welds
wall=lambda p,r,s:p/10*r/(s-.6*p/10)                                        # p bar, r inner mm
def shr(Tk,m):
    """shrinkage from 293 K, percent. 316 and 718: NIST cryogenic fits; K-500: maker's table 3, mean expansion times range; PTFE: NIST"""
    if m=='316': return -(-295.54-.39811*Tk+9.2683e-3*Tk**2-2.0261e-5*Tk**3+1.7127e-8*Tk**4)/1e3
    if m=='718': return -(-236.8-.2120*Tk+5.497e-3*Tk**2-6.882e-6*Tk**3)/1e3
    if m=='PTFE': return -(-2125-.8201*Tk+.06161*Tk**2-3.171e-4*Tk**3+6.85e-7*Tk**4)/1e3
    return float(np.interp(Tk,[73,116,143,203,294],[.0112*22.1,.0117*17.8,.0122*15.1,.0130*9.1,0.]))
# ---------------------------------------------------------------- D1 hot spools
head('D1','hot gas spools and what they lose')
for s,rho,w,p,dp,area,ptot,frac in (('oxygen-rich',v['rho_O6'],v['v_hot_O'],v['p_O7'],v['dp_duct_O'],1.6,v['p_O6'],.027),('methane-rich',v['rho_F8'],v['v_hot_F'],v['p_F9'],v['dp_duct_F'],1.6,v['p_F8'],.028)):
    h=q(rho,w); neck,fr=.15,.03; dump=1.; ring=.20; plain=neck+fr+dump+ring; dif=neck+fr+.15*(1-1/area)**2+(1/area)**2*(dump+ring)
    say(f'{s}: velocity head {h:.2f} bar; allowed by the table {dp*p:.2f} bar = {dp*p/h:.2f} heads. Plain mouth {plain:.2f} heads = {plain*h:.1f} bar; neck opening to {area} times the area {dif:.2f} heads = {dif*h:.1f} bar. Proposed share {frac}: {frac*p:.1f} bar = {frac*p/h:.2f} heads')
    say(f'   head over element drop {h/(.1*p):.2f}: an undiffused jet can shift element flow by {h/(.1*p)/2*100:.0f} %; at {area} times the area by {h/area**2/(.1*p)/2*100:.0f} %')
snd=dict(O=math.sqrt(1.36*8.314*v['t_O6']/.0316),F=math.sqrt(1.27*8.314*v['t_F8']/.01703))
say(f"Mach numbers {v['v_hot_O']/snd['O']:.2f} and {v['v_hot_F']/snd['F']:.2f}")
for s,d,p,t,Do,m,kg,arm in (('oxygen-rich',v['d_hot_O'],v['p_O6'],12.,206.,K5,v['kg_OTP']+v['kg_OPB'],(v['X_O']-290)/1e3),('methane-rich',v['d_hot_F'],v['p_F8'],8.,158.,I7,v['kg_FTP']+v['kg_FPB'],(-v['X_F']-302)/1e3)):
    di=d; do=d+2*t; I=pi/64*(do**4-di**4); W=I/(do/2); M=10*9.81*kg*arm; say(f'{s} spool {di:.0f} x {t:.0f}: hoop {p/10*(di/2+.5*t)/t:.0f} MPa, end pull {p*1e5*A(di)/1e3:.0f} kN; ten g across on {kg:.0f} kg at {arm*1e3:.0f} mm gives {M/1e3:.1f} kN m and {M*1e3/W:.0f} MPa')
# ---------------------------------------------------------------- D2 inlet ducts
head('D2','inlet duct losses')
for s,rho,m,d,pv,psi in (('oxygen',v['rho_O1'],v['m_pump_O'],(200,210,220,230),v['p_O1']-v['NPSP_O']-v['dp_in_O'],0),('methane',v['rho_F1'],v['m_pump_F'],(170,),0,0)):
    for D in d:
        w=m/rho/A(D); h=q(rho,w); K=dict(friction=.011*1550/D,elbows=2*.18,joints=3*.07,strainer=.40); k=sum(K.values()); say(f'{s} {D} mm: {w:.2f} m/s, head {h:.3f} bar, losses {k:.2f} heads = {k*h:.2f} bar ({", ".join(f"{a} {b:.2f}" for a,b in K.items())})')
Q=v['Q_O']; om=v['om_O']
for dp in (.4,.48,.69):
    n=(v['p_O1']-dp-(v['p_O1']-v['NPSP_O']-v['dp_in_O']))*1e5/v['rho_O1']; say(f'oxygen inlet loss {dp} bar: suction specific speed {v["Omss_O"]*((v["NPSP_O"]*1e5/v["rho_O1"])/n)**.75:.2f} (limit 12)')
for s,Tk,L,m in (('oxygen duct, 316L',90.2,1290,'316'),('methane duct, 316L',111.7,1290,'316')): say(f'{s}: shrinks {shr(Tk,m):.3f} % = {shr(Tk,m)/100*L:.1f} mm on {L} mm')
Aw=pi*.22*1.35; say(f'bare oxygen duct {Aw:.2f} m2 at 3 kW/m2 warms the stream by {3e3*Aw/v["m_pump_O"]/1700*1e3:.1f} mK: insulation is there for ice and handling, not for suction pressure')
# ---------------------------------------------------------------- D3 joints
head('D3','three gimbal joints: exact angles at the corners of the steering square')
def turn(u,a):
    u=u/np.linalg.norm(u); K=np.array([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def joints(X,lx,ly,zl,R0,jl,z1,zg,low=None):
    """J1 and J2 on the standing leg at (lx, ly), J3 on the lying leg from the pump axis (X, 0) at height zl; elbow radius R0, half joint length jl.
    Three rigid pieces, three two-axis joints, six unknown turns against the six of the engine: Newton. Returns the worst angle of each joint"""
    c=np.array([X,0,zl],float); leg=np.array([lx,ly,zl],float); u=leg-c; D=np.linalg.norm(u); u=u/D; P=[np.array([lx,ly,z1],float),np.array([lx,ly,zl+R0+jl],float),c+u*(low or R0+jl)]; ax=[]
    for d in (np.array([0,0,1.]),np.array([0,0,1.]),u): h=np.array([1.,0,0]) if abs(d[0])<.8 else np.array([0,1.,0]); e=np.cross(d,h); e/=np.linalg.norm(e); ax.append((e,np.cross(d,e)))
    g=np.array([0,0,zg]); worst=np.zeros(3)
    def fk(a):
        Rm=np.eye(3); t=np.zeros(3)
        for i in range(3): r=turn(ax[i][0],a[2*i])@turn(ax[i][1],a[2*i+1]); t=Rm@(P[i]-r@P[i])+t; Rm=Rm@r
        return Rm,t
    for gx,gy in ((1,1),(1,-1),(-1,1),(-1,-1)):
        a=np.zeros(6)
        for f in (.25,.5,.75,1.):
            G=turn(np.array([1.,0,0]),rad(v['gim_deg']*gx*f))@turn(np.array([0,1.,0]),rad(v['gim_deg']*gy*f)); goal=G@(c-g)+g
            def res(a): Rm,t=fk(a); q_=G.T@Rm; return np.array([*((Rm@c+t-goal)/300),(q_[2,1]-q_[1,2])/2,(q_[0,2]-q_[2,0])/2,(q_[1,0]-q_[0,1])/2])
            for _ in range(20):
                r=res(a)
                if abs(r).max()<1e-9: break
                a=a-np.linalg.solve(np.array([(res(a+1e-6*np.eye(6)[k])-r)/1e-6 for k in range(6)]).T,r)
                if abs(a).max()>2: return D,np.array([99.]*3)
        worst=np.maximum(worst,[math.degrees(math.acos(math.cos(a[2*i])*math.cos(a[2*i+1]))) for i in range(3)])
    return D,worst
for s,a in (('oxygen, register: leg straight behind the pump at (585, -425), elbows 1 D of 200, arm of 290 (its lower joint would lie inside the elbow)',(585,585,-425,-450,200,65,135)),('oxygen, the same with the lower joint where the elbow lets it be',(585,585,-425,-450,200,65)),('oxygen, same leg pushed out to -600, elbows 0.75 D of 220',(585,585,-600,-450,165,65)),('oxygen, leg at (240, -480)',(585,240,-480,-450,165,65)),('oxygen, CHOSEN leg at (160, -460)',(585,160,-460,-450,165,65)),
    ('methane, register: leg straight behind the pump at (-575, -480), elbows 0.75 D of 170',(-575,-575,-480,-440,128,58)),('methane, CHOSEN leg at (-230, -460)',(-575,-230,-460,-440,128,58))):
    if on: D,w=joints(*a[:6],600,v['z_gim'],*a[6:]); say(f'{s}: cannot follow the engine at all') if w[0]>90 else say(f'{s}: {D:.0f} mm between pump axis and leg, {D-2*a[4]:.0f} mm straight; worst angles upper {w[0]:.1f}, middle {w[1]:.1f}, lower {w[2]:.1f} deg')
say(f"the register's sum takes only the rise of the pump end over the arm: {math.degrees(math.atan(v['dz_low_O']/v['arm_duct'])):.1f} deg. It leaves out the swing of the standing leg and the engine's own 5 deg, which add up in the middle and the lower joint")
for s,X,lx,ly in (('oxygen',585,160,-460),('methane',-575,-230,-460)): say(f'{s} lying leg passes the thrust axis at {abs(X*ly)/math.hypot(X-lx,ly):.0f} mm')
# ---------------------------------------------------------------- D4 bellows and ring
head('D4','bellows, gimbal ring, flow excitation')
for s,D,w,pit,t,n,N,ang,p,rho,V in (('oxygen',220.,14.,10.,.40,2,12,12.,16.,v['rho_O1'],8.78),('methane',170.,13.,9.,.40,2,12,12.,12.,v['rho_F1'],11.07)):
    Dm=D+2+w; e=rad(ang)*Dm/(2*N); E=205e3; Cf,Cd,Cp=1.5,1.7,.62; S5=E*t*t*e/(2*w**3*Cf); S6=5*E*t*e/(3*w*w*Cd); S4=p/10/(2*n)*(w/t)**2*Cp; S2=p/10*Dm*pit/(2*n*t*(2*w+.57*pit)); fiu=1.7*Dm*E*t**3*n/(w**3*Cf); Kb=fiu/N*Dm**2/8/1e6*pi/180*1e3
    F=p*1e5*A(Dm)/1e3; col=.34*pi*fiu/(N*N*pit)*10
    say(f'{s}: mean diameter {Dm:.0f}, {N} waves of {w:.0f} by {pit:.0f} mm, {n} plies of {t} mm: {e:.2f} mm per wave at {ang} deg; bending from motion {S6:.0f} MPa each way, {2*S6:.0f} MPa range; from pressure {S4:.0f} MPa; hoop {S2:.0f} MPa; column buckling at {col:.0f} bar; stiffness {Kb:.1f} N m per degree, {Kb*ang:.0f} N m at full angle')
    sg=pit/2; f1,fc,f2=(S*V/sg*1e3 for S in (.1,.2,.3)); L=N*pit; mm=pi*8190*t*n*Dm*(pi*pit/4+w-pit/2)*1e-9; hh=w; mfl=.25*(pi/2*rho*Dm*hh*(pit/2)*1e-9)+0.*rho; k=2*fiu*1e3; f=[math.sqrt(k/(mm+mfl)*2*(1+math.cos(pi*(2*N-i)/(2*N))))/2/pi for i in (1,2,3,4,5)]
    say(f'   bare waves shed at {f1:.0f} to {f2:.0f} Hz, strongest near {fc:.0f}; lengthwise tones of the bellows {", ".join(f"{x:.0f}" for x in f)} Hz; shaft {v["N_O" if s[0]=="o" else "N_F"]/60:.0f} Hz')
    Rr=Dm/2+w/2+20; M=F*1e3*Rr/4; b,h=14.,42.; W=b*h*h/6; say(f'   pull {F:.0f} kN at {p:.0f} bar; ring radius {Rr:.0f}: moment F R/4 = {M/1e6:.2f} kN m; section {b:.0f} by {h:.0f}: {M/W:.0f} MPa; pin 24 mm double shear {F/2*1e3/2/(pi/4*24**2):.0f} MPa, bearing on 18 mm {F/2*1e3/24/18:.0f} MPa')
# ---------------------------------------------------------------- D5 walls
head('D5','pipe walls at the 90 percent pressures')
for s,d,p,m,k,choose in (('main oxygen line',v['d_MOV'],v['p_O2']*p90['O'],K5,1.,9),('oxygen cross line',38.,v['p_O2']*p90['O'],K5,1.,4),('main methane line',v['d_MFV'],v['p_F2']*p90['F'],I7,1.,5.5),('downcomer in 718',v['d_down'],v['p_F2']*p90['F'],I7,1.,4),('downcomer in annealed 625',v['d_down'],v['p_F2']*p90['F'],I6,1.,0),('methane cross line',v['d_OPFV'],v['p_F2']*p90['F'],I7,1.,2.5),('warm methane line',v['d_f6'],v['p_F5']*p90['F'],I7,1.,5.5),('tank gas coil, 400 half hard',14.,v['p_O2']*p90['O'],dict(E=179.,rho=8800.,sy=379.,su=586.),1.,3)):
    a=allow(m,k); t=wall(p,d/2,a); t2=choose or t; say(f'{s}: bore {d:.0f}, {p:.0f} bar, allowed {a:.0f} MPa, least wall {t:.2f} mm, drawn {t2:.1f}; {pi*(d+t2)*t2*1e-6*m["rho"]:.1f} kg per metre; head {q(1169.8 if "oxygen" in s else 436.8,1):.4f} per (m/s)2')
# ---------------------------------------------------------------- D6 frame model of the pipes
head('D6','what the pipes do to their flanges: beam model with elbow flexibility')
def pipe(pts,Rb,d,t,m,p,rho_f,disp,clamps=(),mass=(),nseg=8):
    """pts: corner points; Rb bend radius; ends fixed; disp: imposed 6-vector at the far end in mm and rad. Returns end loads, peak stress, first tone"""
    P=[np.array(x,float) for x in pts]; X=[P[0]]; bend=[]; r=d/2+t/2; E=m['E']*1e3
    for i in range(1,len(P)-1):
        u=(P[i-1]-P[i]); u/=np.linalg.norm(u); w=(P[i+1]-P[i]); w/=np.linalg.norm(w); th=math.acos(np.clip(-u@w,-1,1)); L=Rb*math.tan(th/2); a=P[i]+u*L; b=P[i]+w*L; k=(u+w); k/=np.linalg.norm(k); c=P[i]+k*Rb/math.cos(th/2)
        st=X[-1]; [X.append(st+(a-st)*j/nseg) for j in range(1,nseg+1)]; [bend.append(False) for _ in range(nseg)]
        e1=(a-c)/Rb; e2=(b-c)-((b-c)@e1)*e1; e2/=np.linalg.norm(e2)
        for j in range(1,7): f=th*j/6; X.append(c+Rb*(e1*math.cos(f)+e2*math.sin(f))); bend.append(True)
    st=X[-1]; [X.append(st+(P[-1]-st)*j/nseg) for j in range(1,nseg+1)]; [bend.append(False) for _ in range(nseg)]
    X=np.array(X); n=len(X); K=np.zeros((6*n,6*n)); Mv=np.zeros(6*n); do=d+2*t; Ar=pi/4*(do*do-d*d); I=pi/64*(do**4-d**4); G=E/2.6; h=t*Rb/r**2; kf=max(1.,1.65/h/(1+6*(p/10/E)*(r/t)**(7/3)*(Rb/r)**(1/3))); sif=max(1.,.9/h**(2/3)); el=[]
    for i in range(n-1):
        dX=X[i+1]-X[i]; L=np.linalg.norm(dX); x=dX/L; y=np.cross([0,0,1.],x); y=y/np.linalg.norm(y) if np.linalg.norm(y)>1e-6 else np.array([0,1.,0]); z=np.cross(x,y); Q=np.kron(np.eye(4),np.array([x,y,z])); Ie=I/(kf if bend[i] else 1.); k=np.zeros((12,12))
        def put(a,b,c): k[a,b]+=c; k[b,a]+=c if a!=b else 0
        for a,b,c in ((0,0,1),(6,6,1),(0,6,-1)): put(a,b,c*E*Ar/L)
        for a,b,c in ((3,3,1),(9,9,1),(3,9,-1)): put(a,b,c*G*2*I/L)
        for (u1,r1,u2,r2),sg in (((1,5,7,11),1),((2,4,8,10),-1)):
            e=E*Ie; [put(a,b,c) for a,b,c in ((u1,u1,12*e/L**3),(u2,u2,12*e/L**3),(u1,u2,-12*e/L**3),(u1,r1,sg*6*e/L**2),(u1,r2,sg*6*e/L**2),(u2,r1,-sg*6*e/L**2),(u2,r2,-sg*6*e/L**2),(r1,r1,4*e/L),(r2,r2,4*e/L),(r1,r2,2*e/L))]
        kg=Q.T@k@Q; ix=np.r_[6*i:6*i+12]; K[np.ix_(ix,ix)]+=kg; el.append((ix,kg,k,Q,bend[i])); mm=(Ar*m['rho']+pi/4*d*d*rho_f)*1e-9*L*1e-3
        for j in (i,i+1): Mv[6*j:6*j+3]+=mm/2; Mv[6*j+3:6*j+6]+=mm/2*(r*r+L*L/12)
    for at,kg_ in mass: j=int(np.argmin(np.linalg.norm(X-np.array(at,float),axis=1))); Mv[6*j:6*j+3]+=kg_*1e-3; Mv[6*j+3:6*j+6]+=kg_*1e-3*3600
    U=np.zeros(6*n); fx=list(range(6))+list(range(6*n-6,6*n)); U[-6:]=disp; cl=[]
    for at,ks in clamps: j=int(np.argmin(np.linalg.norm(X-np.array(at,float),axis=1))); [K.__setitem__((6*j+c,6*j+c),K[6*j+c,6*j+c]+ks) for c in range(3)]
    fr=[i for i in range(6*n) if i not in fx]; U[fr]=np.linalg.solve(K[np.ix_(fr,fr)],-K[np.ix_(fr,fx)]@U[fx]); Fr=K@U; W=I/(do/2); smax=0
    for ix,kg,k,Q,b in el:
        f=k@(Q@U[ix]); smax=max(smax,(sif if b else 1.)*max(math.hypot(f[4],f[5]),math.hypot(f[10],f[11]))/W+max(abs(f[0]),0)/Ar)
    Mi=1/np.sqrt(Mv[fr]); lam=np.linalg.eigvalsh(K[np.ix_(fr,fr)]*Mi[:,None]*Mi[None,:]); tone=math.sqrt(max(lam[0],0))/2/pi
    return Fr[-6:],smax,tone,kf,sif,sum(np.linalg.norm(X[i+1]-X[i]) for i in range(n-1))
gO,gF=v['grow_O'],v['grow_F']; X_,XF=v['X_O'],v['X_F']; pO,pF=v['p_O2'],v['p_F2']
def arc(cx,r,z,a0,a1): n=max(1,int(abs(a1-a0)/45)); return [(cx+r*math.cos(rad(a0+(a1-a0)*i/n)),r*math.sin(rad(a0+(a1-a0)*i/n)),z) for i in range(1,n+1)]
at=lambda r,a,z,cx=0.:(cx+r*math.cos(rad(a)),r*math.sin(rad(a)),z)
foot=lambda ph:[gF-1.1*math.cos(rad(ph)),-1.1*math.sin(rad(ph)),.8]                # exit ring shrinks 1.1 mm inward and rises 0.8 mm; assumed until the bell has its heat solution
hotO=325*(560-293)*14.8e-6+170*(600-293)*14.9e-6-90*shr(108,'K500')/100; hotF=177*(850-293)*14.5e-6+190*(875-293)*14.6e-6+1.0*.6
cases=[('main oxygen line, straight up beside the machine',[(745,338,-15),(745,338,565),(666,171,565)],110,100,9,K5,pO,1170,[0,0,hotO],'K500',108,(),(((745,338,205),62),)),
 ('main oxygen line, CHOSEN, wrapped to -90 deg',[(745,338,-15),(745,338,565),*arc(X_,374,565,64.7,-90),at(190,-90,565,X_)],110,100,9,K5,pO,1170,[0,0,hotO],'K500',108,(),(((745,338,205),62),)),
 ('the same in alloy 718, 5.5 wall',[(745,338,-15),(745,338,565),*arc(X_,374,565,64.7,-90),at(190,-90,565,X_)],110,100,5.5,I7,pO,1170,[0,0,hotO],'718',108,(),(((745,338,205),62),)),
 ('warm methane line, shortest way',[(-205,-205,-200),(-330,-330,-200),(-330,-330,530),(-472,-139,530)],120,95,5.5,I7,v['p_F5'],250,[-gF,0,hotF],'718',352,(((-330,-330,150),2e4),),()),
 ('warm methane line, CHOSEN, wrapped 120 deg',[(-238,-190,-200),(-575,-330,-200),(-575,-330,530),*arc(XF,330,530,-90,-210),at(180,-210,530,XF)],120,95,5.5,I7,v['p_F5'],250,[-gF,0,hotF],'718',352,(((-575,-330,150),2e4),),()),
 ('downcomer A, straight',[(-700,320,-470),(-700,320,-1790),at(600,155.4,-1790)],100,50,4,I7,pF,437,foot(155),'718',142,(((-700,320,-1100),1e4),),()),
 ('downcomer A, CHOSEN, with a 30 deg arc above the ring',[(-700,320,-470),(-700,320,-1700),at(730,170,-1700),at(700,185,-1700),at(700,185,-1790),at(600,185,-1790)],60,50,4,I7,pF,437,foot(185),'718',142,(((-700,320,-1100),1e4),),()),
 ('downcomer B, CHOSEN, round +Y to the far side',[(-700,320,-470),(-640,430,-600),at(700,120,-620),at(700,90,-640),at(700,55,-660),at(730,25,-700),at(730,25,-1700),at(600,15,-1790)],100,50,4,I7,pF,437,foot(15),'718',142,((at(700,90,-640),1e4),(at(730,25,-1200),1e4)),()),
 ('oxygen cross line to its valve, CHOSEN',[(745,338,40),(560,430,40),(420,250,640),(-200,250,640),(-330,185,640),(-330,185,600)],70,38,4,K5,pO,1170,[-gO,0,.5],'K500',108,(((100,250,640),1e4),),()),
 ('oxygen valve to preburner cap, short',[(-330,185,440),(-330,185,330),(-420,330,330),(-575,330,585),(-575,190,585)],70,38,4,K5,pO,1170,[-gF,0,3.0],'K500',108,(),()),
 ('oxygen valve to preburner cap, CHOSEN loop',[(-330,185,440),(-330,185,330),(-330,420,330),(-575,420,330),(-575,420,585),(-575,190,585)],70,38,4,K5,pO,1170,[-gF,0,3.0],'K500',108,(),()),
 ('methane cross line to its valve, CHOSEN',[(-700,320,-150),(-560,430,-150),(-440,420,350),(200,330,350),(330,190,350),(330,190,380)],25,22,2.5,I7,pF,437,[gF,0,.5],'718',142,(((-440,400,150),5e3),((-120,370,350),5e3)),()),
 ('methane valve to preburner ring, CHOSEN loop',[(330,190,560),(330,190,640),(330,330,640),(585,330,640),(585,330,560),(585,190,560)],50,22,2.5,I7,pF,437,[gO,0,2.3],'718',142,(),())]
say('allowed displacement stress range after ASME B31.3 eq. (1a), 1.5 times the lesser of 2/3 yield and 1/3 strength: K-500 483 MPa, alloy 718 638 MPa'); mainline=None
for nm,pts,Rb,d,t,m,p,rf,ends,mt,Tk,cl,ms in cases:
    if not on: break
    b=np.array(pts[-1],float)-np.array(pts[0],float); own=-shr(Tk,mt)/100 if Tk<293 else 13.2e-6*(Tk-293); im=np.array(ends,float)-own*b                 # what the ends do, less what the pipe does by itself
    F,s,_,kf,sif,L=pipe(pts,Rb,d,t,m,p,rf,[*im,0,0,0],(),ms); tone=pipe(pts,Rb,d,t,m,p,rf,[0]*6,cl,ms)[2]; kg=pi*(d+t)*t*1e-6*m['rho']*L/1e3
    say(f'{nm}: {L:.0f} mm, {kg:.0f} kg; ends must follow {im[0]:.1f}, {im[1]:.1f}, {im[2]:.1f} mm; force {np.linalg.norm(F[:3])/1e3:.1f} kN, moment {np.linalg.norm(F[3:])/1e6:.2f} kN m, peak stress {s:.0f} MPa; first tone {tone:.0f} Hz')
# ---------------------------------------------------------------- D7 heat exchanger
head('D7','tank gas coil')
mO=v['m_press_O']; Qh=v['Q_hex']*1e6; g=lambda T_,p:T.LOX.st(T_,p*1e5)
di,do=14.,20.; To=v['t_O6']; ho=9.0e3; Tm=[108,150,160,175,200,250,300]; H=[g(x,270)['h'] for x in Tm]; tot=0; La=0
muO=lambda T_:float(np.interp(T_,[108,150,175,200,250,300],[1.6e-4,8.5e-5,4.5e-5,3.0e-5,2.6e-5,2.7e-5])); kO=lambda T_:float(np.interp(T_,[108,150,175,200,250,300],[.138,.095,.065,.048,.040,.040]))
rows=[]
for a,b in zip(range(60),range(1,61)):
    ha=H[0]+(H[-1]-H[0])*a/60; hb=H[0]+(H[-1]-H[0])*b/60; hm=(ha+hb)/2; Tb=float(np.interp(hm,H,Tm)); cp=T.LOX.cp(Tb,270e5); mu=muO(Tb); k=kO(Tb); Re=4*mO/(pi*di/1e3*mu); Pr=mu*cp/k; hi=.023*Re**.8*Pr**.4*k/(di/1e3); U=1/(1/ho+do/di/hi+do/2e3*math.log(do/di)/24.); dA=(hb-ha)*mO/(U*(To-Tb)); La+=dA/(pi*do/1e3); fl=U*(To-Tb); rows.append((Tb,To-fl/ho,U,Re))
say(f'coil {do:.0f} by {(do-di)/2:.0f} mm in 270 bar oxygen: length {La:.1f} m, outer skin {rows[0][1]:.0f} K at the cold end and {rows[-1][1]:.0f} K at the warm end, dew point {v["T_dew_O"]:.0f} K, ice at 273 K; U {rows[0][2]/1e3:.1f} to {rows[-1][2]/1e3:.1f} kW/m2 K; Reynolds {rows[0][3]:.2g} to {rows[-1][3]:.2g}')
rl=g(108,270)['rho']; rg=g(300,270)['rho']; say(f'speed inside {mO/rl/A(di):.0f} to {mO/rg/A(di):.0f} m/s; tank gas at 4.2 bar 300 K takes {mO/g(300,4.2)["rho"]*1e3:.0f} l/s, the pump draws {v["m_pump_O"]/v["rho_O1"]*1e3:.0f} l/s of liquid')
say(f'methane: 0.8 kg/s at 352 K and 5.8 bar fills {v["m_press_F"]/T.LCH4.st(352,5.8e5)["rho"]*1e3:.0f} l/s, the pump draws {v["m_pump_F"]/v["rho_F1"]*1e3:.0f} l/s')
fs=.22*v['v_hot_O']/(do/1e3); EI=179e9*pi/64*((do/1e3)**4-(di/1e3)**4); ml=8800*pi/4*((do/1e3)**2-(di/1e3)**2)+pi/4*(di/1e3)**2*500
Lsp=(22.37/(2*pi*2*fs)*math.sqrt(EI/ml))**.5; say(f'gas at {v["v_hot_O"]:.0f} m/s sheds from the tube at {fs:.0f} Hz; a span whose tone is twice that is {Lsp*1e3:.0f} mm between combs')
dTw=rows[0][2]*(To-rows[0][0])*(do-di)/2e3/24; say(f'through the wall at the cold end {dTw:.0f} K: heat stress {179e3*13.5e-6*dTw/2/.68:.0f} MPa; pressure at the 90 % mark {v["p_O2"]*p90["O"]/10*(di/2+.3*(do-di))/((do-di)/2):.0f} MPa; half hard 400 yields at 379')
# ---------------------------------------------------------------- D8 dew, frost, air
head('D8','cold skins')
say('air at 1 atm: first drop at 81.72 K, all liquid at 78.90 K (Lemmon et al. 2000). Liquid oxygen at 90.2 K and liquid methane at 111.7 K leave no pipe skin that cold: frost, no liquid air. With oxygen cooled below about 80 K the answer turns round')
# ---------------------------------------------------------------- D9 line budgets and even filling
head('D9','what the long routes cost, and how evenly rings and domes fill')
def loss(nm,m,rho,d,L,turns,extra,have):
    w=m/rho/A(d); h=q(rho,w); k=.012*L/d+sum(.2*a/90 for a in turns)+extra; say(f'{nm}: {w:.1f} m/s, head {h:.2f} bar, {k:.2f} heads = {k*h:.1f} bar; the balance leaves {have:.1f} bar')
loss('main oxygen line with valve and side entry',v['m_opb_O'],v['rho_O2'],100.,1548.,(90,155,90),.05+1.,v['p_O2']-v['p_O4'])
loss('main methane line and valve',v['m_jacket'],v['rho_F2'],75.,700.,(90,),.05+.3,v['p_F2']-v['p_F3']); loss('downcomer B, the longer one',v['m_jacket']/2,v['rho_F2'],50.,2819.,(90,45,45,45,90),1.,v['p_F2']-v['p_F3']); loss('downcomer B at 60 bore',v['m_jacket']/2,v['rho_F2'],60.,2819.,(90,45,45,45,90),1.,v['p_F2']-v['p_F3'])
loss('downcomer A',v['m_jacket']/2,v['rho_F2'],50.,1785.,(30,90,90),1.,v['p_F2']-v['p_F3'])
wd=v['m_jacket']/4/v['rho_F2']/A(50); say(f"exit ring of 50 bore, each foot feeds two arms: {wd:.0f} m/s, head {q(v['rho_F2'],wd):.2f} bar against {v['dp_jacket']:.0f} of the channels: flow shift {q(v['rho_F2'],wd)/v['dp_jacket']/2*100:.1f} %")
h=q(v['rho_O2'],v['m_opb_O']/v['rho_O2']/A(100)); say(f"side jet into the cap of the oxygen-rich preburner: head {h:.2f} bar against {v['p_O4_need']-v['p_O5']:.0f} of the elements: up to {h/(v['p_O4_need']-v['p_O5'])/2*100:.0f} % of flow between near and far elements before the distributor plate")
# ---------------------------------------------------------------- V1 ball valves
head('V1','ball valves')
for s,p,D,bore,ds,dt,lt,mu,Sy in (('main oxygen valve',v['p_O2'],108.,100.,40.,56.,40.,.10,860.),('main methane valve',v['p_F2'],82.,75.,32.,42.,38.,.10,1034.)):
    F=p*1e5*A(D); Tt=mu*F*dt/2e3; Fs=pi*D*12; Ts=mu*1.5*(Fs*1.4)*D*.72/1e3; stem=p*1e5*A(ds); Tst=.1*stem*.75*ds/2e3+15; tot=Tt+Ts+Tst; say(f'{s}: closed at {p:.0f} bar on a {D:.0f} mm seat circle: {F/1e3:.0f} kN on two trunnions, {F/2/(dt*lt):.0f} MPa on {dt:.0f} by {lt:.0f} mm bushes; torque trunnions {Tt:.0f}, seat {Ts:.0f}, stem {Tst:.0f}, sum {tot:.0f} N m; drawn for twice that, {2*tot:.0f} N m')
    say(f'   stem {ds:.0f} mm: shear {16*2*tot*1e3/pi/ds**3:.0f} MPa at that torque (28 mm: {16*2*tot*1e3/pi/28**3:.0f}); stem is pushed out by {stem/1e3:.0f} kN; ball diameter at least {math.hypot(D+6,bore*1.02)*1.0:.0f} mm for a {bore:.0f} mm bore and a {D:.0f} mm seat')
    rho,m=(v['rho_O2'],v['m_pump_O']-v['m_y']-v['m_press_O']) if 'oxygen' in s else (v['rho_F2'],v['m_pump_F']-v['m_x']); w=m/rho/A(bore); say(f'   flow {w:.1f} m/s, head {q(rho,w):.2f} bar, full bore loss at 0.05 heads {.05*q(rho,w):.2f} bar; flow tube gap: the ball cavity rings if left open (half wave across {bore*1.6:.0f} mm at 1,000 m/s: {1000/(2*bore*1.6/1e3):.0f} Hz)')
# ---------------------------------------------------------------- V2 branch valves
head('V2','branch valves')
def window(m,rho,dp,Cd=.8): return m/(Cd*math.sqrt(2*rho*dp*1e5))*1e6
pdome=v['p_F7']*(1+v['dp_fpb'])*(1+v['dp_inj_fpb_O'])
for d in (30.,38.):
    w=v['m_y']/v['rho_O2']/A(d); h=q(v['rho_O2'],w); L=2.5*h; av=v['p_O2']-pdome-L; a=window(v['m_y'],v['rho_O2'],av); full=A(d)*1e6; Kt=(v['p_O2']-pdome)*1e5/(v['m_y']**2); Kl=L*1e5/v['m_y']**2; Kv=1/(2*v['rho_O2']*(.8*full/1e6)**2); mx=math.sqrt((v['p_O2']-pdome)*1e5/(Kl+Kv)); say(f'oxygen branch, bore {d:.0f}: {w:.1f} m/s, head {h:.2f} bar; {v["p_O2"]-pdome:.1f} bar between pump and preburner dome, line takes {L:.1f}, valve {av:.1f}; window {a:.0f} of {full:.0f} mm2; wide open passes {100*(mx/v["m_y"]-1):+.0f} % flow; valve share {av/(v["p_O2"]-pdome):.2f}')
prin=v['p_O5']*(1+v['dp_opb'])*(1+v['dp_inj_opb']); hF=q(v['rho_F2'],v['m_x']/v['rho_F2']/A(v['d_OPFV'])); av=v['p_F2']-prin-3*hF; a=window(v['m_x'],v['rho_F2'],av); jet=math.sqrt(2*av*1e5/v['rho_F2']); say(f'methane branch: {v["p_F2"]-prin:.0f} bar between pump and burner ring, line {3*hF:.1f}, valve {av:.0f} bar; window {a:.0f} mm2 (a {math.sqrt(4*a/pi):.1f} mm hole), jet {jet:.0f} m/s, {v["m_x"]/v["rho_F2"]*av*1e5/1e3:.0f} kW turned into swirl and noise')
for n in (3,4,5,6): say(f'   {n} equal steps: {av/n:.0f} bar and {jet/math.sqrt(n):.0f} m/s each, {window(v["m_x"],v["rho_F2"],av/n):.0f} mm2 per step')
for s,d,p in (('oxygen branch',38.,v['p_O2']*p90['O']),('methane branch',22.,v['p_F2']*p90['F'])): say(f'{s}: a sleeve without pressure balance would need {p*1e5*A(d+12)/1e3:.0f} kN; balanced, 3 % of area left: {.03*p*1e5*A(d+12)/1e3:.1f} kN plus seals')
# ---------------------------------------------------------------- V3 drives
head('V3','electric drives')
for s,Tq,g_ in (('main oxygen valve',3200.,100.),('main methane valve',1750.,100.)): say(f'{s}: {Tq:.0f} N m at the stem is {Tq/g_/.7:.0f} N m at the motor through {g_:.0f} to 1 at 70 %; the ring gear of a two-stage planetary with a 160 mm pitch circle sees {Tq/.08/1e3:.0f} kN on four planets, {Tq/.08/4/(28*2.0):.0f} MPa nominal on 28 mm wide teeth of module 2.0')
# ---------------------------------------------------------------- S1 cone and lugs
head('S1','thrust cone, gimbal, lugs')
F=v['F_vac']; Fs=1.4*F
for D,t in ((280.,8.),(280.,10.)):
    s=Fs*1e3/(pi*D*t); win=Fs*1e3/(pi*D*t-4*62*t); say(f'cone {D:.0f} mean, wall {t:.0f}: {s:.0f} MPa plain, {win:.0f} MPa between four windows of 62 mm at 1.4 times thrust; wall buckling at {.605*200e3*t/(D/2)*.6:.0f} MPa: strength governs')
for a in (55,58.8,65): r=v['r_ball']; say(f'socket reaching {a} deg from the pole: {Fs*1e3/(pi*r*r*math.sin(rad(a))**2):.0f} MPa mean pressure on the liner (limit 260)')
Fa=v['F_act_side']; h=467-v['r_body']+ 12; M=Fa*h/1e3; say(f'actuator lug: {Fa:.0f} kN at 467 mm radius on a body of {v["r_body"]:.0f}: arm {h:.0f} mm, foot moment {M:.1f} kN m')
for n,d,b in ((4,16,120.),(8,20,220.)): As_=As(d); say(f'   {n} studs M{d}, rows {b:.0f} mm apart: {M*1e3/b/(n/2):.0f} kN per stud, {M*1e6/b/(n/2)/As_:.0f} MPa against 670 of preload')
hb=225.; say(f'   as a triangle of two bars tied {hb:.0f} mm apart: {M*1e3/hb:.0f} kN in each foot, straight tension and push; pin 30 in double shear {Fa*1e3/2/(pi/4*900):.0f} MPa, on 21 mm of rod end ball {Fa*1e3/30/21:.0f} MPa')
say(f'cross tie of 20 mm bar, {v["X_O"]-v["X_F"]-300:.0f} mm long, against {gO+gF:.1f} mm of growth: {200e3*pi/4*400*(gO+gF)/(v["X_O"]-v["X_F"]-300)/1e3:.0f} kN')
for s,I_,L,kg,e,m in (('oxygen',pi/64*(206**4-182**4),140.,v['kg_OTP']+v['kg_OPB'],295.,K5),('methane',pi/64*(158**4-142**4),140.,v['kg_FTP']+v['kg_FPB'],273.,I7)):
    k=1/(L**3/3/(m['E']*1e3*I_)+L*e*L/(m['E']*1e3*I_)*1+e*e*L/(m['E']*1e3*I_)); J=kg*(.33**2); say(f'{s} turbopump on its spool alone: {math.sqrt(k*1e3/kg)/2/pi:.0f} Hz bobbing; swinging about the duct axis {math.sqrt(m["E"]*1e9/2.6*2*I_*1e-12/(L/1e3)/J)/2/pi:.0f} Hz (rigid body on both ends, so an upper bound)')
kr=1/(1/(200e9*pi/4*.050**2/.55)+2/3.0e8); say(f'actuator column 50 mm rod, 550 mm: {kr/1e6:.0f} MN/m; engine rocks on locked actuators at {math.sqrt(kr*.48**2/v["J_eng"])/2/pi:.0f} Hz; stroke {2*480*math.sin(rad(5)):.0f} mm plus corner and set {480*math.sin(rad(7.07))*2:.0f}')
Pe=pi**2*200e3*pi/64*50**4/700**2/1e3; say(f'   rod buckles at {Pe:.0f} kN on 700 mm between pins, {Pe/Fa:.1f} times the lock load')
# ---------------------------------------------------------------- S2 flanges
head('S2','stud patterns at the 90 percent pressures with what assembly and temperature take')
d718=shr(108,'718'); dk=shr(108,'K500'); cold=(dk-d718)/100*205e3*.8
for s,med,side,dT,scatter in (('hO','oxygen-rich duct','O',+146*.7,0),('hF','methane-rich duct','F',0,0),('MOV','main oxygen valve','O',-cold,0),('MFV','main methane valve','F',0,0),('F6','warm methane line','F',0,0),('down','downcomer foot','F',0,0),('cap','ox dome lid','O',0,0),('opb','oxygen-rich preburner','O',0,0),('opi','its cap','O',-cold,0),('fpb','methane-rich preburner','F',0,0),('fpi','its cap','F',0,0),('pO','oxygen pump casing','O',-cold,0),('pF','methane pump casing','F',0,0),('mcc','chamber flange','O',0,0)):
    if s in('cap','mcc'): f=1.
    else: f=p90[side]
    S=v['S_pre']; sf=v['sf_'+s]; tq=sf*(S*.75+dT)/S/f; me=sf*(S*.95+dT)/S/f; pit=pi*v['bc_'+s]/v['nb_'+s]/v['db_'+s]; say(f'{med}: {v["nb_"+s]:.0f} x M{v["db_"+s]:.0f}, table margin {sf:.2f}; at the 90 % mark by torque {tq:.2f}, by measured stretch {me:.2f}; pitch {pit:.2f} diameters {"" if me>=1.4 else "  BELOW 1.4"}')
say(f'718 studs in K-500 flanges at 108 K: the flange shrinks {dk:.3f} %, the stud {d718:.3f} %; preload falls by {cold:.0f} MPa')
for s,R_,b,t,F,h in (('MOV',83.,48.,42.,v['Fs_MOV']*p90['O'],24.),('hF',106.,40.,34.,v['Fs_hF'],24.)): I=b*t**3/12; th=F*1e3*h/(2*pi*R_)*R_**2/(180e3*I); say(f'flange {s} {b:.0f} by {t:.0f} mm: rolls {th*1e3:.2f} mrad; pivot 3 mm from the seal opens it {th*3*1e3:.0f} um, pivot at the stud circle {th*h*1e3:.0f} um')
for s,sfm,M,bc,Fs in (('main oxygen flange with 3.5 kN m from its pipe',2.10*.922/p90['O'],3.5,.166,v['Fs_MOV']*p90['O']),('warm methane flange with 3.2 kN m',2.46*.95/p90['F'],3.2,.160,v['Fs_F6']*p90['F'])): say(f'{s}: stretch margin {sfm:.2f} becomes {sfm*Fs/(Fs+4*M/bc):.2f}')
# ---------------------------------------------------------------- S3 stack-ups
head('S3','tolerance stacks across the main joints')
def stack(nm,L,unit='mm'):
    w=sum(abs(x) for _,x in L); r=math.sqrt(sum(x*x for _,x in L)); say(f'{nm}: worst {w:.2f}, root of squares {r:.2f} {unit}  ('+'; '.join(f'{a} {x:.3f}' for a,x in L)+')'); return w,r
w,r=stack('gimbal centre off the throat axis, each way from true',[('lid spigot on body H7/g6 at 392',.054),('cone spigot H7/g6 at 300',.0505),('cone, top bore to foot spigot',.04),('gimbal spigot H7/g6 at 140',.0395),('ball centre to its spigot',.025),('element field axis to lid spigot',.05),('chamber spigot H7/g6',.06),('throat to chamber spigot, printed liner turned',.15)])
say(f"   {w:.2f} mm of offset is {v['F_vac']*w:.0f} N m about the gimbal, {v['F_vac']*w/v['arm_act']:.1f} kN at an actuator")
w,r=stack('tilt of the thrust line, as runout at 1 m',[('lid seat flat 0.03 on 440',.068),('cone faces parallel 0.03 on 300',.10),('gimbal seat 0.02 on 200',.10),('chamber flange 0.03 on 470',.064),('throat axis to flange 0.05 on 430',.116)]); say(f'   that is {math.degrees(math.atan(w/1e3)):.3f} deg at worst; the shim under the vehicle plate is ground to take it out')
w,r=stack('gap for the oxygen-rich spool, before grinding',[('body, axis to inlet face',.10),('bearing bore to neck face of the turbine casing',.15),('sway lugs of the chamber',.20),('stand setting of the turbopump axis',.20)]); say(f"   faces out of parallel by 0.05 on {v['bc_hO']:.0f} mm carry the pump inlet {.05/v['bc_hO']*(v['z_odome']-v['z_in_O']):.2f} mm sideways; the seal squeeze stays inside 0.30 to 0.40 mm")
w,r=stack('misfit of the last flange of the main oxygen line, each axis',[('volute horn to bearing housing',.30),('six joints of the machine',.15),('preburner cap, face and clocking',.45),('bent pipe itself',.80)]); say(f'   the chosen route gives way with about {30.2/3.1:.0f} kN per mm, the straight one with {1099/3.1:.0f}: the pipe must be fitted by its spacer and by turning on its spigots, never by the studs')
stack('seat to ball, main oxygen valve, along the pipe',[('trunnion bores in line',.02),('bush gap, half of the greatest',.062),('ball profile',.005),('carrier in body',.035),('seat ring height',.03),('cold shrinkage of a 4 mm PTFE class lip',.004*shr(108,'PTFE')*10)]); say(f"   the seat bellows must follow 0.3 mm at a load that stays within 10 %; a polymer ring of 108 mm bore shrinks {108*shr(108,'PTFE')/100:.2f} mm, its carrier {108*shr(108,'K500')/100:.2f}: unheld it leaves its groove")
stack('pin to pin length of a steering actuator, turned out at the rod end',[('lug bore to injector axis',.30),('vehicle lug, given by others',1.0),('gimbal centre height',.15),('body and screw at mid stroke',.25)]); say(f"   1 mm of length is {math.degrees(1/v['arm_act']):.2f} deg of engine; the thread of the rod end gives 6 mm each way")
stack('downcomer foot, free pipe to bell flange',[('valve tee',.6),('bent pipe over 1.8 m',1.5),('exit ring boss',1.0)]); say(f'   chosen pipe A follows at {2.2/6:.2f} kN per mm')
# ---------------------------------------------------------------- W1 masses
head('W1','mass, part by part, against a published breakdown')
ring=lambda D,d,h,rho:pi/4*(D*D-d*d)*h*1e-9*rho; tube=lambda d,t,L,rho:pi*(d+t)*t*L*1e-9*rho; stud=lambda d,L:pi/4*(d*.93)**2*L*1e-9*8190
W={
'DCT':[('inlet duct, oxygen: pipe, elbows, vanes',tube(220,2,900,7950)+2*tube(220,2.5,259,7950)+3.),('its three joints: bellows, rings, collars, pins, liners, shields',3*(1.9+2*pi*145*14*42*1e-9*8190+2*2.1+4*.11+1.+.5)),('its flanges and studs',2*ring(276,220,20,8000)+1.6),
 ('inlet duct, methane: pipe, elbows, vanes',tube(170,2,900,7950)+2*tube(170,2.2,200,7950)+2.),('its three joints',3*(1.3+2*pi*119*12*38*1e-9*8190+2*1.5+4*.09+.7+.4)),('its flanges and studs',2*ring(222,170,18,8000)+1.2),
 ('main oxygen line, 1.55 m, K-500',tube(100,9,1548,8440)),('its four flanges and tee',4*ring(204,118,36,8440)+4.),('main methane line with tee and four flanges',tube(75,5.5,350,8190)+4*ring(168,86,32,8190)+5.),
 ('warm methane line, 1.74 m, four flanges, spacer',tube(95,5.5,1738,8190)+4*ring(196,106,32,8190)+1.5),('two downcomers with feet',tube(50,4,4604,8190)+4*ring(124,58,24,8190)),('oxygen and methane cross lines with eight small flanges',tube(38,4,2578,8440)+tube(22,2.5,2183,8190)+8*.9),
 ('hot spools with liner',tube(182,12,140,8440)+2*ring(230,206,18,8440)+tube(142,8,140,8190)+2*ring(186,158,16,8190)+.6),('floating rings and hot studs with nuts',ring(300,250,24,8190)+ring(246,206,20,8190)+24*(stud(14,215)+.04)+20*(stud(12,195)+.03)),
 ('studs and nuts of the cold and warm flanges',48*(stud(16,135)+.06)+36*(stud(14,125)+.04)+24*(stud(16,125)+.06)+48*(stud(10,70)+.02)+16*(stud(12,95)+.03)),('tank gas coil, combs, lines, hoses',tube(14,3,9100,8800)+8*.2+7.),
 ('small lines, about 42 m',42*.33),('fittings, nuts, clamps, standoffs',64*.12+128*.05+210*.03+120*.02),('large line brackets and clamps',12*.5+24*.25),('seals, lock plates, outlets',1.5+108*.015+1.6)],
'VLV':[('main oxygen valve: body, cover, ball, stem, seat, screws',4/3*pi*(96**3-82**3)*1e-9*8440+2*ring(204,118,36,8440)+ring(262,170,40,8440)+pi/4*.262**2*.032*8440+7.4+3.5+2.+16*.33),('main methane valve, the same',4/3*pi*(74**3-63**3)*1e-9*8190+2*ring(168,92,32,8190)+ring(206,132,34,8190)+pi/4*.206**2*.028*8190+3.4+2.+1.3+14*.2),('two branch valves',9.5+6.5),('four electric drives',18.+15.+2*6.5),('gas control pack and small valves',12.+7*.25+2*.6+6*.7)],
'GIM':[('thrust cone with both flanges',tube(280,9,245,8190)+ring(350,280,24,8190)+ring(230,150,22,8190)+24*.2),('gimbal: base with ball, socket, retainer, plate, screws',14.+12.5+4.+ring(260,40,30,2800)+3.),('two steering actuators',2*28.),('two truss lugs with pins',2*8.5+4*.6),('four sway struts with ends and lugs',4*1.3+8*.35+3.)],
'INS':[('controller, bracket, mounts',21.),('looms, connectors, clamps',26.),('sensors, blocks, fittings',12.)],
'TPS':[('base shield, blankets, shields, foam',22.)]}
pub={'DCT':(1159.2+126.6+43.8+13.4+27.1+10.1+24.9+34.7+115.3,'propellant ducts, attach parts, drains, bleeds, small lines, tank pressurisation'),'VLV':(291.1+207.6+105.0+35.6,'propellant and control valves, pneumatic and hydraulic controls'),'GIM':(137.1+45.0,'gimbal bearing, actuator struts and lugs; no cone, no actuators'),'INS':(85.0+132.9,'controller with mount, harness and sensors'),'TPS':(0,'not listed')}
sc=v['F_vac']/(670e3*4.4482/1e3); tot=0
for k,L in W.items():
    S=sum(x for _,x in L); tot+=S; say(f'{k}: {S:.0f} kg against a target of {v["kg_"+k]:.0f}; published 1983 study times {sc:.2f}: {pub[k][0]*.45359*sc:.0f} kg ({pub[k][1]})')
    for a,x in L: say(f'      {x:6.1f}  {a}')
old=sum(v['kg_'+k] for k in W); say(f'sum {tot:.0f} against {old:.0f}; engine {v["kg_all"]-old+tot:.0f} kg instead of {v["kg_all"]:.0f}; thrust over weight at sea level {v["F_sl"]*1e3/9.80665/(v["kg_all"]-old+tot):.0f}')
say(f'the same study whole: 3885 kg for 2980 kN in vacuum, {670/8.564:.0f} thrust over weight; ours in vacuum {v["F_vac"]*1e3/9.80665/(v["kg_all"]-old+tot):.0f}')
# ---------------------------------------------------------------- T1 the metals table, one row per kind of part
head('T1','one row per kind of part: metal, stream beside it, strength, oxygen, hydrogen or methane')
if 'T1' in only:
    import csv,re,os; from build_tables import over,rd
    SM='https://www.specialmetals.com/documents/technical-bulletins/'; H2='https://ntrs.nasa.gov/citations/20160005654'; OX='https://ntrs.nasa.gov/citations/19920013202'
    # key: words that name the metal; (up to K, yield, strength, kind of number); oxygen threshold in bar; notched strength in hydrogen over inert gas; source
    M=[('printed, pressed hot, solution treated and aged|Monel K-500, printed',[(150,645,945,'0.75 of bar, assumed'),(400,517,724,'0.75 of bar, assumed'),(620,481,724,'0.75 of bar, assumed')],689,.45,SM+'monel-alloy-k-500.pdf'),
     ('Monel K-500',[(150,827,1262,'published, sheet at 77 K'),(400,690,965,'published, low end of the range'),(620,641,965,'published, bar at 600 K')],689,.45,SM+'monel-alloy-k-500.pdf'),
     ('Monel 400 tube, cold drawn',[(620,379,586,'published, low end, room temperature')],689,None,SM+'monel-alloy-400.pdf'),('Monel 400',[(620,172,482,'published, low end, room temperature')],689,None,SM+'monel-alloy-400.pdf'),
     ('Nickel 200',[(620,103,379,'class value, assumed')],552,None,OX),
     ('rolled threads',[(400,1034,1276,'class value, assumed')],69,.53,SM+'inconel/inconel-alloy-718.pdf'),('[Aa]lloy 718',[(400,1034,1276,'class value, assumed'),(900,860,1050,'below published 1,020 and 1,193 at 811 K')],69,.53,SM+'inconel/inconel-alloy-718.pdf'),
     ('[Aa]lloy 625',[(400,414,827,'published, low end'),(850,414,827,'room temperature value; read the hot curve')],207,.76,SM+'inconel/inconel-alloy-625.pdf'),('X-750',[(400,None,None,'class not looked up')],None,None,''),('[Aa]lloy 600',[(1000,None,None,'not a strength part')],207,None,OX),
     ('316',[(400,170,485,'class value, assumed')],69,1.0,H2),('Haynes 230',[(400,365,827,'published, plate, room temperature'),(1300,None,None,'read the maker\'s hot table')],None,.76,H2),('Haynes 282',[(400,733,1170,'published'),(925,618,1018,'published, at 922 K')],None,None,'https://haynesintl.com/wp-content/uploads/2025/09/282-Brochure-Single-Step-Aged.pdf'),
     ('Haynes 214',[],689,None,OX),('Waspaloy',[(900,None,None,'open: no public bar table opened')],None,.95,H2),('A286',[(700,847,1089,'published')],None,.97,H2),('15-5PH',[(400,1000,1069,'class value, assumed')],None,None,''),('MP35N',[(400,1586,1793,'class value, assumed')],None,None,''),
     ('7075',[(400,372,476,'yield published, strength class value')],2,.98,H2),('6061|[Aa]luminium 2219',[(400,241,290,'class value, assumed')],2,None,''),('luminium bronze',[(400,241,586,'class value, assumed')],None,None,''),('GRCop',[(300,218,419,'published, best lot, room temperature')],None,None,'see COMBUSTION-AND-HEAT.md'),
     ('Ti-',[],.07,.8,H2),('Cronidur|itrogen steel|silicon nitride|Silicon nitride|^Silver',[],None,None,'')]
    TS={'LOX':v['t_O2'],'LCH4':v['t_F2'],'CH4':v['t_F5'],'fuel-rich':v['t_F7'],'ox-rich':v['t_O5'],'GOX':460.,'combustion':None}; cooler={'DCT':(v['t_O6'],v['t_F8']),'INJ':(v['t_O6'],v['t_F8']),'INS':(v['t_O5'],v['t_F7'])}
    hot={'DCT-F20':500,'DCT-F21':500,'DCT-F22':800,'DCT-F23':800,'DCT-H05':540,'DCT-K02':540,'TPS-H01':823,'TPS-H02':875,'TPS-H03':823,'TPS-H04':600,'TPS-H05':800,'TPS-B01':1000,'TPS-B02':800,'TPS-B04':800,'TPS-T01':600}; out=[]; seen={}
    for p in over('parts.csv',rd('parts.csv')):
        w=p['wetted_by']; n=p['alloy']; pr=[]
        for k in ('fuel-rich','ox-rich','GOX','CH4','LCH4','LOX'):
            if re.search(r'(^|[ ,])'+k+r'($|[ ,])',w): pr.append((k,(cooler[p['section']][0 if k=='ox-rich' else 1] if k in('ox-rich','fuel-rich') and p['section'] in cooler else (v['t_O1'] if p['id'].startswith('DCT-O') else v['t_F1'] if p['id'].startswith('DCT-F') and k=='LCH4' else TS[k]))))
        if 'combustion' in w: pr.insert(0,('flame side',None))
        t=hot.get(p['id'],max([x for _,x in pr if x] or [293])); m=next((q for q in M if re.search(q[0],n)),None) if n and not n.startswith(('none','Purchased')) else None
        r=next((q for q in m[1] if t<=q[0]),(None,None,None,'no value at this temperature' if m[1] else 'not looked up')) if m else (None,None,None,'maker, polymer or no metal')
        ox=('LOX' in w or 'ox-rich' in w or 'GOX' in w); lim=m[2] if m else None; bar=8 if p['id'].startswith('DCT-O') else 10 if p['id']=='DCT-X05' else v['p_O4'] if 'ox-rich' in w else v['p_O2']
        O=('never wet by oxygen' if not ox else 'polymer, ceramic or silver: see text, section 9' if not m or lim is None else (f'lit rods did not burn on at {lim:.0f} bar, the limit of the test' if lim>500 else f'lit rods burn on from {lim:g} bar')+f'; part sees {bar:.0f}: '+('margin' if lim>bar*1.05 else 'level with the test' if lim>=bar*.95 else 'INSIDE the burning range'))
        fu='fuel-rich' in w; G=(('hydrogen 23 bar at 875 K: notched strength ratio '+(f'{m[3]:.2f} at 345 to 690 bar, room temperature' if m and m[3] else 'not published')) if fu else 'methane: no loss of strength known in the open sources read' if 'CH4' in w else '')
        c='; '.join(x for x in re.findall(r'[^,;]*(?:plated|faced|sprayed|anodised|film|painted|coat)[^,;]*',n)).strip()
        out.append(dict(id=p['id'],name=p['name'],alloy=n,status=p['alloy_status'],stream=w,stream_K='' if t is None else f'{t:.0f}',yield_MPa=r[1] or '',strength_MPa=r[2] or '',basis=r[3],oxygen=O,hydrogen_or_methane=G,surface=c,source=m[4] if m else ''))
        if ox: seen[O.split(': ')[-1]]=seen.get(O.split(': ')[-1],0)+1
        if 'INSIDE' in O or (fu and 'K-500' in n): say(f"look at {p['id']} {p['name']}: {n}; {O}; {G}")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'DUCTS-VALVES-STRUCTURE-METALS.metals.csv'),'w',newline='') as h: c=csv.DictWriter(h,list(out[0])); c.writeheader(); c.writerows(out)
    say(f'{len(out)} rows written; parts wet by oxygen: {seen}; with a strength number {sum(1 for o in out if o["yield_MPa"])}')
# ---------------------------------------------------------------- I1 instruments
head('I1','probes and sense lines')
for s,d,L,V,rho in (('oxygen-rich probe',6.,22.,v['v_hot_O'],v['rho_O6']),('methane-rich probe',6.,22.,v['v_hot_F'],v['rho_F8']),('cold oxygen probe',4.8,14.,v['v_MOV'],v['rho_O2'])):
    I=pi/64*(d/1e3)**4; ml=8600*pi/4*(d/1e3)**2+rho*pi/4*(d/1e3)**2; fn=3.516/2/pi*math.sqrt(180e9*I/ml)/(L/1e3)**2; fs=.22*V/(d/1e3); s_=1.2*.5*rho*V*V*d/1e3*(L/1e3)**2/2/(pi/32*(d/1e3)**3)/1e6; say(f'{s}: {d} mm sheath standing {L:.0f} mm in the stream: sheds at {fs:.0f} Hz, rings at {fn:.0f} Hz, ratio {fs/fn:.2f}; steady bending {s_:.0f} MPa')
for s,c in (('liquid oxygen',1100.),('warm methane',700.),('oxygen-rich gas',v['T_opb'] and snd['O'])): say(f'sense line 0.4 m filled with {s}: first quarter wave {c/4/.4:.0f} Hz')
# ---------------------------------------------------------------- M1 gases
head('M1','what the metals breathe')
g_=T.Gas; 
try:
    import build_numbers as b; R_,vv,S_=b.compute(); x=S_['cycle']['gF'].x; xo=S_['cycle']['gO'].x
    say('methane-rich gas, mole shares: '+', '.join(f'{k} {a*100:.1f} %' for k,a in sorted(x.items(),key=lambda z:-z[1]) if a>1e-3)); say(f"   hydrogen partial pressure {x['H2']*v['p_F7']:.1f} bar before the turbine, {x['H2']*v['p_F8']:.1f} after; carbon monoxide {x['CO']*v['p_F8']:.1f} bar"); say('oxygen-rich gas: '+', '.join(f'{k} {a*100:.1f} %' for k,a in sorted(xo.items(),key=lambda z:-z[1]) if a>1e-3))
except Exception as e: say('gas composition not available',e)
