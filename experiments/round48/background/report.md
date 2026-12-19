# Interaction on a nonzero background

This pilot extends the round 46 compact pair experiment to uniform initial amplitudes 0, 0.5, 1 and 2, with source and probe added at tick zero. Evolve the background alone as well. The interaction is the signed sum over residues of joint minus each separate launch plus the background. Compare six transverse widths 10 through 320 with axial length m+1 except the original length nine. Normalize the Euclidean error over four detectors and the last 60 ticks by the corresponding norm at 320.

At width 80 the last-window relative difference at tick 840 was 51.8% in vacuum and below 0.16% on all three nonzero backgrounds. At width 160 all four discrepancies were below $3\times10^{-14}$. These are comparisons to another periodic box. The outcome depends on signal norm as well as on the absolute size of the returned disturbance. The 840-tick results informed the longer protocol in round 49.

Compile background.cu with nvcc -O3 --fmad=false -arch=sm_90. Save concatenated executable outputs for arguments 0 through 3 to samples.txt. Python3 run.py replays the analysis.
