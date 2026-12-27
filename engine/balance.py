"""Steady balance of the full-flow engine: both shafts, both preburners, jacket, chamber. Calculated, never built.
cycle(m) takes the master numbers (a dict keyed by the symbols of numbers.csv) and returns every station and power."""
import math, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from thermo import R, LOX, LCH4, O2, CH4, MW, Gas, Eq
BAR=1e5
def pump(gas,a,p2,eta):
    s=gas.find('s',a['s'],p2,a['T']+10); w=(s['h']-a['h'])/eta; b=gas.find('h',a['h']+w,p2,a['T']+20); b['w']=w; b['wis']=s['h']-a['h']; return b
def turbine(gas,a,p2,eta):
    s=gas.find('s',a['s'],p2,a['T']*.88); w=eta*(a['h']-s['h']); b=gas.find('h',a['h']-w,p2,a['T']*.9); b['w']=w; b['wis']=a['h']-s['h']; return b
def nozzle(e,h0,p0,eps_list,T0=3600.):
    """Shifting-equilibrium expansion of the chamber gas; returns c*, throat state, and exit states."""
    g,c=e.find('h',h0,p0,None,T0); s0=c['s']
    def st(p,T): gg,q=e.find('s',s0,p,None,T); q['u']=math.sqrt(max(0,2*(h0-q['h']))); q['G']=q['rho']*q['u']; q['gas']=gg; return q
    lo,hi=.54*p0,.61*p0; gr=(math.sqrt(5)-1)/2; T=c['T']*.95
    for _ in range(16):
        x1=hi-gr*(hi-lo); x2=lo+gr*(hi-lo)
        if st(x1,T)['G']>st(x2,T)['G']: hi=x2
        else: lo=x1
    th=st((lo+hi)/2,T); out=[]
    for eps in eps_list:
        lo,hi=math.log(p0*2e-4),math.log(p0*.5)
        for _ in range(26):
            m=(lo+hi)/2; q=st(math.exp(m),T*.5)
            if th['G']/q['G']>eps: lo=m
            else: hi=m
        out.append(q)
    return c,g,th,out
def burner_gas(of,T,p,ref,deficit=0.):
    """Preburner gas at a wanted temperature. Oxygen-rich: complete burning. Fuel-rich: equilibrium at T + deficit, then cooled:
    the deficit is the shortfall against equilibrium measured by NASA's contractor in fuel-rich methane (numbers.csv dT_fpb)."""
    if of>20:
        nf=1/(1+of)/MW['CH4']; g=Gas({'O2':of/(1+of)/MW['O2']-2*nf,'CO2':nf,'H2O':2*nf},ref)
    else: g=Gas(_eq(of,T+deficit,p),ref)
    return g
_E={}
def _eq(of,T,p):
    e=Eq(of)
    if 'x' in _E: e.x0,e.N0=_E['x'][:],_E['N']
    n=e.tp(T,p); _E['x'],_E['N']=e.x0,e.N0; return n
def solve_mr(T,h_of,p,ref,x0,deficit=0.):
    f=lambda x:(lambda g:(g.st(T,p)['h'] if not deficit else g.st(T+deficit,p)['h'])-h_of(x))(burner_gas(x,T,p,ref,deficit))
    a,b=x0*.98,x0*1.02; fa,fb=f(a),f(b)
    for _ in range(25):
        c=b-fb*(b-a)/(fb-fa); c=max(.6*b,min(1.6*b,c))
        if abs(c/b-1)<1e-7: return c
        a,fa=b,fb; b,fb=c,f(c)
    return b
def sound(gas,s):
    b=gas.find('s',s['s'],s['p']*1.002,s['T']); return math.sqrt(s['p']*.002/(b['rho']-s['rho']))
def cycle(m,verbose=False,maxit=40):
    r={}; mo=m['mdot']*m['MR']/(1+m['MR']); mf=m['mdot']/(1+m['MR'])       # what reaches the chamber
    pcf=m['pc']*BAR*m['k_face']                                                 # static pressure at the injector face
    O1=LOX.st(m['T_O1'],m['p_O1']*BAR); F1=LCH4.st(m['T_F1'],m['p_F1']*BAR)
    pO7=pcf*(1+m['dp_inj_O']); pF9=pcf*(1+m['dp_inj_F']); pO6=pO7*(1+m['dp_duct_O']); pF8=pF9*(1+m['dp_duct_F'])
    mo_p=mo+m['m_press_O']; mf_p=mf+m['m_press_F']                              # pump net delivery with tank pressurant
    PRo,PRf=m.get('_PRo',1.7),m.get('_PRf',1.7); mrf=.2; mro=80.; best=None; tr=[]
    def one(PRo,PRf,mrf,mro):
        pO5=pO6*PRo; pF7=pF8*PRf                                                # turbine inlet = preburner exit, total
        pO2=max(pO5*(1+m['dp_opb'])*(1+m['dp_inj_opb'])*(1+m['dp_line_O']), pF7*(1+m['dp_fpb'])*(1+m['dp_inj_fpb_O'])*(1+m['dp_line_O']))
        pF6=pF7*(1+m['dp_fpb'])*(1+m['dp_inj_fpb_F']); pF2=(pF6*(1+m['dp_line_F2'])+m['dp_jacket']*BAR)*(1+m['dp_line_F'])
        O2s=pump(LOX,O1,pO2,m['eta_po']); F2=pump(LCH4,F1,pF2,m['eta_pf'])
        # flow split: x = methane to oxygen preburner, y = oxygen to fuel preburner
        x=(mo-mrf*mf)/(mro-mrf); y=mrf*(mf-x)                                    # mo-y = mro x ; y = mrf (mf-x)
        mff=mf-x; h6=F2['h']+m['Q_jacket']*1e6/mff
        F6=LCH4.find('h',h6,pF6,450.)
        hO=lambda q:(q*O2s['h']+F2['h'])/(1+q); hF=lambda q:(q*O2s['h']+h6)/(1+q)
        return dict(pO5=pO5,pF7=pF7,pO2=pO2,pF6=pF6,pF2=pF2,O2=O2s,F2=F2,x=x,y=y,mff=mff,F6=F6,hO=hO,hF=hF)
    PRo0=PRf0=eo0=ef0=None
    for it in range(maxit):
        c=one(PRo,PRf,mrf,mro)
        nmro=solve_mr(m['T_opb'],c['hO'],c['pO5'],O2,mro)
        nmrf=solve_mr(m['T_fpb'],c['hF'],c['pF7'],CH4,mrf,m['dT_fpb'])
        c=one(PRo,PRf,nmrf,nmro)
        gO=burner_gas(nmro,m['T_opb'],c['pO5'],O2); O5=gO.st(m['T_opb'],c['pO5']); gF=burner_gas(nmrf,m['T_fpb'],c['pF7'],CH4,m['dT_fpb']); F7=gF.st(m['T_fpb'],c['pF7'])
        O6=turbine(gO,O5,pO6,m['eta_to']); F8=turbine(gF,F7,pF8,m['eta_tf'])
        mOt=mo-c['y']+c['x']; mFt=c['mff']+c['y']
        Po=mo_p*(1+m['f_rec_O'])*c['O2']['w']/(1-m['f_mech']); Pf=mf_p*(1+m['f_rec_F'])*c['F2']['w']/(1-m['f_mech'])
        To=mOt*(1-m['f_leak_O'])*O6['w']; Tf=mFt*(1-m['f_leak_F'])*F8['w']
        eo,ef=Po/To-1,Pf/Tf-1; tr.append((PRo,PRf,eo,ef,nmro,nmrf))
        dm=abs(nmro/mro-1)+abs(nmrf/mrf-1); mro,mrf=nmro,nmrf
        if abs(eo)+abs(ef)<4e-5 and dm<1e-4: break
        # work ~ ln PR; pump work grows with PR, so over-relax with a local slope guess
        def step(PR,e,P0,e0):
            if abs(e)<1.5e-5: return PR
            if P0 and abs(e-e0)>1e-9 and abs(PR-P0)>1e-9:
                k=(PR-P0)/(e-e0); d=-e*k if k<0 else .1*(1 if e>0 else -1)     # secant while the residual still falls with ratio
            else: d=e*PR*.6
            return max(1.05,PR+max(-.25,min(.25,d)))
        a_,b_=step(PRo,eo,PRo0,eo0),step(PRf,ef,PRf0,ef0); PRo0,eo0,PRf0,ef0=PRo,eo,PRf,ef; PRo,PRf=a_,b_
        if PRo>4 or PRf>4: r['closed']=False; r['trace']=tr; return r
    r.update(closed=abs(eo)+abs(ef)<1e-4,PRo=PRo,PRf=PRf,MR_opb=mro,MR_fpb=mrf,mo=mo,mf=mf,mo_p=mo_p,mf_p=mf_p,m_x=c['x'],m_y=c['y'],m_ff=c['mff'],m_Ot=mOt,m_Ft=mFt,m_opb_ox=mo-c['y'],Po=Po,Pf=Pf,res_o=eo,res_f=ef,it=it)
    S={'O1':O1,'O2':c['O2'],'O5':O5,'O6':O6,'F1':F1,'F2':c['F2'],'F6':c['F6'],'F7':F7,'F8':F8}
    r['S']=S; r['gO']=gO; r['gF']=gF; r['p']=dict(O7=pO7/BAR,F9=pF9/BAR,face=pcf/BAR)
    # main injection states at the injector manifolds (isenthalpic through ducts)
    S['O7']=gO.find('h',O6['h'],pO7,O6['T']); S['F9']=gF.find('h',F8['h'],pF9,F8['T'])
    if verbose: print(tr[-1],it)
    return r
def chamber(m,r,eps=None):
    """Shifting equilibrium. Pump work, turbine work and jacket heat all stay inside a closed cycle, so the chamber stagnation
    enthalpy is the enthalpy of the propellants as they cross the engine inlets."""
    S=r['S']; mt=m['mdot']; h0=(r['mo']*S['O1']['h']+r['mf']*S['F1']['h'])/mt; e=Eq(m['MR'])
    c,g,th,ex=nozzle(e,h0,m['pc']*BAR,[eps or m['eps']])
    fz=th['gas']; H8=fz.st(800.,th['p'])['h']; haw=th['h']+.9*(h0-th['h'])                       # frozen to the wall, recovery factor 0.9
    cpw=(fz.st(1100.,th['p'])['h']-fz.st(500.,th['p'])['h'])/600.
    a=math.sqrt((lambda p1,p2,q1,q2:(p2-p1)/(q2-q1))(m['pc']*BAR,m['pc']*BAR*1.002,c['rho'],e.find('s',c['s'],m['pc']*BAR*1.002,None,c['T'])[1]['rho']))
    return dict(h0=h0,c=c,g=g,th=th,ex=ex[0],cstar=m['pc']*BAR/th['G'],mt=mt,Haw=haw,H8=H8,cpw=cpw,a=a,gam_s=a*a*c['rho']/(m['pc']*BAR))
def face(m,r,ch):
    """Static pressure on the injector face over nozzle stagnation pressure, by the momentum balance of the barrel. The two gas
    streams already carry axial momentum, so most of the classical 3 % loss of a liquid injector is absent."""
    g=ch['gam_s']; lo,hi=.02,.9
    for _ in range(40):
        M=(lo+hi)/2; e=(1/M)*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1)))
        if e>m['CR']: lo=M
        else: hi=M
    S=r['S']; pf=m['pc']*BAR; vo=math.sqrt(2*m['dp_inj_O']*pf/S['O7']['rho']); vf=math.sqrt(2*m['dp_inj_F']*pf/S['F9']['rho'])
    vc=M*ch['a']; phi=m['k_jet']*(r['m_Ot']*vo+r['m_Ft']*vf)/(m['mdot']*vc)
    return (1+g*M*M*(1-phi))/(1+(g-1)/2*M*M)**(g/(g-1)),phi,M,vo,vf
def solve(m,passes=4):
    """The whole coupled engine: two shafts, two preburners, jacket heat and pressure drop, chamber and bell."""
    import cooling as K
    m=dict(m); m.setdefault('Q_jacket',65.); m.setdefault('dp_jacket',128.); m.setdefault('k_face',1.); r=cycle(m)
    if not r['closed']: return m,r,None,None,None
    ch=chamber(m,r)
    m['D_t']=1000*math.sqrt(4/math.pi*m['mdot']*ch['cstar']*m['eta_cstar']/(m['pc']*BAR*m['Cd_t']))
    c=K.contour(m); c['zj']=K.z_at_eps(c,m['eps_j'])
    for i in range(passes):
        S=r['S']; w=K.march(m,c,r['m_ff'],S['F2']['p']/(1+m['dp_line_F'])-m['dp_ring']*BAR*.5,S['F2']['h'],ch['Haw'],ch['H8'],ch['cpw'],ch['c']['T'],ch['gam_s'])
        pin=S['F2']['p']/(1+m['dp_line_F'])/BAR-m['dp_ring']*.5; Q,dp=w[-1]['Q'],pin-w[-1]['p']+m['dp_ring']
        kf=face(m,r,ch)[0]; d=abs(Q-m['Q_jacket'])+abs(dp-m['dp_jacket'])+100*abs(kf-m['k_face']); m['Q_jacket'],m['dp_jacket'],m['k_face']=Q,dp,kf
        if d<.05: break
        m['_PRo'],m['_PRf']=r['PRo'],r['PRf']; r=cycle(m)
        if not r['closed']: return m,r,None,None,None
    return m,r,ch,c,w
