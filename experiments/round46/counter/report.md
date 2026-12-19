# Does increasing the counter period matter at fixed spatial size?

Repeat the GPU box protocol on an 80 by 80 by 81 base with counter periods p of 5, 10, 20 and 40. At each of four detectors sum the signed interaction field over all residues. The sources occupy one residue. Their initial norms are unchanged. Relative cumulative Euclidean error against period 40 through tick 240 is 79.9%, 65.3% and 39.5% at periods 5, 10 and 20. Period 40 is a comparison case, not a converged answer. At tick 20 these same errors are below 0.15%.

As a control, increase the Y shift from x to (p/5)x. Only residues divisible by p/5 can be reached. After mapping them back to the five original values, every recorded result agrees exactly with the original case. Extra unreachable states cannot repair an experiment. Increasing the period at fixed unit shift changes the physical response and the phases of fixed harmonic numbers.

Two double-precision GPU passes matched byte for byte. Compile counter.cu with nvcc -O3 --fmad=false -arch=sm_90 and redirect the executable output to samples.txt. Run python3 run.py to verify the mapped controls and analyze the archived GPU output.
