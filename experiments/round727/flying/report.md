# R727 · Moving weak clocks on a static spatial tour

**Both species agree with their matched homogeneous packets at the target resolution.** At h=.008, all twelve balanced cases have centroid speed errors below .000209 and comoving phase-rate errors below .000188. The six h=.004 cases reduce those bounds to .000048 and .000043. Repeating XY instead leaves discrepancies up to .03068 and .02593. A finite packet has a measurable phase shift from spreading even in the uniform medium.

## Evolution and readout

[The experiment](protocol.md) extends [R721](../../round721/tour/report.md) without changing its 125 real nonlinear fields or static bond coefficients. Each displacement couples to the two neighboring sites on the same wire and experiences the four-neighbor internal quartic force. The balanced Hamiltonian tour of [R718](../../round718/mixing/report.md) spatially permutes the stiffness list. Its series prediction is c = (mean 1/b)⁻¹ᐟ² = .7127681898. The short XY schedule and a homogeneous coefficient c² serve as controls. Assigning static coefficients and choosing unit inertia are assumptions.

On a length-160 periodic ring, let U be the unit RMS complex internal eigenvector of the lowest transverse mode at central label k=1 or 2. The masses obtained from the internal Hessian are .35943567 and .41562694. Prepare the real part of U times a Gaussian spatial profile exp(−x²/(2σ²)−iκx), and its initial velocity as the real part after multiplication by .55i. The profile factor is 10⁻⁵. The same initial rotation .55 is used for both masses and all media. There is no imposed boost, translation, or subsequent drive. The winding biases momentum. A counter-rotating component is present because .55 differs from the exact mode frequencies.

The device returns the complex projection 2 mean(conj(U) u) at 250 positions every 1.024 time units. A fixed symmetric-in-time 31-sample Hann-windowed complex passband selects the positive rotating branch between .15 and 1.3 radians per time unit. The argument of the first circular moment of projected intensity gives the packet centroid. Fourier interpolation of the filtered field at that position gives the clock phase. Unwrapped endpoint differences at frames 16 and 64 yield speed and rate over 49.152 time units. This measurement uses neither the winding nor a fitted speed. It assumes a calibrated spatial and temporal grid, a known projection, future and past observations for filtering and spatial access to the packet. It is an offline diagnostic.

For a plane carrier ω²=m²+c²κ², the group speed is c²κ/ω and the phase rate following it is m sqrt(1−v²/c²). The finite-width prediction independently evolves the input by Fourier superposition using the continuum dispersion and the supplied initial rotation. The [same detector](score.py) gives its predicted speed and rate. To evaluate the plane formula at the measured velocity, add the finite packet's predicted rate minus the plane rate at the predicted velocity. No measured phase offset, frequency or motion is fitted.

## Results

| Medium | h | Cases | Max speed error vs uniform | Max rate error vs uniform | Max plane error after width correction |
|---|---:|---:|---:|---:|---:|
| Balanced | .032 | 12 | .011502 | .008908 | .000550 |
| Balanced | .016 | 12 | .000956 | .000738 | .000102 |
| Balanced | .008 | 12 | .000209 | .000187 | .000031 |
| Balanced | .004 | 6 | .000047 | .000042 | .000009 |
| XY | .008 | 12 | .030676 | .025926 | .007600 |

The finest subset includes positive κ=.4 and .8 at width 10 and κ=.8 at width 16 for both species. The sequence is clearest for h≤.016 where the physical tour period is at most 2. Coarser results can be nonmonotonic. On CPU, width 10 and κ=.8 gave smaller balanced speed error at h=.064 than .032. The h=.008 full set includes rest and reversed runs. The largest opposite-winding speed sum was .000024 and the corresponding rate mismatch was below .000023. The two half-window speed and rate discrepancies reached .000248 and .001391, versus .06005 and .05192 under XY. At h=.008 the minimum projected power divided by its temporal maximum remained above .999 on the balanced tour and fell to .0973 on XY. The latter is a warning about mode mixing and the reliability of a projected clock.

For width 10, κ=.8 and h=.008 the measured balanced speeds are .60032 and .57326, rates .19489 and .24828. The two clock species here have different speeds. Rates divided by their own stationary packet rates are .53434 and .59049. The respective finite-packet predictions are .53386 and .59007. The corresponding plane predictions at measured speed are .53910 and .59426. At fixed κ=.8 the additive finite-width corrections fall from .001106 and .001275 to .000426 and .000495 as σ increases from 10 to 16. See individual runs (`gpu.csv`), diagnostics (`diagnostics.txt`), CPU subset (`cpu.csv`) and summary (`results.txt`).

## Scope and reproduction

This supports convergence to common one-dimensional transport for weak dispersing packets under a prepared static tour. It does not show stable matter, universal point clocks, common microscopic characteristics or self-organized stiffness balancing. [R729](../../round729/matched/protocol.md) checks mass-scaled preparations and time refinement.

All 120 outputs were checked for size, finiteness and initial profiles. Six shared h=.032 CPU and GPU trajectories differ by less than 3.28×10⁻¹⁴ of the launch scale. Run `sh replay.sh` with the archived data, clang++ and NumPy, setting PYTHON if necessary. The solver is [fly.cu](fly.cu). [Dispatch](dispatch.sh) takes a host and one or more GPU and lane pairs, lanes 0 through 3. [Fetch](fetch.sh) takes a host and assigned lane numbers. A run stores 324,000 bytes of projected taps.
