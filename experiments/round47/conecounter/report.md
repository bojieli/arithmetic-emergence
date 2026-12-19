# Varying the internal counter with spatial returns excluded

Repeat the bounded causal calculation in cone with T=640 and internal periods 10,20,40,80. The spatial dependency region now has maximal radius 323. Reflection includes residue reversal as before. The largest padded slice uses 5,484,050,000 doubles. The signal is the signed sum of joint minus separate amplitudes at four detectors. Against the period 80 comparator, period 40 gives 0.955% cumulative mismatch through tick 120, 15.95% at 240 and 71.98% at 640. Spatial wrapping cannot explain these differences. The counter period changes the dynamics.

Compile cone.cu using nvcc -O3 --fmad=false -arch=sm_90 and run with arguments 640 and each period in order 20,40,80,10. The archived samples.txt includes four hardware metadata lines which the analysis ignores. Run python3 run.py. Each GPU computation is in double precision.
