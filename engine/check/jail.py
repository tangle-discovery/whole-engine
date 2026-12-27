"""The Python this check runs in: the CAD kernel, numpy, and the shared libraries the kernel is linked to, which a
machine without a screen lacks.

  python3 jail.py provision here DIR    builds it in a folder of your own; then DIR/bin/python bench.py parts FOLDER

It needs x86-64 Linux with curl, tar and any Python 3, and about 550 MB. Nothing is installed outside DIR, and every
download is held to its sha256. A judge with a Python of its own cannot be bent by what the makers install."""
import shlex
import subprocess
import sys

JAIL_PYTHON = "$HOME/check-python"
JAIL_REQUIREMENTS = """\
cadquery-ocp-novtk==8.0.1.1.0 --hash=sha256:9df1e3700016bee819c0a8627880f37de47540eef63e8adb368f659a0fdeff78
cadquery-ocp-proxy==8.0.1.1.0 --hash=sha256:98c71bb60cfb651afe179b134ab88580fd75384fce0cc6d633f727002cd18abd
numpy==2.5.5 --hash=sha256:704d819265e5d1064d932968e9ee85fff2103ccc78c05b878c06943ba27b8507"""
PYTHON = ('https://github.com/astral-sh/python-build-standalone/releases/download/20261215/'
          'cpython-3.12.16%2B20261215-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz',
          '482ab7e324d42b0701f9ae88a8a86e9591b84a9a89d69e91d760796474609aad')
MAMBA = ('https://conda.anaconda.org/conda-forge/linux-64/micromamba-2.9.0-0.tar.bz2',
         '8761c382127e6363bd9e0a2451aa3ef90d071a79133f736e2f759a3bf13040dd')
LIBRARIES = """\
libexpat-2.11.0-hd2095e1_0 f81a13d80aa62aa6cba1ab54cce5262eea4f2a05979a0c35d0fe979f0ea94600
libzlib-1.3.2-hc0fcb76_4 0b0ff174da9faea7d76cbb844cc6bc566a1bb2ab7a03d1d4d2959ea984d247c3
libuuid-2.42.4-hcfc3c73_1 0e2e8f2daa9306e67f046e31092d637431d8cf0a26c407ab22401d108c2d4631
libpng-1.6.59-h922cc85_0 c7381be8ef713501f6cd2f5ad473e401f2edeaec3c46788296b8dbf0de165e15
libfreetype6-2.15.0-h2c64f3f_2 27c6844f290e6ebf3db8ddc0844401b97465235e6fa55fec56eaccd9571d6394
libfreetype-2.15.0-hfc2019e_2 050e518eb1df676667902fdc9678dcefa909c065606332bd0d78c1bc61120ed1
fontconfig-2.18.4-h4db4eae_0 0bc4c652727b3f9002d6a04c58823a3afc48ecd8c09b1ce5b2760bb5978d192e
bzip2-1.0.8-hda65f42_10 1a0d382c515ebf55f8ee1f38c8b81bc95af5c2acc42ad53b66bc5df932032f96
libgomp-16.2.0-he0feb66_10 8f10809bcc745bca927dabc57eac358045e22aa1382a07af40253d2c55b9dfd8
_openmp_mutex-4.5-20_gnu 1dd3fffd892081df9726d7eb7e0dea6198962ba775bd88842135a4ddb4deb3c9
libgcc-16.2.0-ha9f2e26_10 33ebbb8512f7df4586553b20f8b3639cb7c317eff04f77157a24d5c5d9b7f108
libstdcxx-16.2.0-h934c35e_10 e1f2d7ab4cbb175629a609b0386d20db4ef0b7da3dcf2775c130fd0a994ddb44
pthread-stubs-0.4-h7cc23a3_1004 4a44fd00ea73b79ca2c89b0727b9ccf61c506ead71e67a9abfa4c590042b5a4a
xorg-libxau-1.0.12-h7cc23a3_2 3ec065b94554dc48a4ca582a960a5484bc166b26e83ce0954653e08d17e8bd53
xorg-libxdmcp-1.1.5-h7cc23a3_2 8a095df9bc1d2e50f2504ce8858a047ae29ea634aad6cc0b43298c63361da6d9
libxcb-1.17.0-hb83e432_3 38021f35547021762c04860d1c9f2d3186b83e090e5f1773216045de06cf10cc
xorg-libx11-1.8.14-hb83e432_0 1815dc9900bf3a4678caeb343bccbbc74cd5e5a5ff3f6e0a2c01c5e19cd9d30b
xorg-libxext-1.3.7-h7cc23a3_1 aa9bbe8b278aacc194e280ff5037f9f9a1f2c5b33ed97de8e7f01cfbe90dda43
xorg-libxrender-0.9.13-h7cc23a3_0 008d610d6ec1d021ad678024afd5dcf534ff84d9c1e9d2877ff36d112c89896f
libglvnd-1.7.1-ha4b6fd6_1 1679deba9200609815258ab4dcca4101230f9b25d09d89aadd442a727d00fd9d
libglx-1.7.1-ha4b6fd6_1 2704f777b4e0a017a8480950a8e16f2fa4d79c28e0bf52352d2431e28b79318d
libgl-1.7.1-ha4b6fd6_1 fa660daf2975299784661885dbb31007df30433a4d61aaf3500ded37558807a3"""

BUILD = r"""
build() {
set -euo pipefail
D=$1; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; rm -rf "$D"; mkdir -p "$(dirname "$D")"
CA=${SSL_CERT_FILE:-${CURL_CA_BUNDLE:-}}     # a box behind a proxy has a certificate of its own
if [ -n "$CA" ]; then export CURL_CA_BUNDLE=$CA PIP_CERT=$CA MAMBA_SSL_VERIFY=$CA; fi
unset LD_LIBRARY_PATH PYTHONPATH PYTHONHOME; export PYTHONNOUSERSITE=1
fetch() { curl -fsSL --retry 3 -o "$1" "$2"; echo "$3  $1" | sha256sum -c --quiet; }
fetch "$T/python.tar.gz" "$PYTHON_URL" "$PYTHON_SUM"; mkdir "$D"
tar xzf "$T/python.tar.gz" -C "$D" --strip-components=1 --no-same-owner
[ -e "$D/bin/python" ] || ln -s python3 "$D/bin/python"
printf '%s\n' "$REQUIREMENTS" > "$T/requirements.txt"
"$D/bin/python" -m pip install -q --disable-pip-version-check --require-hashes -r "$T/requirements.txt"
L=$(echo "$D"/lib/python3*/site-packages/cadquery_ocp_novtk.libs); [ -d "$L" ]
# Whatever shared library the jail would lack goes beside the kernel's own. A library counts only where
# the jail looks for it: in this folder or under /usr.
cat > "$T/lacks.py" <<'END'
import os, re, sys
try:
    import OCP.BRepExtrema
except ImportError as error:
    missing = re.match(r"(lib[^: ]*): cannot open", str(error))
    if not missing:
        raise
    print(missing[1])
else:
    used = {line.split()[-1] for line in open("/proc/self/maps") if ".so" in line}
    seen = ("/usr/", "/lib", os.path.realpath(sys.argv[1]) + "/")
    print(*[re.sub(r"(\.so\.\d+).*", r"\1", os.path.basename(path)) for path in used if not path.startswith(seen)])
END
while libs=$("$D/bin/python" "$T/lacks.py" "$D"); [ -n "$libs" ]; do
  if [ ! -d "$T/env" ]; then
    fetch "$T/mamba.tar.bz2" "$MAMBA_URL" "$MAMBA_SUM"
    "$D/bin/python" -I - "$T/mamba.tar.bz2" "$T" <<< '
import sys, tarfile
tarfile.open(sys.argv[1]).extract("bin/micromamba", sys.argv[2], filter="data")'
    echo @EXPLICIT > "$T/lock"; while read -r name sum; do
      echo "https://conda.anaconda.org/conda-forge/linux-64/$name.conda#sha256:$sum"; done <<< "$LIBRARIES" >> "$T/lock"
    MAMBA_ROOT_PREFIX=$T/m "$T/bin/micromamba" create -y -q -p "$T/env" --file "$T/lock" > "$T/log" 2>&1 ||
      { tail -20 "$T/log"; exit 1; }
  fi
  new=
  for lib in $libs; do
    [ ! -e "$L/$lib" ] || continue
    [ -e "$T/env/lib/$lib" ] || { echo "the CAD kernel needs $lib, and no pinned package has it"; exit 1; }
    cp -L "$T/env/lib/$lib" "$L/"; new="$new $lib"
  done
  [ -n "$new" ] || { echo "the CAD kernel still takes these from where no jail can see them: $libs"; exit 1; }
  echo "added$new"
done
"$D/bin/python" -c 'import sys, OCP.BRepExtrema; print("ready:", sys.executable, sys.version.split()[0])'
}
build "$1" < /dev/null
"""


def provision(host, folder=JAIL_PYTHON):
    words = dict(REQUIREMENTS=JAIL_REQUIREMENTS, LIBRARIES=LIBRARIES, PYTHON_URL=PYTHON[0],
                 PYTHON_SUM=PYTHON[1], MAMBA_URL=MAMBA[0], MAMBA_SUM=MAMBA[1])
    script = ''.join(f'{name}={shlex.quote(text)}\n' for name, text in words.items()) + f'set -- "{folder}"\n' + BUILD
    if host != 'here': sys.exit(__doc__)
    command = ['bash', '-s']
    return subprocess.run(command, input=script, text=True).returncode


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] != 'provision':
        sys.exit(__doc__)
    sys.exit(provision(*sys.argv[2:4]))
