# Replay

The published analysis ran on the cloudml CPU. The GPU simulations used device 7 on cloudml2. No running remote process is needed to replay the archived measurements.

~~~sh
set -e
for name in protocol score data; do sha256sum -c "$name.sha256"; done
python3 run.py
python3 details.py
# Optional SVG and PNG rendering using rsvg-convert
python3 figure.py
~~~

Python 3 and NumPy suffice for analysis. To regenerate the original radial profiles in a copy, use profile.py with baseline.py, NumPy and SciPy. The copies profile16.bin and profile20.bin used by the simulation contain nine doubles for m, action, binding time, the five cell-vector entries and radial sample count, followed by the sampled matter and scalar profiles. The binding times are approximately 78.94 and 123.34. The source scripts and profile files were copied from R368. For reproduction use the archived profiles.

In a copy, python3 patch.py applies the readout and launch changes to canon.cu. python3 prepare.py writes jobs.txt and plan.json. The optional launch.sh and audit.sh wrappers are tied to the original device, expiration and host. To simulate one new trial on an authorized CUDA device use

~~~sh
nvcc -std=c++17 -arch=native -O3 motion.cu -o single
nvcc -std=c++17 -arch=native -O3 -DFP64 motion.cu -o double
head -1 jobs.txt | while read -r name exe args; do "./$exe" $args > repeat.dat; done
~~~

The first column is elapsed time, followed by 64 global and 17 moving-window columns. The formulas are in motion.cu and run.py. Index from zero within each block. The global first 57 columns retain the R368 convention. Columns 30 and 31 are canonical first and second harmonic proxies, 41 is radius squared times first-harmonic proxy, 57 through 59 are its spatial first moments, 60 the W second moment, and 61–63 the W moments of combined proxy, energy and first-harmonic signed rotation. The moving-window columns 0–3 contain action and energy at radii R and 2R. Columns 4–9 give the three complex phase readouts as real and imaginary pairs. Column 14 gives the coherent amplitude denominator. W positions and radii are in lattice steps.

The full results retain initial data, end measurements and first, last and full-window slopes. The regenerated series.json stores selected trajectories for the figure. The two 11-row replay tables check the original zero-gradient readouts at R368 box sizes. ref16.txt and ref20.txt are excerpts from the original R368 working files q16.txt and q20.txt.

The provenance folder preserves three original R368 source copies for comparison only. They are not launchers for this study. The independent full solver motion.cu is sufficient.
