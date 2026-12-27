#!/usr/bin/env bash
# The workshop for this engine on 64-bit Linux, without root: CAD, meshing, strength, flow, chemistry, controls, page tools and the judge.
# Everything lands in ~/shop and ~/check-python. Run it again after a failure: what is there is skipped. Then `. ~/shop/env.sh` in every shell.
# A line that fails is mended here, so that the next play inherits the cure.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); S=$HOME/shop; mkdir -p "$S/bin" "$HOME/tmp"; cd "$S"
export MAMBA_ROOT_PREFIX=$S/mamba TMPDIR=$HOME/tmp PIP_NO_CACHE_DIR=1
# A computer behind a proxy has a certificate of its own; curl reads it from the environment, mamba and pip must be told
CA=${CURL_CA_BUNDLE:-${SSL_CERT_FILE:-}}; if [ -n "$CA" ]; then export CURL_CA_BUNDLE=$CA MAMBA_SSL_VERIFY=$CA PIP_CERT=$CA REQUESTS_CA_BUNDLE=$CA; fi
say() { printf '%s  %s  %s used\n' "$(date +%H:%M:%S)" "$1" "$(du -sh "$S" | cut -f1)"; }

[ -x bin/micromamba ] || curl -fsSL https://conda.anaconda.org/conda-forge/linux-64/micromamba-2.0.5-0.tar.bz2 | tar xj -C "$S" bin/micromamba
cat > env.sh <<'V'
F=$HOME/shop/of/usr
export MAMBA_ROOT_PREFIX=$HOME/shop/mamba TMPDIR=$HOME/tmp PIP_NO_CACHE_DIR=1 WM_PROJECT_DIR=$F/share/openfoam
export PATH=$HOME/shop/mamba/envs/cad/bin:$HOME/shop/bin:$F/bin:$PATH
export LD_LIBRARY_PATH=$HOME/shop/xlib:$F/lib/dummy:$F/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1} OPENBLAS_NUM_THREADS=1
V

[ -x mamba/envs/cad/bin/ccx ] || bin/micromamba create -y -q --channel-priority flexible -c conda-forge -n cad python=3.12 ocp gmsh python-gmsh calculix \
  numpy scipy pandas matplotlib meshio trimesh pyvista networkx shapely sympy numba pillow ffmpeg nodejs=22 openblas zstd \
  xorg-libx11 xorg-libxi xorg-libxxf86vm xorg-libxfixes xorg-libxrender xorg-libsm xorg-libice libxkbcommon libgl libegl
mkdir -p xlib; for l in GL GLX GLdispatch EGL X11 X11-xcb Xi Xxf86vm Xfixes Xrender Xext SM ICE xcb Xau Xdmcp xkbcommon uuid; do for f in mamba/envs/cad/lib/lib$l.so.*; do if [ -e "$f" ]; then ln -sf "$S/$f" xlib/; fi; done; done
say 'CAD, meshing, CalculiX'
mamba/envs/cad/bin/python -c 'import build123d, ngsolve, cantera, openturns, casadi' 2>/dev/null || mamba/envs/cad/bin/pip install -q build123d==0.13.0 ezdxf manifold3d ngsolve \
  bd_warehouse cantera CoolProp pypdf playwright openturns casadi control python-fcl pymoo ht embreex
say 'Python packages'

# OpenFOAM 1912 as Debian builds it. Not conda-forge's: its wall friction is wrong
if [ ! -x of/usr/bin/simpleFoam ]; then
  mkdir -p of; ( cd of; for p in libopenfoam openfoam; do
    curl -fsSLO "https://deb.debian.org/debian/pool/main/o/openfoam/${p}_1912.200626-3+b1_amd64.deb"
    if command -v dpkg-deb >/dev/null; then dpkg-deb -x ${p}_*.deb .; else mkdir -p x; ( cd x; ar x ../${p}_*.deb; tar xf data.tar.* -C .. ); rm -rf x; fi; rm -f ${p}_*.deb
  done ); fi
say 'OpenFOAM'

[ -d page/node_modules/three ] || { mkdir -p page; ( cd page; PATH=$S/mamba/envs/cad/bin:$PATH npm init -y >/dev/null; PATH=$S/mamba/envs/cad/bin:$PATH npm install --silent --no-audit --no-fund three meshoptimizer fflate esbuild ); }
[ -x "$HOME/check-python/bin/python" ] || python3 "$HERE/check/jail.py" provision here "$HOME/check-python"
bin/micromamba clean -a -y -q || true

# slot cad|solve|page COMMAND...: one heavy job of each kind at a time, in order of arrival, each held to 3.5 GB, so that four agents do not kill each other's work
cat > bin/slot <<'Q'
#!/usr/bin/env python3
import fcntl, os, resource, subprocess, sys, time
KINDS = ('cad', 'solve', 'page'); FULL = 5e9                                    # no job starts while the agents and jobs hold more than this
if len(sys.argv) < 3 or sys.argv[1] not in KINDS: sys.exit('slot cad|solve|page COMMAND...')
kind, command = sys.argv[1], sys.argv[2:]
if os.environ.get('SLOT_HELD'): sys.exit(subprocess.call(command))               # started by a job that already has its place
def used():
    try: return next(int(l.split()[1]) for l in open('/sys/fs/cgroup/memory.stat') if l.startswith('anon '))
    except Exception: return 0
where = os.path.expanduser('~/shop/slots'); os.makedirs(where, exist_ok=True); began = told = time.time(); mine = f'{kind}.{began:017.3f}.{os.getpid()}'
ticket = open(f'{where}/{mine}', 'w'); fcntl.flock(ticket, fcntl.LOCK_EX); place = None
def first():
    for name in sorted(n for n in os.listdir(where) if n.startswith(kind + '.')):
        if name == mine: return True
        try:
            with open(f'{where}/{name}') as f: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); os.remove(f'{where}/{name}')   # nobody holds it: its owner is dead
        except BlockingIOError: return False
        except FileNotFoundError: pass
    return True
try:
    while place is None:
        if first() and used() < FULL:
            f = open(f'{where}/place-{kind}', 'a')
            try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); place = f; break
            except BlockingIOError: f.close()
        if time.time() - told > 600: told = time.time(); print(f'[slot] {kind} has waited {told - began:.0f} s; {used()/1e9:.1f} GB in use', file=sys.stderr, flush=True)
        time.sleep(.5)
finally:
    if os.path.exists(f'{where}/{mine}'): os.remove(f'{where}/{mine}')
    ticket.close()
most = float(os.environ.get('SLOT_GB', 3.5)) * 1e9
def hold():
    if kind != 'page': resource.setrlimit(resource.RLIMIT_DATA, (int(most), int(most)))
print(f'[slot] {kind} starts after {time.time() - began:.0f} s', file=sys.stderr, flush=True); t = time.time()
code = subprocess.call(command, env=dict(os.environ, SLOT_HELD='1', OMP_NUM_THREADS='1'), preexec_fn=hold)
print(f'[slot] {kind} ended with {code} after {time.time() - t:.0f} s', file=sys.stderr, flush=True); sys.exit(code)
Q
chmod +x bin/slot; . ./env.sh

# Each program does one small thing here, or the workshop is not ready
python - <<'P'
import build123d, gmsh, ngsolve, cantera, openturns, casadi, control, CoolProp.CoolProp as C
assert abs(build123d.Box(10, 20, 30).volume - 6000) < 1e-6
assert abs(C.PropsSI('D', 'T', 108.4, 'P', 5e7, 'Oxygen') / 1190 - 1) < .1
print('build123d', build123d.__version__, '| gmsh', gmsh.__version__, '| ngsolve', ngsolve.__version__, '| cantera', cantera.__version__)
P
(ccx -v || true) | grep Version
( cd "$TMPDIR"; rm -rf cavity; cp -r "$(find "$F" -type d -path '*icoFoam/cavity/cavity' | head -1)" cavity; cd cavity; blockMesh >log 2>&1; icoFoam >>log 2>&1; tail -3 log | head -1 ) || { echo 'OpenFOAM does not run'; exit 1; }
printf 'part,file\nnut,nut.step\n' > "$TMPDIR/parts.csv"; printf 'a,b,kind,least,most,on\n' > "$TMPDIR/joints.csv"
( cd "$TMPDIR"; python - <<'P'
# a true 12-point nut: once refused as a curve cut into flats
from build123d import *
with BuildPart() as p:
    with BuildSketch(): RegularPolygon(10, 6, major_radius=False); RegularPolygon(10, 6, major_radius=False, rotation=30)
    extrude(amount=8)
    with BuildSketch(): Circle(5)
    extrude(amount=8, mode=Mode.SUBTRACT)
export_step(p.part, 'nut.step')
P
"$HOME/check-python/bin/python" "$HERE/check/bench.py" parts "$TMPDIR" | tail -1 )
node --version; say 'the workshop stands'; df -h "$HOME" | tail -1; nproc; free -g 2>/dev/null | sed -n 2p
