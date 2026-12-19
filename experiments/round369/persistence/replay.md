# Replay

Keep this folder beside motion and diagnostic within round369. The long study imports the original scoring routines and calibration records. Use Python 3 and NumPy.

~~~sh
set -e
for i in protocol score transfer data; do sha256sum -c "$i.sha256"; done
python3 run.py
python3 details.py
python3 transfer.py
~~~

Every text file uses the [primary motion output](../motion/replay.md). Each matching binary is the [auxiliary centerline recording](../diagnostic/replay.md). The separate primary results and transfer results score the same trajectories. Running python3 design.py in a copy regenerates the original input matrix. The original wrapper has its own device, predecessor marker and cutoff.

~~~sh
nvcc -O3 -arch=native -std=c++17 diag.cu -o diag
head -1 jobs.txt | while read -r job args; do ./diag $args repeat.bin > repeat.dat; done
~~~

The closed label specifies periodic boundaries without damping. Damping-margin values in this group refer only to the nominal location that the buffer would have occupied. The half-duration comparison short uses the second quarter of the full record to match the late interval of the original shorter study. In the transfer file, the key full refers to the seven-feature calibrated rate, noscalar to omission of the fitted scalar feature, nobreath to omission of breathing descriptors and nocurv to omission of curvature. All these estimates retain the analytic scalar baseline and use measurements from the test window as inputs.

Use python3 figure.py with rsvg-convert for the optional illustration.
