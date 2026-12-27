"""Sums of the nerves and the coat, sections INS and TPS (NERVES-AND-COAT.md). python3 small_sums.py [N1 ..]. Nothing but Python 3.
Every input that is not a row of numbers.csv is assumed and stands in the line that uses it. Calculated, never built."""
import math, sys
from build_numbers import values
v=values(); on=sys.argv[1:]; pi=math.pi; SB=5.670e-8
def head(k,t): 
    global show; show=not on or k in on
    if show: print(f'\n== {k} {t}')
def say(t):
    if show: print('   '+t)
g=math.radians(v['gim_deg']); th=math.acos(math.cos(g)**2); swing=lambda r,z: 2*math.sin(th/2)*math.hypot(r,z-v['z_gim'])
head('N1','what moves when the engine tilts to a corner of its square'); say(f"both axes at {v['gim_deg']:g} deg are one turn of {math.degrees(th):.2f} deg")
say(f"loom crossing to the vehicle at radius 250, z {v['z_veh']:g}: {swing(250,v['z_veh']):.0f} mm of play in its loop"); say(f"lip of the bell: {swing(v['D_e']/2,v['z_exit']):.0f} mm on its path; one axis alone {2*math.sin(g/2)*math.hypot(v['D_e']/2,v['z_exit']-v['z_gim']):.0f}")
say(f"outer edge of the base shield, radius {v['D_e']/2+260:.0f}: up and down by {(v['D_e']/2+260)*math.sin(th):.0f} mm")
head('N2','the controller box, 60 W inside (assumed), 360 x 130 x 260 mm, painted 0.9')
A=2*(.36*.13+.36*.26+.13*.26); rope=4*15*85e-6/.040; strap=4*390*10e-6/.100; say(f"four rope mounts, 85 mm2 of wire over 40 mm: {rope:.2f} W/K; four copper straps, 10 mm2 over 100 mm: {strap:.2f} W/K; by these alone the box stands {60/(rope+strap):.0f} K over its bracket")
T=(293**4+60/(.9*SB*A))**.25; say(f"by radiation from {A:.3f} m2 to things at 293 K: {T:.0f} K; with still air at 5 W/m2K as well: {293+60/(A*(5+4*.9*SB*300**3)):.0f} K")
T2=(330**4+60/(.9*SB*A))**.25; say(f"with shields and blankets round it at 330 K and no air: {T2:.0f} K")
head('N3','foam on the inlet ducts: skin temperature in still air of 293 K, 10 W/m2K with radiation, foam 0.035 W/mK')
def skin(D,Tc,t,k=.035,h=10.):
    Do=D+2*t; Rf=math.log(Do/D)/(2*pi*k); Ro=1/(h*pi*Do/1e3); return 293-(293-Tc)*Ro/(Rf+Ro)
for n,D,Tc in (('oxygen, 228 mm',228.,90.),('methane, 178 mm',178.,112.)):
    t=next(x/2 for x in range(20,200) if skin(D,Tc,x/2)>=274); say(f"{n}: 20 mm leaves {skin(D,Tc,20):.0f} K, 30 mm {skin(D,Tc,30):.0f} K; above freezing from {t:.0f} mm")
head('N4','hot blankets: silica felt 0.10 W/mK at 600 K (assumed), outside 12 W/m2K')
for n,Th in (('methane-rich turbine',875.),('oxygen-rich turbine',600.)):
    say(n+': '+', '.join(f"{t} mm: {(Th*.10/(t/1e3)+12*293)/(.10/(t/1e3)+12):.0f} K outside" for t in (10,20,30)))
head('N5','base shield, 12 petals, radiation of a plume that looks like 900 K (assumed)')
R=v['D_e']/2+260; w=2*pi*R/12; gr=14.8e-6*(900-293); say(f"heat on the face {.8*SB*900**4/1e3:.0f} kW/m2; behind 10 mm of felt at 0.08 W/mK the inner sheet stands at {(900*8+293*10)/18:.0f} K")
say(f"petal at the rim {w:.0f} mm wide: grows {gr*w:.1f} mm; two hinges 300 mm apart: {gr*300:.1f} mm between them, their play is 0.03 to 0.09")
head('N6','clamps on a loom: bundle 25 mm, 1.1 kg/m, bending stiffness a tenth of solid copper of that size (assumed)')
EI=.1*117e9*pi/64*.025**4*.4
for L in (150,200,300): say(f"{L} mm between clamps: {pi/2/(L/1e3)**2*math.sqrt(EI/1.1):.0f} Hz")
say(f"shafts turn at {v['N_O']/60:.0f} and {v['N_F']/60:.0f} Hz")
