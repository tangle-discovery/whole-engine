"""Fluid states for the full-flow engine. Plain Python, no packages.
Pure oxygen and methane: reference Helmholtz equations (coefficients from the open CoolProp fluid files in data/).
Preburner and chamber gases: chemical equilibrium of an ideal mixture (polynomials of GRI-Mech 3.0, data/gases.csv) plus a real-gas
residual by one-fluid corresponding states on oxygen (oxygen-rich gas) or methane (fuel-rich gas).
All enthalpies are J/kg on the common basis 'elements at 298.15 K = 0', so pump, jacket, burner and chamber add up."""
import json, math, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data'); R=8.314462618; ATM=101325.0
W={'C':12.011,'H':1.008,'O':15.999}
def _load():
    """gas -> its atoms, seven coefficients above 1000 K, seven below"""
    L=[l.split(',') for l in open(D+'/gases.csv').read().split('\n')[2:] if l]
    return {l[0]:({e:int(n) for e,n in zip('CHO',l[1:4]) if n!='0'},[float(x) for x in l[11:18]],[float(x) for x in l[4:11]]) for l in L}
SP=_load(); MW={k:sum(W[e]*c for e,c in v[0].items())/1000 for k,v in SP.items()}
def hs(n,T):
    a=SP[n][1] if T>1000 else SP[n][2]
    return ((a[0]+a[1]*T/2+a[2]*T*T/3+a[3]*T**3/4+a[4]*T**4/5+a[5]/T)*R*T,(a[0]*math.log(T)+a[1]*T+a[2]*T*T/2+a[3]*T**3/3+a[4]*T**4/4+a[6])*R,(a[0]+a[1]*T+a[2]*T*T+a[3]*T**3+a[4]*T**4)*R)
def lin(A,b):
    n=len(b); M=[r[:]+[b[i]] for i,r in enumerate(A)]
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(M[k][i])); M[i],M[p]=M[p],M[i]
        for k in range(i+1,n):
            f=M[k][i]/M[i][i]
            for j in range(i,n+1): M[k][j]-=f*M[i][j]
    x=[0]*n
    for i in reversed(range(n)): x[i]=(M[i][n]-sum(M[i][j]*x[j] for j in range(i+1,n)))/M[i][i]
    return x
class Helm:
    def __init__(s,f,name):
        d=json.load(open(D+'/'+f)); e=d['EOS'][0]; s.e=e; r=e['STATES']['reducing']; s.Tr=r['T']; s.rr=r['rhomolar']; s.M=e['molar_mass']; s.name=name; s.Rg=e['gas_constant']
        c=d['STATES']['critical']; s.Tc=c['T']; s.pc=c['p']; s.rc=c['rhomolar']; s.anc=d['ANCILLARIES']['pS']; s.terms=[]
        for b in e['alphar']:
            for i in range(len(b['n'])):
                if b['type']=='ResidualHelmholtzPower': s.terms.append((0,b['n'][i],b['d'][i],b['t'][i],b['l'][i],0,0,0))
                elif b['type']=='ResidualHelmholtzGaussian': s.terms.append((1,b['n'][i],b['d'][i],b['t'][i],b['eta'][i],b['epsilon'][i],b['beta'][i],b['gamma'][i]))
                else: raise SystemExit(b['type'])
        # ideal part anchored to the NASA value at 298.15 K, 1 atm; cp0 from the reference equation, integrated on a fine grid
        h,S,_=hs(name,298.15); s.g=[]; dT=2.0; T=40.0; n=int((1400-40)/dT)
        cp=[s.cp0(40+dT*i)*R for i in range(n+1)]; H=[0.]; SS=[0.]
        for i in range(n): H.append(H[-1]+dT*(cp[i]+cp[i+1])/2); a=40+dT*i; SS.append(SS[-1]+(cp[i]+cp[i+1])/2*math.log((a+dT)/a))
        s.dT=dT; s.H=H; s.SS=SS; s.h0=0; s.s0=0; a,b=s.ideal(298.15); s.h0=h-a; s.s0=S-b
    def cp0(s,T):
        c=1.0
        for b in s.e['alpha0']:
            k=b['type']
            if k=='IdealGasHelmholtzLogTau': c+=b['a']
            elif k=='IdealGasHelmholtzPlanckEinstein':
                for n,t in zip(b['n'],b['t']): x=t*s.Tr/T; c+=n*x*x*math.exp(-x)/(1-math.exp(-x))**2
            elif k=='IdealGasHelmholtzPlanckEinsteinFunctionT':
                for n,v in zip(b['n'],b['v']): x=v/T; c+=n*x*x*math.exp(-x)/(1-math.exp(-x))**2
            elif k=='IdealGasHelmholtzPlanckEinsteinGeneralized':
                for n,t,cc,dd in zip(b['n'],b['t'],b['c'],b['d']): z=t*s.Tr/T; x=math.exp(z); c+=-n*z*z*cc*dd*x/(cc+dd*x)**2
            elif k=='IdealGasHelmholtzPower':
                for n,t in zip(b['n'],b['t']): c+=-n*t*(t-1)*(s.Tr/T)**t
        return c
    def ideal(s,T):
        x=(T-40)/s.dT; i=max(0,min(int(x),len(s.H)-2)); f=x-i; return s.H[i]*(1-f)+s.H[i+1]*f+s.h0, s.SS[i]*(1-f)+s.SS[i+1]*f+s.s0
    def ar(s,tau,de):
        A=D1=T1=0.; lt=math.log(tau); ld=math.log(de)
        for k,n,d,t,a,ep,be,ga in s.terms:
            if k==0:
                q=a*de**a if a else 0.; f=n*math.exp(d*ld+t*lt-(de**a if a else 0.)); A+=f; D1+=f*(d-q); T1+=f*t
            else:
                f=n*math.exp(d*ld+t*lt-a*(de-ep)**2-be*(tau-ga)**2); A+=f; D1+=f*(d-2*a*de*(de-ep)); T1+=f*(t-2*be*tau*(tau-ga))
        return A,D1,T1        # alpha_r, delta*d/ddelta, tau*d/dtau
    def psat(s,T):
        a=s.anc; Tr=a['T_r']; th=1-T/Tr; q=sum(n*th**t for n,t in zip(a['n'],a['t'])); return a['reducing_value']*math.exp((Tr/T if a.get('using_tau_r',True) else 1)*q)
O2=Helm('Oxygen.json','O2'); CH4=Helm('Methane.json','CH4')
CRIT={'O2':(154.6,7.34e-5),'CH4':(190.56,9.86e-5),'H2':(33.1,6.5e-5),'H2O':(647.1,5.6e-5),'CO':(132.9,9.3e-5),'CO2':(304.1,9.4e-5),'OH':(400.,5e-5),'H':(33.,5e-5),'O':(154.,5e-5),'HO2':(500.,8e-5)}
class Gas:
    """Mixture of fixed composition n (mol per kg). ref: fluid lending the residual; None = ideal gas."""
    def __init__(s,n,ref=None):
        s.n={k:v for k,v in n.items() if v>1e-12}; s.N=sum(s.n.values()); s.ref=ref; s.x={k:v/s.N for k,v in s.n.items()}
        s.pure=ref if ref and len(s.n)==1 else None
        if ref:
            K=list(s.x); V=lambda a,b:((CRIT[a][1]**(1/3)+CRIT[b][1]**(1/3))/2)**3
            s.Vc=sum(s.x[a]*s.x[b]*V(a,b) for a in K for b in K); s.Tc=sum(s.x[a]*s.x[b]*V(a,b)*math.sqrt(CRIT[a][0]*CRIT[b][0]) for a in K for b in K)/s.Vc
            if s.pure: s.Vc=1/ref.rr; s.Tc=ref.Tr
    def _res(s,T,r): return s.ref.ar(s.ref.Tr/(T*s.ref.Tc/s.Tc) if not s.pure else s.ref.Tr/T, r*s.Vc)
    def rho(s,T,p):       # molar density
        if not s.ref: return p/(R*T)
        r=p/(R*T); lo,hi=1e-6/s.Vc,3.4/s.Vc
        P=lambda r:r*R*T*(1+s._res(T,r)[1])
        if T<s.Tc:
            hi=3.6/s.Vc; lo=(2.25 if T<.8*s.Tc else 1.0)/s.Vc
        fl,fh=P(lo)-p,P(hi)-p; a,fa,b,fb=lo,fl,hi,fh; sd=0
        for _ in range(60):            # Illinois false position on a bracketed branch
            c=(a*fb-b*fa)/(fb-fa) if fb!=fa else (a+b)/2; fc=P(c)-p
            if abs(fc)<1e-9*p or b-a<1e-11*c: return c
            if fc>0:
                b,fb=c,fc
                if sd==1: fa/=2
                sd=1
            else:
                a,fa=c,fc
                if sd==-1: fb/=2
                sd=-1
        lo,hi=a,b
        return (lo+hi)/2
    def st(s,T,p):
        if s.pure: h,S=s.pure.ideal(T); h*=s.N; S*=s.N
        else: q=[hs(k,T) for k in s.n]; h=sum(v*a[0] for v,a in zip(s.n.values(),q)); S=sum(v*(a[1]-R*math.log(s.x[k])) for (k,v),a in zip(s.n.items(),q))
        r=s.rho(T,p)
        if s.ref: A,D1,T1=s._res(T,r); h+=s.N*R*T*(T1+D1); S+=s.N*R*(T1-A)
        S-=s.N*R*math.log(r*R*T/ATM); return dict(T=T,p=p,h=h,s=S,rho=r/s.N,Z=p/(r*R*T))
    def cp(s,T,p): return (s.st(T*1.002,p)['h']-s.st(T*.998,p)['h'])/(.004*T)
    def find(s,key,val,p,T0=None):
        T=T0 or 500.; lo,hi=60.,5000.
        a=s.st(T,p)
        for _ in range(60):
            b=s.st(T*1.0005,p); d=(b[key]-a[key])/(T*.0005); 
            if a[key]>val: hi=min(hi,T)
            else: lo=max(lo,T)
            Tn=T-(a[key]-val)/d
            if not lo<Tn<hi: Tn=(lo+hi)/2
            if abs(Tn-T)<1e-7*T: return s.st(Tn,p)
            T=Tn; a=s.st(T,p)
        return a
LOX=Gas({'O2':1/MW['O2']},O2); LCH4=Gas({'CH4':1/MW['CH4']},CH4)
SPC=['CH4','CO','CO2','H2','H2O','H','O','O2','OH','HO2']
class Eq:
    """Equilibrium composition by element potentials, per kg of propellant at mixture ratio of (oxygen over methane)."""
    def __init__(s,of):
        mf=1/(1+of); s.names=SPC; nf=mf/MW['CH4']; no=of*mf/MW['O2']; s.b={'C':nf,'H':4*nf,'O':2*no}; s.a=[[SP[k][0].get(e,0) for e in s.b] for k in SPC]
        t=sum(s.b.values())/2; s.x0=[math.log(t/len(SPC))]*len(SPC); s.N0=math.log(t); s.of=of
    def tp(s,T,p):
        g=[]
        for k in s.names: h,S,_=hs(k,T); g.append((h-T*S)/(R*T))
        x=s.x0[:]; LN=s.N0; E=list(s.b); m=len(E)
        for it in range(400):
            n=[math.exp(v) for v in x]; N=math.exp(LN); lp=math.log(p/ATM); mu=[g[i]+x[i]-LN+lp for i in range(len(n))]
            A=[[sum(s.a[i][j]*s.a[i][k]*n[i] for i in range(len(n))) for k in range(m)]+[sum(s.a[i][j]*n[i] for i in range(len(n)))] for j in range(m)]
            r=[s.b[E[j]]-sum(s.a[i][j]*n[i] for i in range(len(n)))+sum(s.a[i][j]*n[i]*mu[i] for i in range(len(n))) for j in range(m)]
            A.append([sum(s.a[i][k]*n[i] for i in range(len(n))) for k in range(m)]+[sum(n)-N]); r.append(N-sum(n)+sum(n[i]*mu[i] for i in range(len(n))))
            y=lin(A,r); dN=y[-1]; d=[sum(s.a[i][k]*y[k] for k in range(m))+dN-mu[i] for i in range(len(n))]
            big=max([5*abs(dN)]+[abs(v) for i,v in enumerate(d) if x[i]-LN>-18.4]); f=min(1,2/big if big>0 else 1)
            for i,v in enumerate(d):
                if x[i]-LN<=-18.4 and v>0 and v!=dN: f=min(f,abs((-x[i]+LN-9.2103)/(v-dN)))
            x=[max(x[i]+f*d[i],-90) for i in range(len(n))]; LN+=f*dN
            if big<1e-10: break
        s.x0=x; s.N0=LN; return dict(zip(s.names,[math.exp(v) for v in x]))
    def find(s,key,val,p,ref=None,T0=1000.):
        lo,hi=300.,5200.; T=T0; f=lambda T: Gas(s.tp(T,p),ref); T1=d1=None
        for _ in range(80):
            g=f(T); q=g.st(T,p); d=q[key]-val
            if d>0: hi=T
            else: lo=T
            k=(d-d1)/(T-T1) if T1 is not None and T!=T1 else 0                  # the true slope, dissociation included, from the last two points
            if k<=0: k=1.25*g.cp(T,p)/(1 if key=='h' else T)                    # first step only: with the frozen heat alone the steps swung to and fro at some mixture ratios and never settled
            T1,d1=T,d; Tn=T-d/k
            if not lo<=Tn<=hi: Tn=(lo+hi)/2
            if abs(Tn-T)<1e-6*T or hi-lo<1e-4: break
            T=Tn
        else: raise ArithmeticError(f'equilibrium not found: {key} {val:g} at {p:g} Pa')
        g=f(Tn); return g,g.st(Tn,p)
if __name__=='__main__':
    print('LOX 90.19 K 8 bar',LOX.st(90.19,8e5),O2.psat(90.19)); print('CH4 300 K 100 bar',LCH4.st(300,1e7)); print('CH4 111.67',LCH4.st(111.67,6e5),CH4.psat(111.67))
    a=LCH4.st(120,55e6);b=LCH4.st(620,55e6);print('dh 120..620 K 55 MPa kJ/kg',(b['h']-a['h'])/1e3,'NIST',1756.5-113.87,'rho',a['rho'],b['rho'],'NIST 450.79 140.04')
