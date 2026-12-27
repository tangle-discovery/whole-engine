# workshop.sh: where it is most likely to fail, and what to do then

For a computer with 2 cores, 8 GB and 20 GB. The script has never been run as a whole, so the order below is judgement, not experience. Write what really happened into this file.

**Always first:** read the log, mend the line in the script, run it again. What is finished is skipped. Never go round it by hand: the next play inherits only the script.

1. **The whole script: your shell cuts it off.** It may take longer than one command is allowed to. Sign: it ends without an error in the middle of a step.
   Start it apart, then look every minute or two:
   `setsid nohup bash engine/workshop.sh > ~/workshop.log 2>&1 </dev/null &` and `tail -5 ~/workshop.log`. It is done when the log says "the workshop stands". Start it once; two at a time spoil each other.

2. **Line 29 or 130: `cannot open shared object file`.** The CAD kernel takes some libraries from the system, and a bare system lacks them. Every `import build123d` then fails.
   `libexpat.so.1` is in the list of line 27 already. Add another name there, without `lib` and `.so`, and run again.

3. **Line 24: `Killed`, exit 137, or no answer for long.** Choosing the packages takes much memory, and other agents hold some.
   Let nobody else compute until line 28 has printed. Run again; the half-made folder is removed by itself.

4. **Line 24: a package cannot be found or two do not fit.** conda-forge changes daily.
   The message names the package. Give it an older version, or take it out if it is `openblas`, `zstd`, `pandas` or `pyvista`. Never `gmsh`, `calculix`, `numpy`, `scipy`, `nodejs`.

5. **Line 29: pip finds no set that fits, or a download breaks.** Run `python -m pip install` with the same names but without `-q` to see which.
   `pymoo`, `ht`, `embreex`, `control`, `manifold3d` can wait: take them out of line 30, and `control` also out of line 131. `build123d` stays at 0.13.0, because `bd_warehouse` allows nothing from 0.14 on.

6. **Line 37: `404`, or the SHA-256 does not match.** Debian moves old files.
   Replace `https://deb.debian.org/debian/` with `https://snapshot.debian.org/archive/debian/20250101T000000Z/`. It holds the same three files. Never remove the SHA-256.

7. **Line 138: `OpenFOAM does not run`.** The five lines above it say why.
   `cannot open shared object file`: `ln -s ~/shop/mamba/envs/cad/lib/NAME ~/shop/of/usr/lib/`.
   `GLIBC_2.33 not found`: the system is too old, and there is no cure without root. Put `if false; then` … `fi` round lines 137 and 138, so that the trials after them still run, and mark the OpenFOAM rows "not solved, no program". Do not take conda-forge's build.

8. **Line 58: the judge's Python.** It loads about 550 MB from GitHub, PyPI and conda-forge.
   Run again. If it fails three times: the judge should also run with the shop's Python, which has the same kernel and numpy: `python engine/check/bench.py parts …`. Not tried. Then maker and judge share one CAD kernel; say so in `GAPS.md`.

9. **Any download: `certificate verify failed`, or `self-signed certificate`.** The proxy's certificate did not reach the program.
   `env | grep -i -E 'cert|ca_'` shows what is set. `SSL_CERT_FILE` or `CURL_CA_BUNDLE` must name a file that exists; then run again. Never switch the check of certificates off.

10. **Any line: `No space left on device`.** `df -h ~`, then `du -m --max-depth=3 ~ | sort -rn | sed -n 1,20p`.
    `~/shop/bin/micromamba clean -a -y` frees the package store; clear `~/tmp` when no job runs, because running jobs keep files there. If `~/shop/blender` or `~/shop/mamba/envs/fem` exists, the skill's `setup.sh` ran: delete these two and run `workshop.sh` again.

11. **Line 57 or 152: npm or esbuild.** Take `--silent` out to see the reason. This part does not stop solids or solves: go on with them, and mend it before hour 7, when the page begins.

12. **Line 151: the nut is refused.** Read the word in capitals on the refused row. `NOT SOLID` or `TRIANGLES`: build123d writes other STEP files than the judge knows; stop drawing until that is settled, for every part would fail the same way. `TOO LOOSE` or `OVERLAP`: the trial itself is wrong, not the judge.

13. **Line 154: `look` fails or finds no chromium.** Solids and solves go on. The page maker needs it by hour 7: look for `chromium` in `/nix/profile/bin`. If there is none, `python -m playwright install chromium`, then `ln -s "$(find ~/.cache/ms-playwright -name chrome -type f | sed -n 1p)" ~/shop/bin/chromium`, because `look` asks for that name. Not tried.

**Later, in the queue**

14. **A job never starts,** and after ten minutes says "has waited". The agents hold more than 5 GB (line 87). `ps -eo rss,etime,args --sort=-rss | sed -n 1,10p`; end only processes that you started.
15. **A job ends with `MemoryError`, "cannot allocate" or -11.** It asked for more than 3 GB (line 120). Coarser mesh first. `SLOT_GB=4 slot solve …` only when nothing else computes.
16. **`slot` answers `slot cad|render|page`.** The skill's `setup.sh` has overwritten it. Run `workshop.sh` again; it puts both files back.

**Minutes and gigabytes:** not known. `SOLVERS.md` adds up 5.1 GB; whoever runs it first writes the real numbers here: minutes, size of `~/shop` and `~/check-python`, lowest free disk, highest memory.
