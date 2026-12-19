# Offline scoring and reproduction

Run in this directory using Python 3. The independent CPU check also requires a C++17 compiler. Plot conversion uses librsvg.

```sh
python3 run.py
python3 extra.py
python3 diffraction.py
python3 hold.py
python3 check.py
python3 verify.py
python3 figure.py
rsvg-convert packet.svg -o packet.png
```

The primary scores, width and horizon extensions, retrospective diffraction model and held-out forecasts are separate files. The raw mobile trials are packet0 through packet24. Index 10 is the empty control. Index 25 is a small verification calculation. Cases 19–24 are scored from extended*.txt with their first sixteen columns extracted to packet*.txt. All are full nonlinear updates. The independent CPU implementation recomputes the field on a small 20 × 20 × 40 box. Its energy subtraction directly evaluates two energies before subtraction. It verifies the GPU observables at ticks 0, 8, 16 and 24. The second verification checks the empty background, reflection of the direction of motion, independent trajectory fits and agreement at matched times across two volumes.

Each raw line has case index, tick, empty checkerboard peak, W center, real and imaginary components of the local clock, three totals followed by the same three inside the moving cylinder, two squared-field diagnostics, the weighted squared axial distance and the magnitude of the circular moment. The energy order is positive weight, remainder, signed excess. The two squared diagnostics are transverse radius squared times positive weight and the squared norm of the field displacement. Extended records append total counter energy, total action and their in-cylinder values.

## Correction and frozen inputs

The independent CPU check caught an error in a supplemental measurement kernel. The last negative W stride was absent from its offset list. The original evolution, prospective forecasts and primary scores were unaffected. The corrected kernel uses both signs of all twelve neighbors. We reran all six extra measurement trajectories, compared every original column and the two action columns, and found identical values. The supplemental counter-energy columns changed. Only the corrected versions are scored. The old manifest previous.sha256 and old measurement fragment previous.inc document the change. The input forecast digest for holdout.json is identical in both manifests. These records are internal integrity checks without independent time certification.

## Reacquiring data

Use an empty scratch copy and authorized access to GPU 1 on cloudml. Roundoff can vary by compiler and hardware. The larger-volume cases need over 26 GB of free GPU memory.

```sh
d=$(mktemp -d)
cp *.py *.cu *.cpp *.inc *.md *.sha256 cases.json prior.json holdout.json "$d/"
cd "$d"
python3 prepare.py
python3 launch.py
python3 extra.py --generate
python3 check.py --generate
python3 hold.py --generate
python3 run.py
python3 diffraction.py
python3 verify.py
```
