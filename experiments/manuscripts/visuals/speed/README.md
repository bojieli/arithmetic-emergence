# Propagation and spatial correlations

Both GIFs loop in 7.67 seconds at 1080 × 780. Each PNG is the final frame.

## Propagation

**Caption** — On two uniform lines the pulses separate. When the same five bond strengths recur in different arithmetic sequences, broad pulses travel at nearly the same speed. This simulation isolates spatial propagation on four independent one-dimensional chains.

**Alt text** — Two rust-colored Gaussian pulses travel at different speeds, 0.45 and 1.45. Two teal pulses on lines with varying bond strengths remain nearly aligned. Tiles show the first sixteen bonds of each line and vertical dashes mark the common launch point.

Animation (`propagation.gif`) · Poster (`propagation.png`) · Numerical checks (`measurements.txt`)

The lower lines use the [R962 all-vertex walk](../../../round962/rotor/report.md) starting at identity with zero counters, and the [R718 table](../../../round718/mixing/cell.py). The label choices 3 and 15 are the first labels with starting speeds .45 and 1.45. They see different sequences b(pg). The upper lines instead use those two constant speeds everywhere. All tile samples start at the left boundary of the numerical domain. The plotted window omits some empty space at either end.

Each simulation integrates u''ᵢ = bᵢ(uᵢ₊₁−uᵢ) − bᵢ₋₁(uᵢ−uᵢ₋₁) on 17,700 sites with free ends, unit spacing, unit inertia and a centered leapfrog step of .6. We neglect all internal coupling and nonlinear terms to isolate propagation along a single label. The Gaussian starts at 3200 with standard deviation 435 and velocity −c times its spatial derivative to favor rightward travel. For the varying lines c = mean(1/b)^(−1/2) = .71276819. That choice prepares the direction of travel. The integrator then uses only the actual local coefficients. Every 140 steps we draw the displacement sampled at 20-site intervals. No pulse is translated by hand. The final squared-displacement centroid speeds are .71207 and .71261 over 8064 time units. Halving the time step changes sampled-time full-resolution displacement by at most .0053 relative to unit initial peak. The number on screen is the analytic limiting speed. This experiment illustrates long waves and cannot establish the all-frequency bound.

## Correlations

**Caption** — These calculated fronts use the same statistical rule along each line. Independent lines give a circle. Two patterns of diagonal correlations produce directional speed gaps of 4.70% and 30.65%.

**Alt text** — Three fronts expand from points at the same time. The first is circular, the second slightly elliptical and the third visibly elongated. A dashed reference circle shows how far a front in the independent arrangement would have traveled.

Animation (`correlations.gif`) · Poster (`correlations.png`) · [R889 analysis](../../../round889/plane/report.md)

The diagram draws the effective long-wave neutral fronts x = t A^(1/2) e, where e runs around the unit circle and A is the limiting neutral stiffness tensor. It uses the R889 estimate A ≈ .8474² I for independent primitive walks. The other two tensors use the exact finite-average formulas in [R889](../../../round889/plane/check.py), recomputed by draw.py with shift indices 34 and 0 respectively. Those arrangements use one diagonal walk, with a fixed relative shift in the middle case and identical offsets in the last. The principal speeds are .82375 and .86341, then .71277 and .97442. Gap means range divided by RMS of the two principal speeds. Plots use identical scaling throughout with no amplification. They are calculated from effective equations and do not show the microscopic fronts of a simulation.

## Regeneration

From the project root, run the following with NumPy, a C compiler, rsvg-convert, FFmpeg, Georgia and Avenir Next installed.

```sh
round408/clocks/.venv/bin/python manuscripts/visuals/speed/draw.py > manuscripts/visuals/speed/measurements.txt
```

The generator builds [evolve.c](evolve.c) in a temporary folder, runs [simulate.py](simulate.py) and renders the SVG frames with [draw.py](draw.py). All computation is local on CPU.
