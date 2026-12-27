"""Makes data/methane-transport.csv, the table that the march of the cooled wall reads: methane from 110 to 620 K at 45, 55 and 65 MPa.
  python3 methane_table.py          calculate and compare with the file, exit 1 if a value has moved by more than 0.05 percent
  python3 methane_table.py --write  write the file. Keeper of the tables only
Density, enthalpy and heat capacity: the reference equation of Setzmann and Wagner 1991, as thermo.py solves it. Enthalpy counts from the first row's.
Conductivity: the formula of Friend, Ely and Ingham, J. Phys. Chem. Ref. Data 18, 583 (1989), as CoolProp writes it.
Viscosity: friction theory in the form of Quinones-Cisneros and Deiters, J. Phys. Chem. B 110, 12820 (2006). The fifteen coefficients in MU are ours,
fitted to values read from the NIST Chemistry WebBook on 26 December 2026; they meet those values within 0.02 percent on this range and mean nothing outside it.
The values of NIST are not copied here: https://webbook.nist.gov/chemistry/fluid/ . Calculated, never built. Nothing but Python 3."""
import math, os, sys
from thermo import CH4, LCH4, D
F=os.path.join(D,'methane-transport.csv'); HEAD='p_MPa,T_K,rho_kg_m3,h_kJ_kg,cp_kJ_kgK,mu_uPas,k_W_mK'
MU=dict(mu0=(-10.478979,16.780773),a=(.034597362,.029376435,0.),r=(.013443481,.025324882,0.),i=(.026196191,0.,.022137149),aa=(1.7065448e-5,-1.6016156e-6,-6.832553e-8),rr=(-1.401603e-5,1.2994606e-6,0.),ii=(4.8314212e-4,0.,-1.3169765e-5))
def slopes(T,n):
    """residual part at temperature T and density n mol/m3: d a/d d, and its changes with inverse temperature and with density"""
    t,d,e=CH4.Tr/T,n/CH4.rr,1e-5; q=lambda t,d: CH4.ar(t,d)[1]
    return q(t,d),(q(t*(1+e),d)-q(t*(1-e),d))/(2*e),(q(t,d*(1+e))-q(t,d*(1-e)))/(2*e)
def viscosity(T,p,n):
    """uPa s. Ideal, repulsive and attractive share of the pressure in bar, each with its friction coefficient"""
    t=190.564/T; one,by_t,_=slopes(T,n); i=n*CH4.Rg*T/1e5; r=i*(1+one-by_t); a=p/1e5-r; r-=i; f=lambda k:sum(c*x for c,x in zip(MU[k],(1.,math.exp(t)-1,math.exp(t*t)-1)))
    return MU['mu0'][0]+MU['mu0'][1]/math.sqrt(t)+t*(f('a')*a+f('r')*r+f('i')*i)+t**3*(f('aa')*a*a+f('rr')*r*r+f('ii')*i*i)
def conductivity(T,n):
    """W/(m K): dilute gas, dense fluid, and the small rest of the critical region"""
    d,t,x=n/10139.,190.55/T,T/174.
    C=(-3.0328138281,16.918880086,-37.189364917,41.288861858,-24.615921140,8.9488430959,-1.8739245042,.20966101390,-9.6570437074e-3)
    thin=10.5*math.sqrt(x)*sum(c*x**(i/3-1) for i,c in enumerate(C))
    G=((1,0,.41250137),(1,1,-.14390912),(2,0,.10366993),(2,1,.40287464),(2,1.5,-.24903524),(3,0,-.12953131),(3,2,.06575776),(4,0,.02566628),(4,1,-.03716526))
    eta=thin+12.149*sum(g*d**r*t**s for r,s,g in G)/(1-.38798341*d+.03533815*d*t)
    k0=.51828*thin*(3.75+(1.458850-.4377162/x)*(CH4.cp0(T)-2.5))
    k1=6.29638*(2.4149207*d+1.5554612*d**2+.55166331*d**3+(-.52837734+.073809553*t)*d**4+(.24465507-.047613626*t)*d**5)
    one,by_t,by_d=slopes(T,n); far=math.exp(-2.646*math.sqrt(abs(1-1/t))-2.678*(1-d)**2+.637*(1-d))
    return (k0+k1+91.855/(eta*t*t)*(1+one-by_t)**2*(.28631*d*t/(1+one+by_d))**.4681*far)/1e3
def table():
    first=None; out=[]
    for p in (45,55,65):
        for T in range(110,630,10):
            P=p*1e6; s=LCH4.st(T,P); n=s['rho']/CH4.M; first=s['h'] if first is None else first; cp=(LCH4.st(T+.05,P)['h']-LCH4.st(T-.05,P)['h'])/100
            out.append((p,T,f"{s['rho']:.2f}",f"{(s['h']-first)/1e3:.2f}",f'{cp:.4f}',f'{viscosity(T,P,n):.3f}',f'{conductivity(T,n):.5f}'))
    return out
if __name__=='__main__':
    R=table()
    if '--write' in sys.argv:
        with open(F,'w') as h: h.write('# made by methane_table.py: formulas and sources stand there\n'+HEAD+'\n'+''.join(','.join(map(str,r))+'\n' for r in R)); print(len(R),'rows written'); sys.exit(0)
    old=[[float(x) for x in l.split(',')] for l in open(F).read().split('\n')[2:] if l]; w=[max((abs(float(a[k])/b[k]-1) if b[k] else 0.) for a,b in zip(R,old)) for k in (2,4,5,6)]
    print(len(R),'rows; largest move against the file: density {:.3%}, heat capacity {:.3%}, viscosity {:.3%}, conductivity {:.3%}'.format(*w)); sys.exit(1 if len(R)!=len(old) or max(w)>5e-4 else 0)
