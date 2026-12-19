# Independent integration of the two-mode clock

An independent RK4 solver reproduces the [R1211 result](../../round1211/together/protocol.md) for a simultaneous width-12 launch. Both oscillations in one field passed every tested post-drive interval of proper duration at least 32 with the specified stationary calibration. The worst original and independent rates differed by less than 0.00175 ppm at matched time step across the two main drives, both spatial resolutions and all eligible intervals. Short windows and replacement of the stationary calibration by vacuum frequencies give clear failures.

The [audit plan](protocol.md) follows inspection of R1211. This is a reproducibility test. It does not give new blind evidence.

## Independent dynamics and normalization

Use the five-cycle difference Dqⱼ=(qⱼ₊₁−qⱼ)/√8 and gᵢ=(uᵢ₊₁−uᵢ)/h with u=X−1. In the original coordinates the compensated edge is Y=z+D(g²)/2. Summed over sites and labels, energy is h/5 times the sum of

    p²/2 + a(x,t) [D(X²)]²/8 + (B g²+Y²+b²)/2.

Here p is field velocity and b the bond momentum. One edge of the internal ring contributes (Xⱼ₊₁²−Xⱼ²)²/64 to the undriven onsite potential. Taking its gradient and the other incoming edge gives force −a Xⱼ(2Xⱼ²−Xⱼ₊₁²−Xⱼ₋₁²)/16. Variation of a spatial bond gives stress g(B+DᵀY) at fixed z. The spatial force is its backward divergence. Thus the linear mass of harmonic k is sin(πk/5)/√2. The convention h/5 applies equally to the kinetic metric, so it cancels out of the equations of motion. B=.95 and Ω=.8/h.

The [new solver](ode.cpp) evolves Y directly with Y′=Ωb+D(g∇p), b′=−ΩY, so both edge variables vanish at launch. It uses classical RK4 with four force evaluations per step. R1211 evolves z by a composition of kick and drift steps. Both implement the same externally timed onsite coefficient. With s=sin²(πt/128) up to t=128, zero afterward, and w=x exp(−x²/(2·96²))/128 tapered smoothly from |x|=240 to 288, the two multipliers are 1−ws and (1−ws/2)². Domain length 768 is periodic.

At t=63.75 a five-point numerical derivative of energy at a random configuration, changing u and z while recomputing the dependent Y, checked the force contraction. Maximum absolute discrepancy after removing h/5 was 2.17×10⁻⁸, with corresponding contraction about 94.19. Independently summing energy at launch gave 0.0005697358106434 at h=.25. Both complex readings start at A/2 within 10⁻¹⁵ for the positive launch, A=.009208151015845567. The maximum relative work-balance error in the two main h=.25 runs was 5.76×10⁻⁹ and fell to 1.83×10⁻¹⁰ on halving the time step. The force checks (`run.log`) include zero and both nonzero drives.

## Measurement and interval audit

Spatial bond energy enters the first moment at the mean coordinate of its endpoints. To score retention, halve each spatial bond between those endpoints. Use a single centroid of total energy, eight-site barycentric interpolation and the complex negative Fourier projection at k=1,2 divided by five. Add consecutive phase turns via the argument of adjacent conjugate products. Invert each measured stationary phase using a separately implemented monotone cubic Hermite formula. Proper duration is the sum of √(Δt²−Δx²/B) for quarter-unit steps. The [independent scorer](verify.py) iterates over each starting time from 128 through 208 and filters all later samples by this duration. It compares each calibrated phase increment with path age and subtracts their rates for the pair.

Reprocessing all 18 original driven rows in the R1211 score archive (`../../round1211/together/scores.csv`) reproduced the three signed extrema within 1.43×10⁻⁸ ppm. Every interval count matched. All 12 independently integrated driven comparisons had the same 17,955 eligible endpoint pairs per comparison, zero failures and timelike trajectories. The extrema below are signed ppm and can occur on different intervals. Speeds are slopes of the energy centroid divided by √B and used only as diagnostics.

| h | RK4 step | Drive | Speed | First | Second | Pair | Min. retained fraction |
|---:|---:|---|---:|---:|---:|---:|---:|
| .25 | .03125 | Linear | .226258 | −173.913 | −147.235 | −104.708 | .7465 |
| .25 | .03125 | Squared | .224532 | +75.271 | −45.220 | −53.155 | .7625 |
| .25 | .015625 | Linear | .226258 | −173.913 | −147.235 | −104.708 | .7465 |
| .25 | .015625 | Squared | .224532 | +75.271 | −45.220 | −53.155 | .7625 |
| .125 | .03125 | Linear | .226304 | −172.862 | −143.686 | −102.714 | .7463 |
| .125 | .03125 | Squared | .224577 | +76.112 | −41.687 | −50.921 | .7623 |

The matched main runs differed from R1211 in position by at most 2.64×10⁻⁶ and in phase by 1.29×10⁻⁶ radians. The largest retention difference over all times was .00022215, at launch. The center there differs from zero by roundoff and a strict radius-24 test can include an extra grid point at the edge. The minima during the scoring window differ by less than .0000003 in the main comparisons. The original acceptance thresholds have ample margin against this convention.

The full table (`audit.csv`) includes the sign reversal of the second mode and amplitude factors 1/4 and 1/16 at h=.25. The weakest launch had the largest linear-drive individual deviation, −307.127 ppm. Its pair deviation was −71.077 ppm. Over all 12 runs the post-drive retention stayed above .740 and the minimum measured amplitude relative to launch stayed above .530. Principal phase steps lay between .093 and .174 radians. The lab-time alternative misses by at least 26,127 ppm relative to path duration.

## Where agreement breaks down

These additional diagnostics (`verify.log`) use the positive full-amplitude launch.

* With the post-drive minimum duration lowered to 8, both drives still pass on h=.25. With duration at least 1, the linear drive fails on 1,245 of 50,086 intervals and the squared drive on 3. Scanning all durations, the longest failing intervals were t=151.75–157.75 for linear, proper duration 5.8444, and t=161–162.5 for squared, duration 1.4617. Both lab endpoint pairs persisted at h=.125 and with time refinement at h=.25.
* Extending the scan back to launch with the original duration floor gives individual peaks of 14,174 and 13,877 ppm across the two drives, even though the pair peaks stay below 123 ppm. The drive itself changes both frequencies. Close pair agreement alone cannot validate the path age.
* Substituting elapsed phase divided by the linear vacuum frequency for the calibrated age gives individual peaks around 48,000 ppm and pair peaks above 3,100 ppm, including at h=.125. The stationary record is essential. It accounts for evolution of the finite-amplitude, finite-width field.

These tests concern an imposed acceleration, supplied wave speed, external stationary reference and a global energy centroid. They establish agreement for selected finite windows. They do not establish universal time dilation, an autonomous controller or an observer assembled from the field.

Run sh replay.sh here with a C++17 compiler and the project Python interpreter. It regenerates the trajectories and compares the scoring log. The replay passed locally. Exact text comparisons may vary across floating-point toolchains.
