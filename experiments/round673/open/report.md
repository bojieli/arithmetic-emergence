# R673 — Unpinned Cartesian Gaussian assembly

**Early concentration survives release of radial symmetry.** The selected R654 E14 Gaussian, stretched along one axis and compressed along another, more than quadruples its energy inside radius 50 by t=1500. Linear evolution of the same launch reduces this energy to 56% of its initial value. The nonlinear test uses 125 real internal fields, three spatial coordinates, no equilibrium tail, no mean pin and no prepared radial core. It retains three mirror planes and the W-uniform restriction. It tests focusing, with no inference of a branch match, generic formation or asymptotic survival.

## Matched launches

[init.py](init.py) decomposes the archived [R654](../../round654/formation/report.md) binary into Gaussians of widths 70 and 12. Reconstructing the original radial arrays gives maximum absolute error 4.45×10⁻¹⁶. Only the main width changes. In its squared radius replace x by x/1.15 and y by 1.15y. This preserves volume. Initial energy is 14.00030 including the small gradient change and the original seed 649 disturbance. The 125-field internal orientation and initial rotation remain deliberately selected.

The [CPU solver](cube.cpp) evolves X−1 and a previous time level on the octant [0,L]³. Even reflection imposes three mirror symmetries but no radial relation. The fourth-order Cartesian Laplacian becomes second order on each outermost pair of planes in that normal direction. Time integration is centered leapfrog. The radial control uses the original launch with the same Cartesian solver. A supplemental linear control replaces the orig force by its vacuum derivative with matched field and momentum. Energy apertures use synchronized velocities and local gradient energy with mirror multiplicities, so no extra 4π normalization applies.

| Launch | Initial E50 | E50 at 1500 | E100 at 1500 | E50 ratio |
|---|---:|---:|---:|---:|
| Stretched h10 dt=.5 L320 | 2.793 | 11.485 | 13.145 | 4.112 |
| Same dt=.25 | 2.793 | 11.512 | 13.133 | 4.122 |
| Same h8 | 2.828 | 11.485 | 13.154 | 4.062 |
| Same h6.4 | 2.842 | 11.483 | 13.152 | 4.040 |
| Same L400 | 2.793 | 11.474 | 13.136 | 4.108 |
| Sommerfeld only | 2.793 | 11.473 | 13.130 | 4.108 |
| Sponge only | 2.793 | 11.426 | 13.086 | 4.091 |
| Spherical h10 | 2.811 | 11.503 | 13.206 | 4.092 |
| Linearized stretched | 2.793 | 1.569 | 7.508 | .562 |
| R654 radial h1 dt=.05 | 2.919 | 11.561 | 13.204 | 3.961 |

All nonlinear Cartesian cases first doubled E50 at t=700 on 50-unit samples. The spherical control matches R654 at t1500 within .6% for E50 and .03% for E100. Initial E50 differs by 3.7% due in part to coarse shell counting. Treat the peak agreement as approximate. The stretched energy quadrupole ∫(x²−y²)e/∫r²e within radius 100 goes from .091 to .140. It vanishes to floating-point error in the spherical launch. Thus even at peak concentration the stretched case is measurably nonspherical.

The extended stretched run (`long.txt`) reproduces every recorded physical observable through 1500 at printed precision. Between t=1500 and 5000 its minimum sampled E50 was 7.595 and E100 was 10.826. At t=5000 they were 9.140 and 11.369. The quadrupole fell to .0384. This rules out an immediate rebound to the initial diffuse state in this pilot. The R649 late branch criteria still require t=30000–40000.

## Why the boundary matters

The R477 solver uses wrapped differences and optional mean pinning. An unpinned closed box with positive scalar source can drift in the neutral direction. A velocity sponge alone still allows a constant displacement. To accommodate the [R670](../../round670/boundary/report.md) monopole, each outer face applies the outgoing spherical condition ∂ₙu=−(L/r)(∂ₜu+u/r). It is exact for radial waves u=F(t−r)/r and the static Coulomb tail. Eliminating one centered ghost adds −2L/(hr) times (∂ₜu+u/r) to the reflecting normal stencil. Edges and corners sum face contributions. The default sponge also damps velocities by .06 times the cube of fractional distance through the last 100 units along the largest coordinate. This local condition is approximate for higher multipoles and massive waves. Long runs need box-size and sponge comparisons.

A separate scalar test drives the initially empty domain with −exp(−r²/(2σ²))/σ², σ=35. The infinite-space retarded center equals −1+exp(−t²/(2σ²)). At t=3000 reflecting walls yield −10.503, sponge only −1.375, Sommerfeld plus sponge −.99442, and Sommerfeld alone −1.000126. The maximum absolute center error over t=1000–3000 is .07243 with both and .000164 with Sommerfeld alone. The sponge can slow relaxation of the massless tail. The nonlinear pilot shows that this boundary difference is small for early concentration, with no long-term guarantee.

## Feasibility and replay

The CPU octant has (N+1)³ sites and two double arrays per label, plus eight site arrays. On this machine h10 N32 took 76 s for 3000 steps. At h6.4 N50 the same step count took 255 s. Local costs are roughly 5–6 ns per field update including diagnostics. At h4 N80 dt=.25 the working set is about 1.02 GiB and T2000 would require roughly 51 minutes on one CPU core if the rate holds. T40000 would require about 17 hours at that rate. N100 for L400 roughly doubles both. Full-space evolution at similar spacing costs about eight times as much and removes the restriction to reflection-even spatial perturbations. The h4 proposal is a planning estimate. No GPU or remote host was used.

Run sh launch.sh with pilot, refine, boundary, longer or proposed from this directory. It skips existing output files. Set PYTHON to an environment with NumPy. The optional OpenMP branch is available through a supporting C++ compiler and EXTRA_FLAGS=-fopenmp. All reported runs are single-threaded per case. Invoke score.py for summary (`results.txt`). Each raw line lists time, E50, E100, whole-domain energy diagnostic, central cell mean displacement, axial mean displacement nearest radius 100, quadrupole, central internal standard deviation and elapsed seconds. The whole-domain diagnostic includes boundary and Laplacian terms and is not an exact conserved energy. The [protocol](protocol.md) sets the early concentration criterion.
