# Formation and survival

These figures follow a single selected R654 cloud. Its rotating Gaussian initial condition has width 70, nominal energy 14, perturbation amplitude 10⁻⁵, and no imposed neutral tail. The model is restricted to spherical symmetry with uniform weights. The comparison cannot establish generic formation, nonlinear angular stability or an infinite lifetime.

## formation.gif and formation.png

The 81 frames span t = 0 through 4,000 at intervals of 50. The poster shows t = 1,500. Each panel is a central slice through a spherical energy distribution. The circle has radius 50. The number and matching trace show the integrated three-dimensional energy inside that sphere. Trace axes run from 0 to 4,000 and from 0 to 12.78 in energy. The original model reaches 11.56 inside the sphere at the poster time, versus 1.69 for free propagation. The original core then expands again, with 8.40 inside at t = 4,000.

Both CPU runs load exactly the same initial fields and velocities from round654/formation/gaussian_1e-05.bin. The generator adapts round1087/angular/angular.cpp to record the energy of each shell and switches off nonlinear terms for the free comparison. With u = r(X−1) and graph operator M, the original force term is −(1+u/r) Mq/2 with q = 2u + u²/r. The free run uses q = 2u and force −Mu. Each uses its own corresponding energy functional, so their initial energies differ slightly. They share h = 1, dt = 0.05, radius 800 and absorption beginning at 400.

The .f64 files hold 81 × 300 little-endian doubles, shell energies at integer radii from 1 to 300 including 4π. Density divides by 4πr², then interpolates linearly in radius, holding the innermost value fixed within r = 1. One image pixel spans one spatial unit. The shared shade scale is asinh(density / 2×10⁻⁷), normalized to the joint maximum over both movies, with 88 steps from ivory to navy. No frame is auto-scaled. The renderer verifies all three cumulative energies (radii 50, 100, 150) and all nine shared original time samples against R654 to absolute tolerance 6×10⁻¹¹.

## survival.png

Column 7 (one-based) in the two gaussian_1e-05_.05.txt archives gives energy inside radius 100 divided by 4π. R654 supplies the first 10 million units, sampled every 500. R661 supplies the rest at stride 5,000. Their 2,001 common samples agree exactly across all columns. The chart starts with the first complete 100,000-unit trailing average, using 200 records then 20, and divides by the median of 21 R654 records at 30,000 to 40,000 inclusive. This early reference is 11.31762 including 4π. The resulting percentages at 10 and 100 million are 99.32476 and 78.33402. The rolling mean first drops below 90% at 25.79 million on the coarser sampling grid. The fraction measures retention after assembly. Energy beyond radius 100 falls outside the measurement.

## Reproduction

Run from this directory on macOS with clang++, Arial, Georgia and Python 3.13. The checked-in shell series allow rendering without rerunning the solver. The numerical checks and full GIF decode are in render.py.

```sh
sh extract.sh
uv run --python 3.13 --with pillow==13.0.0 --with numpy==2.5.5 python render.py
shasum -a 256 -c hashes.sha256
```

Hashes describe these exact artifacts. Compiler, font and image library changes may affect rebuilt files.
