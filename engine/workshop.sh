#!/usr/bin/env bash
# The workshop for this engine on 64-bit Linux, without root: CAD, meshing, strength, flow, chemistry, controls, page tools and the judge.
# Everything lands in ~/shop and ~/check-python. Run it again after a failure: what is there is skipped. Then `. ~/shop/env.sh` in every shell.
# A line that fails is mended here, so that the next play inherits the cure.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); S=$HOME/shop; mkdir -p "$S/bin" "$S/xlib" "$HOME/tmp"; cd "$S"
say() { printf '%s  %s  %s used, %s free\n' "$(date +%H:%M:%S)" "$1" "$(du -sh "$S" | cut -f1)" "$(df -h --output=avail "$S" | tail -1 | tr -d ' ')"; }
rm -f env.sh bin/slot; cat > env.sh <<'V'
# Read-only on purpose, like bin/slot: the setup.sh of the skill machine-making writes the same two files and now stops at its first line that does
OF=$HOME/shop/of/usr
export MAMBA_ROOT_PREFIX=$HOME/shop/mamba TMPDIR=$HOME/tmp PIP_NO_CACHE_DIR=1 NODE_PATH=$HOME/shop/page/node_modules
export WM_PROJECT_DIR=$OF/share/openfoam FOAM_TUTORIALS=$OF/share/doc/openfoam-examples/examples
export PATH=$HOME/shop/mamba/envs/cad/bin:$HOME/shop/bin:$HOME/shop/page/node_modules/.bin:$OF/bin:$PATH
export LD_LIBRARY_PATH=$HOME/shop/xlib:$OF/lib/dummy:$OF/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1} OPENBLAS_NUM_THREADS=1
# A computer behind a proxy has a certificate of its own; each program must be told, now and at every later install
CA=${CURL_CA_BUNDLE:-${SSL_CERT_FILE:-}}
if [ -n "$CA" ]; then export CURL_CA_BUNDLE=$CA MAMBA_SSL_VERIFY=$CA PIP_CERT=$CA REQUESTS_CA_BUNDLE=$CA NODE_EXTRA_CA_CERTS=${NODE_EXTRA_CA_CERTS:-$CA} GIT_SSL_CAINFO=${GIT_SSL_CAINFO:-$CA}; fi
V
. ./env.sh

[ -x bin/micromamba ] || curl -fsSL --retry 3 https://conda.anaconda.org/conda-forge/linux-64/micromamba-2.0.5-0.tar.bz2 | tar xj -C "$S" bin/micromamba
# No `ocp` here: build123d brings the CAD kernel from PyPI, and two of them in one Python overwrite each other
[ -x mamba/envs/cad/bin/ccx ] || { rm -rf mamba/envs/cad; bin/micromamba create -y -q --channel-priority flexible -c conda-forge -n cad python=3.12 gmsh python-gmsh calculix \
  numpy scipy pandas matplotlib meshio trimesh pyvista networkx shapely sympy numba pillow ffmpeg nodejs=22 openblas zstd \
  xorg-libx11 xorg-libxi xorg-libxxf86vm xorg-libxfixes xorg-libxrender xorg-libsm xorg-libice libxkbcommon libgl libegl; }
for l in GL GLX GLdispatch EGL X11 X11-xcb Xi Xxf86vm Xfixes Xrender Xext SM ICE xcb Xau Xdmcp xkbcommon uuid expat; do for f in mamba/envs/cad/lib/lib$l.so.*; do if [ -e "$f" ]; then ln -sf "$S/$f" xlib/; fi; done; done
say 'CAD, meshing, CalculiX'
python -c 'import build123d, ngsolve, cantera, openturns, casadi, embreex, fcl' 2>/dev/null || python -m pip install -q build123d==0.13.0 ezdxf manifold3d ngsolve \
  bd_warehouse cantera CoolProp pypdf playwright openturns casadi control python-fcl pymoo ht embreex
say 'Python packages'

# OpenFOAM 1912 as Debian builds it. Not conda-forge's: its wall friction is wrong. Build -1+b1 runs from glibc 2.33 on, -3+b1 needs 2.38. The examples hold
# the known cases; their Allrun scripts do not work here, start the programs by name. No compiler: no `codeStream`, no `coded` boundary, no `#calc`
if [ ! -d "$FOAM_TUTORIALS" ]; then
  mkdir -p of; while read -r name sum; do
    curl -fsSL --retry 3 -o of/x.deb "https://deb.debian.org/debian/pool/main/o/openfoam/$name.deb"; echo "$sum  of/x.deb" | sha256sum -c --quiet
    python - of/x.deb of <<'P'
import io, sys, tarfile
b, k = open(sys.argv[1], 'rb').read(), 8                                          # a .deb is an `ar` archive; neither `ar` nor `dpkg-deb` need be here
while k < len(b):
    name, size = b[k:k+16].decode().strip(' /'), int(b[k+48:k+58])
    if name.startswith('data.tar'): tarfile.open(fileobj=io.BytesIO(b[k+60:k+60+size])).extractall(sys.argv[2], filter='tar')
    k += 60 + size + size % 2
P
    rm -f of/x.deb
  done <<'V'
libopenfoam_1912.200626-1+b1_amd64 f804a7226daddd197924f151f08340320ecca17b71a9756703c9b58b5bdbb249
openfoam_1912.200626-1+b1_amd64 c860fc6732b4cf9f942c07ffe304f85a8d6a7f3b0e12d8a8a12a89da0a897b47
openfoam-examples_1912.200626-1_all cf2060b848b9e4e95b69c57f70fdd9b96310db7399f0c538280caca750fb2a37
V
fi
# What this computer lacks comes from the Python above. Boost, FFTW and readline stay out: only renumberMesh, noise and setSet want them
for l in $(ldd "$OF"/bin/*Foam "$OF/bin/blockMesh" 2>/dev/null | awk '/=> not found/{print $1}' | sort -u); do if [ -e "mamba/envs/cad/lib/$l" ]; then ln -sf "$S/mamba/envs/cad/lib/$l" "$OF/lib/"; fi; done
say 'OpenFOAM'

[ -x page/node_modules/.bin/esbuild ] || { mkdir -p page; ( cd page; npm init -y >/dev/null; npm install --silent --no-audit --no-fund --cache "$HOME/tmp/npm" three meshoptimizer fflate esbuild ); rm -rf "$HOME/tmp/npm"; }
"$HOME/check-python/bin/python" -c 'import OCP.BRepExtrema' 2>/dev/null || python "$HERE/check/jail.py" provision here "$HOME/check-python"
bin/micromamba clean -a -y -q || true
say 'page tools and the judge'

# look PAGE.html [OUTDIR]: what a visitor sees, on a phone and a large screen, while it moves; prints page errors and size
cat > bin/look <<'L'
#!/usr/bin/env python
import os, sys, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
page, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2] if len(sys.argv) > 2 else 'look'); out.mkdir(parents=True, exist_ok=True)
exe = shutil.which('chromium') or '/nix/profile/bin/chromium'
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=exe, args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    for name, w, h, phone in (('phone', 390, 844, True), ('large', 1440, 900, False)):
        c = b.new_context(viewport={'width': w, 'height': h}, has_touch=phone, is_mobile=phone, ignore_https_errors=True, offline=True)
        t = c.new_page(); t.on('pageerror', lambda e, n=name: print(n, 'ERROR', e)); t.on('request', lambda r, n=name: r.url.startswith('http') and print(n, 'NETWORK', r.url))
        t.goto(page.as_uri(), wait_until='load')
        for s in (1, 3, 6): t.wait_for_timeout(1000 * (s - (0 if s == 1 else 1 if s == 3 else 3))); t.screenshot(path=out / f'{name}-{s}s.png')
        c.close()
    b.close()
print(f'{page.stat().st_size / 2**20:.2f} MB; pictures in {out}/')
L
chmod +x bin/look

# slot cad|solve|page COMMAND...: one heavy job of each kind at a time, in order of arrival, each process of cad and solve held to 3 GB, so that four agents do not kill each other's work
cat > bin/slot <<'Q'
#!/usr/bin/env python3
import fcntl, glob, os, resource, subprocess, sys, time
KINDS = ('cad', 'solve', 'page'); FULL = 5e9                                    # no job starts while the agents and jobs hold more than this
if len(sys.argv) < 3 or sys.argv[1] not in KINDS: sys.exit('slot cad|solve|page COMMAND...')
kind, command = sys.argv[1], sys.argv[2:]
if os.environ.get('SLOT_HELD'): sys.exit(subprocess.call(command))               # started by a job that already has its place
def used():
    try: return next(int(l.split()[1]) for l in open('/sys/fs/cgroup/memory.stat') if l.startswith('anon '))
    except Exception: pass
    total = 0                                                                   # no such file here: add up the processes this computer shows
    for f in glob.glob('/proc/[0-9]*/statm'):
        try: n = open(f).read().split(); total += (int(n[1]) - int(n[2])) * 4096
        except OSError: pass
    return total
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
most = float(os.environ.get('SLOT_GB', 3)) * 1e9
def hold():
    if kind != 'page': resource.setrlimit(resource.RLIMIT_DATA, (int(most), int(most)))
print(f'[slot] {kind} starts after {time.time() - began:.0f} s', file=sys.stderr, flush=True); t = time.time()
code = subprocess.call(command, env=dict(os.environ, SLOT_HELD='1', OMP_NUM_THREADS='1'), preexec_fn=hold); peak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss * 1024
print(f'[slot] {kind} ended with {code} after {time.time() - t:.0f} s; its largest process held {peak/1e9:.1f} GB' + (f' of {most/1e9:g} allowed' if kind != 'page' else ''), file=sys.stderr, flush=True); sys.exit(code)
Q
chmod 555 bin/slot; chmod 444 env.sh

# Each program does one small thing here, or the workshop is not ready
python - <<'P'
import build123d, gmsh, ngsolve, cantera, openturns, casadi, control, CoolProp.CoolProp as C
assert abs(build123d.Box(10, 20, 30).volume - 6000) < 1e-6
assert abs(C.PropsSI('D', 'T', 108.4, 'P', 5e7, 'Oxygen') / 1190 - 1) < .1
print('build123d', build123d.__version__, '| gmsh', gmsh.__version__, '| ngsolve', ngsolve.__version__, '| cantera', cantera.__version__)
P
(ccx -v || true) | grep Version
T=$HOME/tmp/trial; rm -rf "$T"; mkdir "$T"; cp -r "$FOAM_TUTORIALS/incompressible/icoFoam/cavity/cavity" "$T/"
if ( cd "$T/cavity" && blockMesh && icoFoam ) > "$T/log" 2>&1 && [ -s "$T/cavity/0.5/U" ]; then echo 'OpenFOAM: cavity solved'; else tail -5 "$T/log"; echo 'OpenFOAM does not run'; exit 1; fi
mkdir "$T/nut"; printf 'part,file\nnut,nut.step\nring,ring.step\n' > "$T/nut/parts.csv"; printf 'a,b,kind,least,most,on\nnut,ring,fixed,0,0.02,\n' > "$T/nut/joints.csv"
( cd "$T/nut"; python - <<'P'
# a true 12-point nut on a ring: the nut was once refused as a curve cut into flats
from build123d import *
with BuildPart() as p:
    with BuildSketch(): RegularPolygon(10, 6, major_radius=False); RegularPolygon(10, 6, major_radius=False, rotation=30)
    extrude(amount=8)
    with BuildSketch(): Circle(5)
    extrude(amount=8, mode=Mode.SUBTRACT)
export_step(p.part, 'nut.step'); export_step(Pos(0, 0, -1) * (Cylinder(14, 2) - Cylinder(5.1, 2)), 'ring.step')
P
)
"$HOME/check-python/bin/python" "$HERE/check/bench.py" parts "$T/nut"
echo 'import { Vector3 } from "three"; console.log("three.js bundled:", new Vector3(3, 4, 0).length())' | esbuild --bundle --platform=node --log-level=error | node
# The page maker's eyes. The browser belongs to the play's computer and does not come from here
if command -v chromium >/dev/null || [ -x /nix/profile/bin/chromium ]; then echo '<h1>shop</h1>' > "$T/look.html"; look "$T/look.html" "$T/look"; else echo 'look: no chromium on this computer, so no page can be photographed here'; fi
node --version; rm -rf "$T"; say 'the workshop stands'; df -h "$HOME" | tail -1; nproc; { free -g 2>/dev/null || true; } | sed -n 2p
