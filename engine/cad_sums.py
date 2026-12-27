"""Sums behind CAD-AND-PICTURE.md. Reads numbers.csv, writes nothing. python3 cad_sums.py
A = assumed here, M = measured on a posted machine or a published package, everything else follows from numbers.csv. Calculated, never built."""
import csv, math, os, sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from build_numbers import values
V=values(); pi=math.pi; g=V.__getitem__
P=[r for r in csv.DictReader(open(os.path.join(H,'parts.csv')))]
kinds=len(P); pieces=sum(int(float(r['count'])) for r in P)
def head(t): print('\n'+t)

head('1 PICTURE SCALE AND FACETS')
H_eng=g('z_veh')-g('z_exit'); print(f'height {H_eng:.0f} mm; on 1000 pixels {H_eng/1000:.2f} mm a pixel; on 7680 lines {H_eng/7680:.2f} mm a pixel')
seg=lambda R,s: math.ceil(pi/math.acos(1-s/R))
for n,R,s in [('bell lip, whole engine, 0.25 pixel',g('D_e')/2,.25*H_eng/1000),('bell lip, view 600 mm high',g('D_e')/2,.25*.6),('casing r 222, view 600 mm high',222,.15),('stud head r 16, view 150 mm high',16,.25*.15),('damper ring bore methane, sagitta gap/4',149.1/2,g('c_ring_F')/4),('damper ring bore oxygen, sagitta gap/4',179.9/2,g('c_ring_O')/4),('blade tip shroud methane, gap/4',g('r_tip_F'),g('tip_F')/4),('blade tip shroud oxygen, gap/4',g('r_tip_O'),g('tip_O')/4)]:
    print(f'  {n:44s} R {R:6.1f}  sagitta {s:.3f} mm  segments {seg(R,s)}')
for n,c in [('balance piston gap',g('g_bp_O')),('damper ring gap',g('c_ring_F')),('tip gap methane',g('tip_F')),('tip gap oxygen',g('tip_O')),('fuel gap at a post',.9932),('hot wall',g('t_hw'))]:
    print(f'  {n:24s}{c:6.3f} mm: 4 pixels wide when 1000 lines cover {1000*c/4:6.0f} mm')
print(f'  16 bit positions over the bell: {g("D_e")/65535*1000:.0f} um a step; 14 bit: {g("D_e")/16383*1000:.0f} um; over a 256 mm impeller at 16 bit {256/65535*1000:.0f} um')

head('2 ROOM FOR NUTS AND SOCKETS (12 point flanged nut: wrench 14 mm and flange 19.1 mm at M12, McMaster-Carr class sizes, scaled with d; hex flange nut M16 34.5, M20 42.8 mm flange, same source, M12 M14 M24 scaled at 2.15 d; socket 1.35 x wrench, A)')
rings=[('chamber to injector','bc_mcc','nb_mcc',V['db_mcc']),('ox-rich duct','bc_hO','nb_hO',V['db_hO']),('methane-rich duct','bc_hF','nb_hF',V['db_hF']),('ox preburner to turbine','bc_opb','nb_opb',V['db_opb']),('ox preburner cap','bc_opi','nb_opi',V['db_opi']),('fuel preburner to turbine','bc_fpb','nb_fpb',V['db_fpb']),('fuel preburner cap','bc_fpi','nb_fpi',V['db_fpi']),('ox pump casing','bc_pO','nb_pO',V['db_pO']),('methane pump casing','bc_pF','nb_pF',V['db_pF']),('ox dome lid','bc_cap','nb_cap',V['db_cap'])]
hexf={16:34.5,20:42.8}
for n,b,k,d in rings:
    s=pi*g(b)/g(k); w=14/12*d; f=19.1/12*d; so=1.35*w; hx=hexf.get(d,2.15*d)
    print(f'  {n:26s} {g(b):.0f}/{g(k):.0f}/M{d}: pitch {s:5.2f} = {s/d:.2f} d; 12 point flange {f:.1f}, land between flanges {s-f:.1f}; socket {so:.1f} clears the next flange by {s-so/2-f/2:5.1f}; hex flange nut {hx:.1f} leaves {s-hx:5.1f}')

head('3 COOLANT CHANNELS')
for n,D,N,w,h in [('throat',g('D_t')+2*g('t_hw'),g('N_ch'),g('w_ch_t'),g('h_ch_t'))]:
    p=pi*D/N; a=360/N; print(f'  {n}: pitch {p:.3f} = channel {w:.3f} + rib {p-w:.3f}; one pitch is {a:.2f} deg; a rib of constant thickness opens its channel by {2*h*math.tan(math.radians(a/2)):.3f} mm from floor to roof over {h:g} mm; a parallel channel thickens its rib by the same; depth over width {h/w:.1f}')
Dj=g('D_e')+2*g('t_hw_bell'); p=pi*Dj/g('N_ch_bell'); print(f'  bell lip: pitch {p:.2f}, widest channel {g("w_bell_max")}, so the rib there is {p-g("w_bell_max"):.2f} mm')
nf=lambda N,f:int(N*f); pts=60
print(f'  liner as free surfaces: {nf(g("N_ch"),4)} faces x {pts}x4 points x 70 bytes = {nf(g("N_ch"),4)*pts*4*70/1e6:.0f} MB of STEP; as planes and one shared turned floor and roof: {nf(g("N_ch"),2)} planes and {nf(g("N_ch"),2)} trimmed turned faces, 8 edges a channel x {pts} points x 70 bytes = {g("N_ch")*8*pts*70/1e6:.0f} MB; with arcs and lines as edges under 3 MB (A)')

head('4 VOLUTE, FREE VORTEX, ROUND SECTION: x = R - sqrt(R^2 - r^2) grows in proportion to the wrap angle')
for n,Rt,dt in [('oxygen','D2_O','d_vol_O'),('methane','D2_F','d_vol_F')]:
    rt=g(dt)/2; R3=g(Rt)*.65; R=R3+rt; xt=R-math.sqrt(R*R-rt*rt); out=[]
    # section stands outside the vane ring at R3: solve r for R = R3 + r
    for th in (45,90,135,180,225,270,315,360):
        x=xt*th/360; lo,hi=0,rt+1
        for _ in range(60):
            r=(lo+hi)/2; Rr=R3+r; lo,hi=(r,hi) if Rr-math.sqrt(Rr*Rr-r*r)<x else (lo,r)
        out.append((th,r,rt*math.sqrt(th/360)))
    print(f'  {n}: ring radius {R3:.1f}, throat {2*rt:.2f}: '+', '.join(f'{t}: {2*r:.1f} ({2*c:.1f})' for t,r,c in out)+'   bore mm by free vortex (by constant mean speed)')

head('5 STEP FILES')
b89=2.1e6/89; print(f'  M: 89 turbine solids 2.1 MB, {b89/1e3:.1f} kB a solid; {kinds} kinds at that mean {kinds*b89/1e6:.0f} MB; assembly as {pieces} placed names at 600 bytes (A) {pieces*600/1e6:.1f} MB more')

head('6 BYTES OF THE SEALED PAGE')
lim=7*2**20; bin_=lim*3/4; print(f'  7 MiB = {lim} bytes; behind base64 {bin_/1e6:.2f} MB of packed bytes')
code,light,fields,words=.45e6,.35e6,.55e6,.40e6; left=bin_-code-light-fields-words; print(f'  code {code/1e6} light {light/1e6} fields {fields/1e6} sums, names, drawings of the page {words/1e6} (A) leave {left/1e6:.2f} MB for shapes')
for bpt in (5,6,8): print(f'  at {bpt} packed bytes a triangle: {left/bpt/1e3:.0f} thousand triangles, {left/bpt/kinds:.0f} a kind')
fast=[r for r in P if '-F' in r['id'] or r['make_or_buy']=='buy, standard']; print(f'  fasteners and standard items: {len(fast)} kinds, {sum(int(float(r["count"])) for r in fast)} pieces; {kinds} kinds stand {pieces} times')
print(f'  M: kernels in the browser, raw and packed: replicad OpenCascade 22.94 and 7.19 MB (behind base64 {7.19*4/3:.1f} MB: does not fit the page); occt-import-js 7.60 and 3.08 MB')
print(f'  opened version: 64 MiB, 400 files, 12 MiB a file: at 8 bytes {(.6*64*2**20)/8/1e6:.1f} million triangles if six tenths are shapes')

head('7 WIRE, LACING, BEADS, THREADS')
tw=25.4/7; w=60; print(f'  lock wire 0.8 mm at 7 turns an inch: one turn {tw:.2f} mm; a {w} mm run {w/tw:.0f} turns; 2 strands x 6 sides x 8 steps x 2 = 192 triangles a turn, {w/tw*192:.0f} a run')
for d in (6.4,12.7,25.4): print(f'  loom {d} mm: tie every {dict([(6.4,19.1),(12.7,38.1),(25.4,50.8)])[d]} mm, tightest bend 10 d = {10*d:.0f} mm with polyimide wire')
for d,p in ((12,1.75),(16,2.),(20,2.5),(24,3.)): print(f'  M{d}x{p}: pitch diameter {d-.6495*p:.3f}, 75 % thread height {0.5625*p*.5*2/2:.3f}; root radius of an MJ male thread {0.15011*p:.3f} to {0.18042*p:.3f}; real helix 48 x 6 x 2 = 576 triangles a turn, 30 mm {30/p*576:.0f}')

head('8 TIME TO BUILD')
heavy=24; med=6; hv=420; cpu=(kinds-heavy)*med+heavy*hv; print(f'  {kinds-heavy} kinds x {med} s + {heavy} heavy kinds x {hv} s (A) = {cpu/3600:.1f} processor hours, {cpu/60/7:.0f} min on 8 processors; M: parent 18 min for 444 kinds on 8')
pairs=pieces*(pieces-1)/2; print(f'  pairs {pairs/1e6:.1f} million; a box test leaves about ten a piece (A), {pieces*10/2/1000:.0f} thousand; kinds repeat, so about 3000 different pairs x 0.5 s = 25 min on one processor')

head('9 MASS')
print(f'  sum of targets {sum(g("kg_"+s) for s in "OTP FTP OPB FPB INJ MCC NOZ VLV DCT IGN GIM INS TPS".split()):.0f} kg, table {g("kg_all"):.0f} kg; first allowance {.05*g("kg_all"):.0f} kg = 5 %')
sh=lambda D,L,t,rho:pi*D*L*t*rho*1e-9
Lb=math.hypot((g('D_e')-g('D_joint'))/2,g('z_joint')-g('z_exit')); Dm=(g('D_e')+g('D_joint'))/2
m1=sh(Dm,Lb,g('t_hw_bell'),8440); area=pi*Dm*Lb; br=pi*Dm/g('N_ch_bell')-g('w_bell_max'); rib=g('N_ch_bell')*Lb*3.75*br*8440*1e-9; print(f'  bell: cone of the same ends {area/1e6:.2f} m2, slant {Lb:.0f} mm; hot wall {m1:.0f} kg; mean rib {br:.2f} x 3.75 mm {rib:.0f} kg; skin 1.2 mm (A) {sh(Dm,Lb,1.2,8440):.0f} kg; together {m1+rib+sh(Dm,Lb,1.2,8440):.0f} of {g("kg_NOZ"):.0f} kg before rings')

head('10 STILLS AND FILM')
for n,px in (('sheet 2880 x 3840',3840),('wall 7680 x 10240',10240)): print(f'  {n}: {H_eng*1.12/px:.2f} mm a pixel with 6 % of air above and below; an M20 thread pitch is {2.5/(H_eng*1.12/px):.1f} pixels')
print(f'  film 60 s x 24 = {60*24} frames; at 40 s a frame on one graphics card (A) {60*24*40/3600:.0f} h')

head('11 SMALL SUMS USED IN THE TEXT')
print(f'  seam over each bell rib: {g("N_ch_bell"):.0f} x {Lb/1000:.3f} m = {g("N_ch_bell")*Lb/1000:.0f} m of laser weld')
cl={r['id']:int(float(r['count'])) for r in P}; a,b=cl['DCT-S01'],cl['DCT-S02']; print(f'  {a} tube clamps on {b} feet close only if {a-b} feet carry two and {2*b-a} carry one')
print(f'  {cl["INS-C10"]} lacing ties serve {cl["INS-C10"]*.0381:.1f} m of 12.7 mm loom or {cl["INS-C10"]*.0508:.1f} m of 25.4 mm loom')
print(f'  room left at the blade roots, methane last row: pitch {2*pi*g("r_hub_t_F")/g("n_b2_F"):.2f} mm, less 2.5 mm blade and two 2 mm fillets (A) {2*pi*g("r_hub_t_F")/g("n_b2_F")-6.5:.2f} mm; oxygen row pitch {2*pi*g("r_hub_t_O")/g("n_b_O"):.2f} mm')
print(f'  one slow motion for all: shafts {g("N_O")/60:.1f} and {g("N_F")/60:.1f} turns a second; at 1/1000 {g("N_O")/1000:.0f} and {g("N_F")/1000:.0f} turns a minute, gas at 3000 m/s crosses 3 m a second')
for n,Rq,T in (('printed skin',6.2,40),('blasted',4.,25),('ground',.5,10),('polished',.12,10)): print(f'  {n}: Rq {Rq} um, correlation length {T} um (A): roughness alpha = 2 Rq/T = {2*Rq/T:.2f}')
for n,f,R in (('turned, feed 0.15, nose 0.8',.15,.8),('ball end mill, step 0.3, radius 6',.3,6)): print(f'  {n}: cusp f^2/8R = {f*f/8/R*1000:.1f} um')
print(f'  camera: 2.80 m high field on a 36 mm side: 85 mm lens stands {2.8*85/36:.1f} m away, 35 mm lens {2.8*35/36:.1f} m')
print(f'  chamber nuts end at {g("z_mcc")-56:.0f}, the warm methane ring begins at {g("z_mcc")-150:.0f}: {150-56} mm of air under a ring that reaches 284 mm from the axis, nuts on radius {g("bc_mcc")/2:.0f}')
print(f'  browser copy of the CAD kernel, M: Python 13.88 MB + kernel wheel 22.75 MB = {13.88+22.75:.1f} MB of the {64*2**20/1e6:.1f} MB an opened version may hold; the wheel is larger than {12*2**20/1e6:.2f} MB, so it travels in two halves')
