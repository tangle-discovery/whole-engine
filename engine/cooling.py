"""Chamber and bell contour, hot-gas heat and the cooled wall: a one-dimensional march of the methane from the exit ring to the injector.
Hot side: Bartz in enthalpy form with a stated correction. Cold side: Gnielinski with roughness, property ratio, fin efficiency.
Calculated, never built. The fuel-rich layer decays from the face by an entrainment law.
Good to about 25 % on throat heat (codes disagree by that much); every correction is a master number."""
import math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from thermo import LCH4, D
T_=[[float(x) for x in l.split(',')] for l in open(D+'/methane-transport.csv').read().split('\n')[2:] if l]
P_=sorted({r[0] for r in T_}); TAB={p:[r for r in T_ if r[0]==p] for p in P_}
def prop(T,p):
    def at(P):
        t=TAB[P]; i=max(0,min(len(t)-2,int((T-t[0][1])/10))); f=(T-t[i][1])/10; return [t[i][k]*(1-f)+t[i+1][k]*f for k in range(2,7)]
    q=p/1e6; a,b=(P_[0],P_[1]) if q<P_[1] else (P_[1],P_[2]); g=(q-a)/(b-a); A,B=at(a),at(b)
    v=[A[k]*(1-g)+B[k]*g for k in range(5)]; return dict(rho=v[0],h=v[1]*1e3,cp=v[2]*1e3,mu=v[3]*1e-6,k=v[4])
def bez(P0,P1,P2,n): return [((1-t)**2*P0[0]+2*t*(1-t)*P1[0]+t*t*P2[0],(1-t)**2*P0[1]+2*t*(1-t)*P1[1]+t*t*P2[1]) for t in [i/n for i in range(n+1)]]
def contour(m,n=60):
    """Hot-wall contour, list of (z, r) in mm; z = 0 at the injector face, throat at -L_ct, exit at -(L_ct + L_bell)."""
    Rt=m['D_t']/2; Rc=Rt*math.sqrt(m['CR']); R1=m['k_R1']*Rt; Ru=m['k_Ru']*Rt; Rd=m['k_Rd']*Rt; b=math.radians(m['beta_conv']); tn=math.radians(m['theta_n']); te=math.radians(m['theta_e'])
    # from the throat upstream: arc Ru to angle b, straight, arc R1, barrel
    x2=Ru*math.sin(b); r2=Rt+Ru*(1-math.cos(b)); r3=Rc-R1*(1-math.cos(b)); x3=x2+(r3-r2)/math.tan(b); x4=x3+R1*math.sin(b)
    At=math.pi*Rt*Rt; up=[(0.,Rt)]
    for i in range(1,21): a=b*i/20; up.append((Ru*math.sin(a),Rt+Ru*(1-math.cos(a))))
    for i in range(1,11): f=i/10; up.append((x2+(x3-x2)*f,r2+(r3-r2)*f))
    for i in range(1,21): a=b*(1-i/20); up.append((x4-R1*math.sin(a),Rc-R1*(1-math.cos(a))))
    V=sum(math.pi*(p[1]**2+p[1]*q[1]+q[1]**2)/3*(q[0]-p[0]) for p,q in zip(up,up[1:])); Lb=(m['Lstar']*1000*At-V)/(math.pi*Rc*Rc); Lct=x4+Lb
    pts=[(0.,Rc)]+[(-Lb*i/20,Rc) for i in range(1,20)]+[(-(Lct-x),r) for x,r in reversed(up)]
    for i in range(1,11): a=tn*i/10; pts.append((-(Lct+Rd*math.sin(a)),Rt+Rd*(1-math.cos(a))))
    Re=Rt*math.sqrt(m['eps']); Ln=m['k_bell']*(math.sqrt(m['eps'])-1)*Rt/math.tan(math.radians(15))
    N=(Rd*math.sin(tn),Rt+Rd*(1-math.cos(tn))); E=(Ln,Re); m1,m2=math.tan(tn),math.tan(te); c1,c2=N[1]-m1*N[0],E[1]-m2*E[0]; Q=((c2-c1)/(m1-m2),(m1*c2-m2*c1)/(m1-m2))
    pts+=[(-(Lct+x),r) for x,r in bez(N,Q,E,n)[1:]]
    return dict(pts=pts,Lct=Lct,Lbarrel=Lb,Ln=Ln,Rc=Rc,Rt=Rt,Re=Re,Q=Q,N=N)
def z_at_eps(c,eps):
    R=c['Rt']*math.sqrt(eps); 
    for (z0,r0),(z1,r1) in zip(c['pts'],c['pts'][1:]):
        if z1<-c['Lct'] and r0<=R<=r1: f=(R-r0)/(r1-r0); return z0+(z1-z0)*f
def chan(m,z,r,c):
    """Channel count, width, height, hot wall and coolant-side metal at one station (mm)."""
    Zj=c['zj']
    if z>Zj:            # copper liner: rib-heavy at the throat, wider toward both ends
        n=int(m['N_ch']); pitch=2*math.pi*(r+m['t_hw'])/n; w=min(m['w_ch_max'],pitch-m['w_rib_min'])
        f=min(1,max(0,abs(z+c['Lct'])-m['L_flat'])/m['L_ramp']); h=m['h_ch_t']+(m['h_ch_c']-m['h_ch_t'])*f; t=m['t_hw']+(m['t_hw_c']-m['t_hw'])*f; k=m['k_cu']
    else:
        n=int(m['N_ch_bell']); pitch=2*math.pi*(r+m['t_hw_bell'])/n; w=min(m['w_bell_max'],pitch-m['w_rib_bell']); f=(z-Zj)/(-(c['Lct']+c['Ln'])-Zj); h=m['h_bell_top']+(m['h_bell_bot']-m['h_bell_top'])*f; s=Zj-z; t=m['t_hw_bell']+(m['t_bell_mid']-m['t_hw_bell'])*min(1,s/150)+(m['t_bell_lip']-m['t_bell_mid'])*max(0,min(1,(s-150)/((c['Lct']+c['Ln']+Zj)-150))); k=m['k_625']
    return n,w,h,t,k,pitch
def march(m,c,mff,p_in,h_in,Haw,Hw800,cp_w,T0,gam=1.16):
    """Returns stations from the exit ring to the injector. Haw..: recovery enthalpy and gas enthalpy at an 800 K wall, J/kg, frozen composition."""
    pts=c['pts'][::-1]; At=math.pi*(m['D_t']/2000)**2; G_t=m['mdot']/At; Dt=m['D_t']/1000; rc=.5*(m['k_Ru']+m['k_Rd'])*Dt/2
    p=p_in; h=h_in; T=LCH4.find('h',h,p,150.)['T']; out=[]; Q=0.; Tw=700.
    base=.026*m['mu_g']**.2/m['Pr_g']**.6/Dt**.2*(Dt/rc)**.1*m['k_bartz']
    for (z0,r0),(z1,r1) in zip(pts,pts[1:]):
        z,r=(z0+z1)/2,(r0+r1)/2; ds=math.hypot(z1-z0,r1-r0)/1000; A=math.pi*(r/1000)**2; ar=A/At; sup=z<-c['Lct']
        M=1.
        if ar>1.0005:
            lo,hi=(1.,8.) if sup else (.01,1.)
            for _ in range(40):
                M=(lo+hi)/2; e=(1/M)*((2/(gam+1))*(1+(gam-1)/2*M*M))**((gam+1)/(2*(gam-1)))
                if (e>ar)==sup: hi=M
                else: lo=M
        n,w,hh,t,k,pitch=chan(m,z,r,c); q_=prop(T,p); wa,ha=w/1e3,hh/1e3; Ac=wa*ha; Dh=2*wa*ha/(wa+ha); G=mff/n/Ac; Re=G*Dh/q_['mu']; Pr=q_['cp']*q_['mu']/q_['k']
        ks=(m['ks_ch'] if z>c['zj'] else m['ks_bell'])*1e-6; f=(-1.8*math.log10((ks/Dh/3.7)**1.11+6.9/Re))**-2; fs=(.79*math.log(Re)-1.64)**-2
        Nu=(fs/8)*(Re-1000)*Pr/(1+12.7*math.sqrt(fs/8)*(Pr**(2/3)-1))*min(2.5,(f/fs)**(.68*Pr**.215))
        rib=(pitch-w)/1e3; hb=start=max(0,1-(-z)/m['L_release']) if not sup else 0
        for _ in range(12):
            s=(.5*Tw/T0*(1+(gam-1)/2*M*M)+.5)**-.68*(1+(gam-1)/2*M*M)**-.12
            g=base*G_t**.8*(1/ar)**.9*s*(1-.55*start)
            eff=1/(1+m['k_film']*max(1.,-z)**.8*.03/m['f_film']) if m['f_film']>0 else 0.
            q=g*((Haw-Hw800)-cp_w*(Tw-800))*(1-eff)*(1+(m['q_rad'] if not sup else 0))
            Twc=Tw-q*t/1e3/k; pw=prop(max(105,min(615,Twc)),p); hc=Nu*q_['k']/Dh*(pw['rho']/q_['rho'])**.3*(max(.5,((pw['h']-q_['h'])/(Twc-T))/q_['cp']) if Twc>T+5 else 1)**.4
            mm=math.sqrt(2*hc/(k*rib)); eta=math.tanh(mm*ha)/(mm*ha); Awet=wa+2*ha*eta
            Tn=T+q*pitch/1e3/(hc*Awet)+q*t/1e3/k; Tw+=.6*(Tn-Tw)
        dA=2*math.pi*r/1e3*ds; dQ=q*dA; Q+=dQ; h+=dQ/mff; v=G/q_['rho']; dp=f*ds/Dh*G*G/2/q_['rho']; T2=LCH4.find('h',h,p-dp,T+2)['T']; r2=prop(T2,p-dp)['rho']; dp+=G*G*(1/r2-1/q_['rho'])*1.0; p-=max(dp,-2e5)
        out.append(dict(z=z,r=r,ar=ar,M=M,q=q/1e6,Twg=Tw,Twc=Twc,Tb=T,p=p/1e5,v=v,w=w,h=hh,rib=rib*1e3,hc=hc,Q=Q/1e6,Re=Re,n=n,t=t)); T=T2
    return out
