# R690 full cube validation

**The rotated, asymmetric launch still concentrates by time 1500.** On the coarse h=10 grid, E50 rises from 2.794 to 11.487 and E100 ends at 13.147. The axis-aligned E50 ends at 11.485. The positive dipole increases launch energy by 0.0157% relative to a rotated control with zero dipole.

| Quantity | Generic launch | Generic at 1500 | Axis at 1500 |
|---|---:|---:|---:|
| Center distance in R100 | .863 | .785 | <1e−12 |
| Center distance in whole cube | .681 | .675 | <1e−12 |
| RMS lengths along principal axes | 36.05, 38.90, 41.45 | 17.28, 18.95, 21.34 | 17.28, 18.95, 21.33 |
| Shape anisotropy | .0800 | .1230 | .1225 |
| Centered xyz skew | .000116 | .0000041 | <1e−12 |
| Inversion-odd displacement power fraction | .000211 | .000145 | <1e−24 |

The center remains within .867 of the origin at each sample. Shape anisotropy initially grows during contraction. The axis-aligned quadrupole component alone is misleading on the rotated launch, measuring .0425 at 1500 while the axis run reads .1403 despite nearly identical principal lengths. The odd seed partly translates the profile. Decreasing skew in one component cannot establish restoration of spatial symmetry. These checks address early formation, leaving long-time survival, boundary bias, unrestricted W dependence and general initial orientation open.

## Numerical checks

The CPU run (`cpu.log`) matches all eight inherited R675 columns within 4.7e−10 on 31 samples from 0 to 1500. The separately supplied CUDA pilots (`gpuverify.log`) reproduce the octant to 5.1e−11. Their two asymmetric launches swap the signed probes and reverse all centers and the raw xyz moment, preserving other outputs to 1.1e−10. CPU and CUDA agree within 1.1e−9 on every non-timing column for both the axis and asymmetric positive cases. The independent initial energy calculation (`launch.log`) contracts graph interactions in a five-function envelope basis with a separately implemented spatial stencil. At h=4 it matches the axis reference to 5e−11 and predicts generic E50=2.8423674, E100=10.323428 and total=14.0025034.

## Setup and diagnostics

The half-width is Nh. The 125 internal fields cover every site of the (2N+1)³ grid. The six faces retain R675's outgoing approximation, with a cubic sponge starting at max absolute coordinate 220. The common mode is free in the interior and damped in the sponge. The seed (`init.bin`) is identical to R675. W remains uniform. The fixed rotation maps coordinates by Rz(.43) Ry(−.71) Rx(.28), then applies the envelope with principal scales 70 times (1.15, 1/1.15, 1). Both field and velocity carrier envelopes gain ε(x−2y+3z) exp(−r²/2450)/(35√14). The narrow noise envelope is unchanged. There is no spatial projection or recentering.

Output positions are zero-based. Columns 0–7 retain time, E50, E100, total energy, mean at origin, mean at +100 on x, normalized xx−yy quadrupole, and internal standard deviation at origin. Columns 8–10 are the R100 energy center and 11–16 are normalized raw second moments xx yy zz xy xz yz. Column 17 is the R100 squared norm fraction in [u(r)−u(−r)]/2 for displacement u. Columns 18–20 are the total energy center, 21 is the normalized R100 raw xyz moment, 22 is the −100 probe, and 23 is elapsed seconds. The full-cube energy uses the R675 Laplacian estimator, which need not be locally positive. The apertures use squared gradients. The center and shape within R100 are conditional on that fixed aperture.

[Scoring](score.py) diagonalizes the centered R100 covariance. Shape equals the square root of 1.5 times the sum of squared deviations of its trace-normalized eigenvalues from 1/3. Centered xyz skew divides the centered mixed third moment by trace to the power 3/2. The late mean follows R675 over 30000 < t ≤ 40000.

## Reproduction from this directory

Use Python with NumPy. The included cube.cu is sufficient. Optional generate.py rebuilds it from the R675 source.

```sh
c++ -x c++ -DCPU -std=c++17 -march=native -ffast-math -O3 cube.cu -o /tmp/r690cpu
/tmp/r690cpu 32 10 .5 1500 1.15 220 .06 1 0 0 >axis.txt
/tmp/r690cpu 32 10 .5 1500 1.15 220 .06 1 1 .05 >generic_cpu.txt
/tmp/r690cpu 32 10 .5 150 1.15 220 .06 1 1 .05 >plus.txt
/tmp/r690cpu 32 10 .5 150 1.15 220 .06 1 1 -.05 >minus.txt
/tmp/r690cpu 32 10 .5 150 1.15 220 .06 1 1 0 >rot.txt
python verify.py axis.txt plus.txt minus.txt --rot rot.txt --Tpair 150
python launch.py
```

For independent CUDA verification, use the following in a fresh run directory with cube.cu and init.bin. Copy results back for analysis with the R675 reference available.

```sh
nvcc -O3 -std=c++17 -arch=native cube.cu -o cube
./cube 32 10 .5 1500 1.15 220 .06 1 0 0 >axis_gpu.txt
./cube 32 10 .5 1500 1.15 220 .06 1 1 .05 >plus_gpu.txt
./cube 32 10 .5 1500 1.15 220 .06 1 1 -.05 >minus_gpu.txt
python verify.py axis_gpu.txt plus_gpu.txt minus_gpu.txt
python cpucheck.py
./cube 80 4 .25 40000 1.15 220 .06 1 1 .05 >generic.txt
python launch.py generic.txt
python score.py generic.txt
```

The fine grid needs approximately 8 GiB each of host and device memory plus runtime overhead. A 64 5 .25 alternative keeps the half-width and halves the site count. For a fine parity control, repeat at h4 with rotation and dipole both zero and compare against ../../round675/open/main.txt via verify.py --reference with matched times. A drag-zero run and an N100 h4 run with layer 300 separately check sponge and face sensitivity.
