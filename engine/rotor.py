"""First look at both rotors: undamped forward synchronous critical speeds from a Timoshenko beam with discs on springs.
Reads the same shared sizes as the solids. A screening model: no seal damping, no housing flexibility. It cannot pass or fail a rotor: that is the log decrement of
turbopumps.py T8 and proof_sums.py bush, two separate programs. Calculated, never built. Nothing but Python 3, so the whole table solves without a package.
  python3 rotor.py        critical-speed map of both shafts against support stiffness"""
import math
E_={'K500':(179e9,66e9,8440.),'IN718':(200e9,77e9,8190.)}
def beam(stations,discs,springs,metal,n=60):
    """stations: [(z mm, outside diameter mm, bore mm)] piecewise constant from each z to the next; discs: [(z, kg, Ip, Id kg m2)];
    springs: [(z, N/m)]. Returns the four lowest critical speeds in rpm, their mode shapes and the stations z.
    Each node moves and tilts, and touches only its neighbours. Eliminating K - s M node by node leaves 2 by 2 blocks; the negative ones
    count the critical speeds below sqrt(s) (Sylvester), so halving finds each speed without a package for eigenvalues."""
    E,G,rho=E_[metal]; z0,z1=stations[0][0],stations[-1][0]; zs=sorted({round(z0+(z1-z0)*i/n,3) for i in range(n+1)}|{float(s[0]) for s in stations}|{float(d[0]) for d in discs}|{float(s[0]) for s in springs})
    N=len(zs); K,M=([[0.]*7 for _ in range(N)] for _ in 'KM')                  # per node: 00 01 11 of its own block, then 00 01 10 11 of the block to the next node
    for i in range(N-1):
        l=(zs[i+1]-zs[i])/1e3; mid=(zs[i]+zs[i+1])/2; s=[q for q in stations if q[0]<=mid][-1]; do,di=s[1]/1e3,s[2]/1e3
        A=math.pi/4*(do**2-di**2); I=math.pi/64*(do**4-di**4); ph=12*E*I/(.89*G*A*l*l); c=E*I/((1+ph)*l**3); a=rho*A*l/420; r=rho*I/(30*l)
        # own block of this node, own block of the next, block between them; the mass less the rotary inertia: (Id - Ip) = -Id for a slim shaft in forward synchronous whirl
        for X,p,q,o in ((K,(12*c,6*l*c,(4+ph)*l*l*c),(12*c,-6*l*c,(4+ph)*l*l*c),(-12*c,6*l*c,-6*l*c,(2-ph)*l*l*c)),
                        (M,(156*a-36*r,22*l*a-3*l*r,4*l*l*(a-r)),(156*a-36*r,-22*l*a+3*l*r,4*l*l*(a-r)),(54*a+36*r,-13*l*a-3*l*r,13*l*a+3*l*r,l*l*(r-3*a)))):
            for j in range(3): X[i][j]+=p[j]; X[i+1][j]+=q[j]
            X[i][3:]=o
    at=lambda z:zs.index(float(z))
    for z,kg,Ip,Id in discs: M[at(z)][0]+=kg; M[at(z)][2]+=Id-Ip
    for z,k in springs: K[at(z)][0]+=k
    def go(rpm,b=None):
        """how many critical speeds lie below rpm; with b, the answer x of (K - s M) x = b as well"""
        s=(rpm*math.pi/30)**2; T=[[k-s*m for k,m in zip(p,q)] for p,q in zip(K,M)]; below=0; y=[]; u=v=w=f=g=0.
        for i,(a,h,d,p,q,r,t) in enumerate(T):
            a-=u; h-=v; d-=w; e=a*d-h*h; below+=1 if e<0 else 2 if a+d<0 else 0; T[i]=(a,h,d,e,p,q,r,t)
            if b: f,g=b[2*i]-f,b[2*i+1]-g; y.append((f,g)); x0,x1=(d*f-h*g)/e,(a*g-h*f)/e; f,g=p*x0+r*x1,q*x0+t*x1
            p0,p1,q0,q1=(d*p-h*r)/e,(a*r-h*p)/e,(d*q-h*t)/e,(a*t-h*q)/e; u,v,w=p*p0+r*p1,p*q0+r*q1,q*q0+t*q1
        if not b: return below
        x=[]; c0=c1=0.
        for (a,h,d,e,p,q,r,t),(f,g) in zip(reversed(T),reversed(y)): f-=p*c0+q*c1; g-=r*c0+t*c1; c0,c1=(d*f-h*g)/e,(a*g-h*f)/e; x+=[c1,c0]
        return x[::-1]
    speeds=[]; shapes=[]; hi=1e3
    for k in range(1,5):
        lo=speeds[-1] if speeds else 0.
        while go(hi)<k: hi*=2
        top=hi
        while top-lo>1e-9*top: mid=(lo+top)/2; lo,top=(lo,mid) if go(mid)>=k else (mid,top)
        speeds.append(top); b=[1.+.01*i for i in range(2*N)]
        for _ in range(3): b=go(top*(1+1e-7),b); big=max(map(abs,b)); b=[q/big for q in b]
        shapes.append(b[::2])
    return speeds,shapes,zs
def disc(kg,D): return kg,kg*(D/1e3)**2/8,kg*(D/1e3)**2/16*1.15
def rotors(v,kbO=None,kbF=None,seals=1.):
    """v: dict of numbers.csv values. kb: stiffness of each bearing support, N/m. seals scales the Lomakin stiffness of the wear rings."""
    kbO=kbO or v['k_sup_O']*1e6; kbF=kbF or v['k_sup_F']*1e6; ks=lambda x:max(1.,seals*v[x]*1e6)
    O=dict(stations=[(v['z_ind_O_LE'],v['d_hub_ind_O'],v['d_bore_O']),(v['z_imp_O']-v['b_hub_O']/2,v['d_shaft_O'],v['d_bore_O']),(v['z_brg_O_TE']+15,v.get('d_hs_O',v['d_shaft_O']+6),v['d_bore_O']),(v['z_disc_O'],0,0)],
      discs=[((v['z_ind_O_LE']+v['z_ind_O_TE'])/2,*disc(v['kg_ind_O'],v['D_ind_O']*.6)),(v['z_imp_O'],*disc(v['kg_imp_O'],v['D2_O']*.8)),(v['z_disc_O'],*disc(v['kg_disc_O'],2*v['r_hub_t_O']*.9))],
      springs=[(v['z_brg_O_PE'],kbO),(v['z_brg_O_TE'],kbO),(v['z_imp_O']-v['b_hub_O']/2,ks('k_seal_O'))],metal='K500')
    F=dict(stations=[(v['z_ind_F_LE'],v['d_hub_ind_F'],v['d_bore_F']),(v['z_imp1_F']-v['b_hub_F']/2,v['d_shaft_F'],v['d_bore_F']),(v['z_brg_F_TE']+12,v.get('d_hs_F',v['d_shaft_F']+6),v['d_bore_F']),(v['z_disc1_F'],0,0)],
      discs=[((v['z_ind_F_LE']+v['z_ind_F_TE'])/2,*disc(v['kg_ind_F'],v['D_ind_F']*.6)),(v['z_imp1_F'],*disc(v['kg_imp_F'],v['D2_F']*.8)),(v['z_imp2_F'],*disc(v['kg_imp_F'],v['D2_F']*.8)),(v['z_disc2_F'],*disc(v['kg_disc_F'],2*v['r_hub_t_F']*.9)),(v['z_disc1_F'],*disc(v['kg_disc_F'],2*v['r_hub_t_F']*.9))],
      springs=[(v['z_brg_F_PE'],kbF),(v['z_brg_F_TE'],kbF),(v['z_imp1_F']-v['b_hub_F']/2,ks('k_seal_F')),(v['z_imp2_F']-v['b_hub_F']/2,ks('k_seal_F'))],metal='IN718')
    return O,F
if __name__=='__main__':
    from build_numbers import values
    v=values(); O,F=rotors(v)
    print('shared supports and wear-ring stiffness: oxygen rotor',[round(x) for x in beam(**O)[0][:3]],'runs at',v['N_O'],'| methane rotor',[round(x) for x in beam(**F)[0][:3]],'runs at',v['N_F'])
    print('bearing support MN/m | wear-ring stiffness x | oxygen rotor rpm | methane rotor rpm')
    for k in (50,80,110,150,200,400):
        for q in (0.,1.,2.):
            O,F=rotors(v,k*1e6,k*1e6,q); print(f'{k:6d} {q:4.1f}',*[' '.join(f'{x:8.0f}' for x in beam(**y)[0][:3])+'  |' for y in (O,F)])
