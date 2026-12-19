# R1141 · Independent space refinement of the speed .5 axial clock

Repeat R1126 at h=.5, dt=.05, T=8000. Set both reference and moving cylinders R=4800, z=±7000. R1126 used this geometry for motion, R1123 rest z=±6000 and R1116 z=±5600. Their detector difference is below 3×10⁻¹⁵ at h=1. The travel bounds still hold. Same physical grids of output times, same detector apertures, twofold refinement of sensor banks in space. A .5 step along z per lab tick now lands directly on a node. Both solvers use the same fourth-order spatial operator.

Measure the R1126 matched slope, inverse windows ≥1000 and ≥3000, peak discrepancy over common endpoint intervals, E100, current and phase amplitude criteria. Compare reference fields at both h before stationary calibration. Predict the matched slope change using the fixed free-carrier model in R1126 transfer.py with K²=4sin²(kh/2)[1+sin²(kh/2)/3]/h² at k=γmv. Add the trend on common ages to the observed h=1 phase, then invert through the h=1 reference. Allow ±2 ppm on matched change and ±10 ppm on worst error. Require the worst ≥1000 below 150 ppm and report failures at 500 ppm as before. No dt change or tilt claim here. 

Use cloudml3 GPU5 and GPU7 if free. Each arm uses 9601×28001 sites and requires <26 GB GPU memory. Check maximum offset 5n < 2³¹ and actual memory before allocating. No other job may be stopped.
