# Reproduction

Run from this folder with Python 3. Figure generation additionally uses rsvg-convert.

~~~sh
set -e
for m in protocol forecast data;do shasum -a 256 -c "$m.sha256";done
python3 certify.py
python3 run.py --predict
python3 run.py
python3 figure.py
~~~

The integer script verifies every residue parity, both edge supports and the symmetry of derivative stencils. The all-time induction appears in proof.md. The direct field solver applies the periodic ordinary equation described in [R247](../../round247/resonance/theorem.md). The polynomial coefficients use the [R278 convention](../../round278/background/methods.md), now with unequal envelope widths. The parameter s is the first width, width is the second width and shift is the sign of the angular perturbation. The Gaussian background scale is fixed at 104 sites.

For an authorized fresh CUDA run use a copy without forecast.txt and raw.txt. Invoke python3 prepare.py then python3 acquire.py jet. This uses GPU 1 on cloudml and a temporary build. The file forecast.txt supplies the mixed coefficients of the free quadratic, centered interaction and further correction per site. It also records the isolated free energy, followed by the isolated scalar at the center, 48 on-line locations and one off-axis location. Save the predicted contrasts before direct acquisition.

~~~sh
python3 run.py --predict
shasum -a 256 predictions.json forecast.txt > forecast.sha256
python3 acquire.py direct
python3 run.py
~~~

Each of the 18 direct cases has six signs and nine energies including launch. Rows record case, two signs, periods, free quadratic, centered addition, further correction and the uniform kinetic term included in the free energy. Raw changes are combined using decimal arithmetic. The inherited vacuum Fourier launcher is unused because its original source assumes equal widths. The normalization here comes from a separate zero-background coefficient evolution for each orientation. The included CUDA programs need no generator. Local hashes are integrity checks without external timestamps.
