# How many ticks are safe in a fixed spatial box?

Repeat the round 46 compact pulse experiment through 1,440 ticks. The square transverse width m is 10,40,80,160,320,480 or 640. Axial length is m+1 except for the original length nine. There are five residues. For each of four detectors sum the signed amplitudes over the counter and subtract the two separate signals from their joint signal. Compare to the largest periodic box. Use both cumulative and trailing 120-tick relative Euclidean waveform errors, pooled over detectors. This differs from the separate-residue error in round 46.

For width 80 the trailing error is zero to recorded precision at 240 ticks, 0.056% at 720 and 120% at 960. Width 160 differs by less than one part in a million throughout the tested windows. Widths 320 and 480 match the 640 reference to recorded precision. The independent causal calculation in cone checks the reference. These results do not transfer to extended initial states or to the size of the internal period.

Compile sweep.cu with nvcc -O3 --fmad=false -arch=sm_90. Concatenate runs with arguments 0,1,2,3 to samples.txt. The three recorded channels per detector are the residue-zero field, signed sum and sum of squares. Python3 run.py uses the signed sum.
