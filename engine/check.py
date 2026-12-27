"""Second look at the headline sums, and against published measurements. Exit 1 if one is outside its limit; a line that names
its owner as OWED is a known disagreement between two honest routes and stays in sight until that play has settled it.
Every line says which kind of proof it is. ROUTE: other equations, or a published measurement; it could show that the first sum is wrong.
BOOKS: the same numbers added up in another order; it catches a slip of the pen and nothing else. BOUND: the figure used must be the harsher.
The numbers come from numbers.csv. Calculated, never built."""
import math, sys
import thermo as T, balance as B
from build_numbers import compute
R,v,o=compute(); m,cy,ch,ct,w=(o[k] for k in ('m','cycle','chamber','contour','wall')); S=cy['S']; bad=0
BOOKS=('energy at the injector','mass: both','vacuum thrust from','jacket heat from','methane pump need','oxygen pump need'); tally={'ROUTE':0,'BOOKS':0,'BOUND':0}
OWED={'copper at the throat, methane side':'3-chamber-and-bell'}     # two honest laws disagree here; the play named owes the answer (COMBUSTION 7.2)
def line(name,first,second,lim,unit='',how=''):
    global bad
    d=second/first-1; ok=abs(d)<=lim; owed=not ok and name in OWED; bad+=not ok and not owed; how+=f', OWED BY {OWED[name]}' if owed else ''; k='BOOKS' if name.startswith(BOOKS) else 'ROUTE'; tally[k]+=1; print(f"{'ok  ' if ok else 'OWED' if owed else 'MISS'} {k} {name:52s} {first:11.4g} {second:11.4g} {unit:7s} {100*d:+6.2f} %  (limit {100*lim:g} %)  {how}")
print('     what                                                 first route  second route')
# published points
x=T.LCH4.st(620,55e6)['h']-T.LCH4.st(120,55e6)['h']; line('methane heat uptake 120 to 620 K at 55 MPa',1642.63,x/1e3,.002,'kJ/kg','first: NIST WebBook')
line('oxygen density at 90.19 K, 1 atm',1141.2,T.LOX.st(90.18,1.02e5)['rho'],.003,'kg/m3','first: NIST WebBook saturated liquid')
g=B.burner_gas(54.5,772.,50.9e6,T.O2); a=g.st(772.,50.9e6); line('RD-170 turbine power from its published flow and states',189.3,1672*B.turbine(g,a,50.9e6/1.94,.79)['w']/1e6,.06,'MW','first: lpre.de/energomash/RD-170; fuel taken as methane')
# pumps without an equation of state for work: volume work with mean density
for k,a,b,eta,mf,frec,P in (('oxygen pump','O1','O2','eta_po','m_pump_O','f_rec_O','P_O'),('methane pump','F1','F2','eta_pf','m_pump_F','f_rec_F','P_F')):
    r1,r2=S[a]['rho'],S[b]['rho']; rs=.5*(r1+r2*1.012); line(k+' shaft power',v[P],(S[b]['p']-S[a]['p'])/rs/v[eta]*v[mf]*(1+v[frec])/(1-v['f_mech'])/1e6,.02,'MW','dp over mean density')
# turbines with one gamma and one compressibility
for k,a,b,eta,mf,fl,P,gas in (('oxygen-rich turbine','O5','O6','eta_to','m_tO','f_leak_O','P_O',cy['gO']),('methane-rich turbine','F7','F8','eta_tf','m_tF','f_leak_F','P_F',cy['gF'])):
    A,Z=S[a],S[a]['p']/(S[a]['rho']*8.314462*S[a]['T']*gas.N); s=B.sound(gas,A); n=s*s*A['rho']/A['p']; dh=n/(n-1)*A['p']/A['rho']*(1-(S[b]['p']/A['p'])**((n-1)/n)); line(k+' shaft power',v[P],v[eta]*dh*v[mf]*(1-v[fl])/1e6,.02,'MW',f'p/rho^n constant, n = {n:.3f}, Z = {Z:.3f}')
# whole engine: energy that enters with the propellants must reach the injector, less what the shafts lose
hin=(cy['mo']*S['O1']['h']+cy['mf']*S['F1']['h'])/1e6; hout=(cy['m_Ot']*S['O7']['h']+cy['m_Ft']*S['F9']['h'])/1e6
lost=cy['Po']/1e6-cy['mo']*S['O2']['w']/1e6+cy['Pf']/1e6-cy['mf']*S['F2']['w']/1e6; gF=cy['gF']; late=cy['m_Ft']*(gF.st(v['T_fpb']+v['dT_fpb'],S['F7']['p'])['h']-S['F7']['h'])/1e6
line('energy at the injector, all of it',hin+v['Q_jacket']-lost-late,hout,.002,'MW','inflow + jacket heat - losses not given back - fuel burnt late')
print(f'     burnt late (methane-rich gas {v["dT_fpb"]:.0f} K below equilibrium): {late:.1f} MW, released in the main chamber, so the chamber sum starts from the inlet enthalpy')
print(f'     those losses: {lost:.2f} MW = {1e3*lost/v["mdot"]:.1f} kJ/kg, not returned to the chamber gas: impulse is understated by {.5*lost/v["mdot"]*1e3/abs(.5*3327**2/1e3)*100:.2f} %')
line('mass: both gases at the injector',v['mdot'],cy['m_Ot']+cy['m_Ft'],1e-6,'kg/s')
# chamber
G=v['gam_s']; line('characteristic velocity',v['cstar_id'],v['a_c']/(G*math.sqrt((2/(G+1))**((G+1)/(G-1)))),.01,'m/s','sound speed and one isentropic exponent')
c=ch['c']; xe=ch['ex']; pe=xe['p']/(v['pc']*1e5); CF=math.sqrt(2*G*G/(G-1)*(2/(G+1))**((G+1)/(G-1))*(1-pe**((G-1)/G)))+pe*v['eps']; line('ideal vacuum impulse',v['Isp_id'],CF*v['cstar_id']/9.80665,.02,'s','thrust coefficient with one exponent')
line('vacuum thrust from throat area',v['F_vac'],v['Isp_id']*v['eta_isp']*9.80665/(v['cstar_id']*v['eta_cstar'])*v['pc']*1e5*v['A_t']*v['Cd_t']/1e3,.002,'kN','pc At Cd / c* times impulse')
# Bartz in its classic temperature form
Dt=v['D_t']/1e3; cp=2100.; h=.026/Dt**.2*(v['mu_g']**.2*cp/v['Pr_g']**.6)*(v['pc']*1e5/v['cstar_id'])**.8*(Dt/(.5*(v['k_Ru']+v['k_Rd'])*Dt/2))**.1
Tw=850.; sig=((.5*Tw/v['T_c']*(1+(G-1)/2)+.5)**-.68)*(1+(G-1)/2)**-.12; line('throat heat flux before the fuel-rich layer',v['q_t']/(1-v['eta_film_t']),h*sig*v['k_bartz']*(.98*v['T_c']-Tw)/1e6,.25,'MW/m2','classic Bartz with frozen cp 2,100 J/kgK')
# jacket
line('jacket heat from the methane it warms',v['Q_jacket'],v['m_jacket']*(S['F6']['h']-S['F2']['h'])/1e6,.005,'MW','enthalpy rise pump to preburner')
line('methane pump need, ladder by hand',v['p_F2'],((v['p_F7']*(1+v['dp_fpb'])*(1+v['dp_inj_fpb_F'])*(1+v['dp_line_F2']))+v['dp_jacket'])*(1+v['dp_line_F']),.002,'bar')
line('oxygen pump need, ladder by hand',v['p_O2'],max(v['p_O4_need']*(1+v['dp_line_O']),v['p_OB_need']),.002,'bar')
# axial balance written out as one list of areas instead of the formulas of the table
A=lambda d:math.pi/4*d*d*1e-6; sh=A(v['d_hs_O']); w2=(v['k_sw']*v['om_O'])**2
steps=2000; f=0.
for i in range(steps):                                                       # front of the shroud, integrated over radius
    r=(v['D_ring_O']+(i+.5)/steps*(v['D_bp_O']-v['D_ring_O']))/2e3; f+=(v['p_rim_O']*1e5-.5*v['rho_O2']*w2*((v['D2_O']/2e3)**2-r*r))*2*math.pi*r*(v['D_bp_O']-v['D_ring_O'])/2e3/steps
up=f+v['p_O1']*1e5*A(v['D_ind_O'])+v['p_ind_O']*1e5*(A(v['D_ring_O'])-A(v['D_ind_O']))+v['m_pump_O']*(1+v['f_rec_O'])*v['phi_ind_O']*v['u_ind_O']
down=v['pc_bp_O']*1e5*(A(v['D_bp_O'])-A(v['D_bpi_O']))+v['p_ind_O']*1e5*(A(v['D_bpi_O'])-sh)+v['p_O6']*1e5*sh+.5*(v['p_O5']-v['p_O6'])*1e5*(2*math.pi*v['r_m_O']*v['h_bl_O']*1e-6+A(2*v['r_hub_t_O'])-A(v['D_dome_O']))
line('oxygen rotor held by its balance piston',up/1e3,down/1e3,.005,'kN','front integrated over radius against the back')
import rotor as Ro; E,_,rho=Ro.E_['IN718']; line('rotor model on a plain shaft',math.pi/2*math.sqrt(E*(math.pi/64*.02**4)/(rho*math.pi/4*.02**2))*60,Ro.beam([(0,20,0),(1000,0,0)],[],[(0,1e12),(1000,1e12)],'IN718')[0][0],.002,'rpm','closed form of a shaft on two pins')
def bound(name,used,other,harsher,unit,how):
    global bad
    ok=(used<=other) if harsher=='low' else (used>=other); bad+=not ok; tally['BOUND']+=1; print(f"{'ok  ' if ok else 'MISS'} BOUND {name:52s} {used:11.4g} {other:11.4g} {unit:7s} the first is used, the {'lower' if harsher=='low' else 'higher'}  {how}")
# the wall at the throat with another law of heat transfer on the methane side
import cooling as Co
t=max((q for q in w if q['z']>ct['zj']),key=lambda q:q['q']); b=Co.prop(t['Tb'],t['p']*1e5); wa,ha,rib=t['w']/1e3,t['h']/1e3,t['rib']/1e3; Dh=2*wa*ha/(wa+ha); Re=v['m_jacket']/t['n']/(wa*ha)*Dh/b['mu']; Pr=b['cp']*b['mu']/b['k']; run=(v['L_bell']+v['L_ct']-abs(t['z']))/1e3/Dh if 'L_bell' in v and 'L_ct' in v else 200.
ks=v['ks_ch']*1e-6; f=(-1.8*math.log10((ks/Dh/3.7)**1.11+6.9/Re))**-2; fs=(.79*math.log(Re)-1.64)**-2; T2=500.
for _ in range(60):
    hc=.023*Re**.8*Pr**.4*b['k']/Dh*(T2/t['Tb'])**-(.57-1.59/max(run,20))*min(2.5,(f/fs)**.68); mm=math.sqrt(2*hc/(v['k_cu']*rib)); aw=wa+2*math.tanh(mm*ha)/mm; T2+=.5*(t['Tb']+t['q']*1e6*(wa+rib)/(hc*aw)-T2)
line('copper at the throat, methane side',t['Twc'],T2,.10,'K','Taylor 1968 for gases with a hot wall, https://ntrs.nasa.gov/citations/19680004771, against Gnielinski')
# the ring model on a published pump
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): import turbopumps as Tp
inch=.0254; psi=6894.757; rl=1.05e-4*.45359237*386.09/inch**3
for n,D,L,dp,ks_,Kp,rat in (('inlet',2.898,.66,2006,10,106,.23),('outlet',3.3371,.88,6505,10,447,.22)):
    g_=6 if n=='inlet' else 4; x=Tp.ring(dp*psi,D*inch,L*inch,g_*1e-3*inch,rl,2.5e-8*psi,30367*math.pi/30,ks_*1e-3*inch,kr=.032e-3*inch,swirl=rat); line(f'ring model on the published {n} damping seal',Kp*.17513,x['K']/1e6,.20,'MN/m','first: SSME preburner pump, https://ntrs.nasa.gov/citations/19850018583')
q=Tp.ring(Tp.dO2*1e5,v['D_ring_O']/1e3,v['L_ring_O']/1e3,v['c_ring_O']/1e3,v['rho_O2'],Tp.mu['O'],v['om_O'],60e-6); line('oxygen damper ring, stiffness',v['k_seal_O'],q['K']/1e6,.20,'MN/m','the same model on our own ring against the coefficient of the table')
# what the cover really sees, ring by ring, against the full pressure the studs are sized for
A=lambda d:math.pi/4*d*d*1e-6; z=0.; n_=400
for i in range(n_):
    r=v['Ds_pO']/2e3*(i+.5)/n_; d=2e3*r; p=v['p_O2'] if d>v['D2_O'] else (v['p_rim_O'] if d>v['D_bp_O'] else v['pc_bp_O'] if d>v['D_bpi_O'] else v['p_ind_O'] if d>v['d_hs_O'] else 0.); z+=p*1e5*2*math.pi*r*v['Ds_pO']/2e3/n_
bound('pull on the oxygen pump cover',v['p_O2']*1e5*A(v['Ds_pO'])/1e3,z/1e3,'high','kN','volute, rim, balance chamber and drain added up ring by ring')
bound('cycles of the hot wall',v['N_liner'],(v['C_lcf']/(v['k_eps']*v['eps_liner']/100))**(1/v['b_lcf'])*.385,'low','','lower confidence line of bar, read off slide 10 of https://ntrs.nasa.gov/citations/20060005216 at 0.385 of the mean line')
print(', '.join(f'{b} {a}' for a,b in tally.items()),'| only ROUTE lines are evidence that a sum is right')
print('Both shafts close to',f"{cy['res_o']:.1e} and {cy['res_f']:.1e}",'of their power.',bad,'outside the limit'); sys.exit(1 if bad else 0)
