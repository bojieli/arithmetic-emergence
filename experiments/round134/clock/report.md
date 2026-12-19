# Two phases on a freely launched packet give an approximate clock

A compact pulse traveled at a measured 0.67996c. Its two internal phases, independently calibrated at rest, registered **35.148 and 35.167** time units during a laboratory interval of 48. The prediction from its fitted speed was 35.196. No boosted history, trajectory or length contraction was used in the launch. A narrower pulse failed the 1% rate criterion and developed an ambiguity over where to read the clock.

This is a short transport test with about 2.6 and 3.0 cycles. The model supplies the waves. A separate measurement procedure locates them, unwraps phase and compares with rest. We have not built an autonomous observer.

## How to launch without knowing the path

We use the [R129 revised interaction](../../round129/joint/report.md) with the weak one/four density, unchanged one/five free propagation, γ = .001, affine checker background and sixth-power scalar potential. The pulse is compact along W. It repeats on a five-site transverse cell in x and counter z and is independent of y. A step in y still shifts z by x. The full nonlinear runs retain 25 real components per W site including their generated neutral signal.

For each of the two counter harmonics r = 1,2, compute the lowest transverse eigenvector χᵣ with counter dependence exp(2πirz/5). The axial carrier is exp(ipᵣX), with X = .2 ε W. We use a sinusoidal traveling quadrature rather than a real standing cosine. To obtain it, evolve two unit basis states of the isolated sinusoid through four microscopic ticks. If the resulting two-by-two transfer is M, choose its unit eigenvalue in the lower half of the complex plane, ζ. Initialize the complex amplitude and centered momentum in the proportion 1 to (ζ − M₁₁)/M₁₂. This transfer measurement selects a direction without using a relativistic dispersion relation.

Multiply both by the same real compact envelope. Take the real part and add the two harmonics at amplitude .1 each. All neutral coordinates and momenta start at zero. The two broad shapes are (1 − X²/R²)⁴ and cos⁴(πX/2R) on |X| < R, with zero values outside and R = 64. The narrow control takes the polynomial with R = 12. At rest we repeat each launch with zero axial wave numbers. An axial bandwidth remains even then.

The [microscopic solver](wave.cpp) uses normalized deviations u with physical deviation εgₙu, where g = (1,η,η,1) and η = 1 + .04 f′(84.79318771573914). It implements the kick and drift of [R131](../../round131/travel/report.md) with a centered half-kick initially. Unlike that experiment, the initial data contain no precomputed interacting solution at nonzero times.

## What the receiver needs

At intervals of .2 the receiver projects the field onto each χᵣ, giving two complex signals Aᵣ(X). It locates one shared position using the centroid of |A₁|² + |A₂|², interpolates both signals there with four points and continuously unwraps their negative arguments. A calibrated observer would divide the accumulated phase by the corresponding rest rate. Lost cycles cannot be recovered from one final phase alone.

We fit the position and phase slopes separately over all 241 samples. For the rate test, divide the moving phase slope by the corresponding rest slope and then by √(1 − v²/c²). Subtract one to get the residual. The comparison speed c is the low-momentum neutral speed at that spacing. In the code its square is [(1+1/η)/2]² (1+η²) [1+K−.96Kε²]/2 with K = .20890894205034952. Endpoint elapsed time uses the actual unwrapped phase divided by the rest slope. Because of phase drift, the endpoint and fitted-rate tests can disagree.

For matched-speed controls we calibrated pᵣ separately in isolated tangent launches, by secant interpolation of measured centroid velocities to .68c. **The calibration used no phase-rate target.** We used the resulting wave numbers unchanged when both modes evolved together. At ε = 1/4 these were (.397657, .459577) for the broad polynomial and (.398329, .460155) for the cosine. We also ran an additional check with prescribed (.30, .35) and no speed target.

## Which effects survive changing the launch?

At ε = 1/4, the two broad common-centroid speeds were .679963c and .679968c. In harmonic order 1,2 the fractional rate errors were

* Broad polynomial, −.279% and −.226%. The elapsed readings differed by .0186 time units.
* Broad cosine, −.329% and −.265%. The readings were 35.128 and 35.150, a difference of .0224.
* Untargeted polynomial, −.185% and −.144% at .574983c. Readings were 39.276 and 39.289 for a prediction of 39.272.

On the broad polynomial the second 24 time units accumulated .0655 and .1125 radians less phase than the first 24. The moving modes' individual rms widths grew by 1.87% and .19%. The center amplitudes retained more than 99.8% of their initial values. Rest calibration itself includes finite-width dispersion. The fitted straight speed is a comparator, with no claim that the inferred center follows a perfectly inertial trajectory.

**The narrow launch is a failure.** At measured .680039c its errors were +1.72% and +1.30%. It registered 35.932 and 35.762 against 35.192. The rms widths grew by factors of 4.13 and 3.67. Individual intensity peaks moved at .782c and .760c while the centroids remained near .68c. Peak and centroid positions separated by up to 5.09 and 4.09 units. The phase depends on which path the receiver calls the observer.

## Controls and scope

* At ε = 1/8 the full broad polynomial errors were −.257% and −.196%. At ε = 1/16 the separate tangent wave errors were still −.251% and −.189%, while the narrow tangent errors were +1.74% and +1.34%. Refining the grid at fixed physical width leaves a bias.
* Turning off the revised interaction changed the broad polynomial residuals by less than 2.7 × 10⁻⁸ absolute. Increasing amplitude fivefold changed them by less than 6.5 × 10⁻⁷. A neutral signal was generated, but the observed clock agreement is almost entirely a propagation effect. The largest monitored moving deviation was .254 or less against the affine limit of one.
* Reversing the launch or enlarging the half-box from 144 to 180 altered the residuals by less than 10⁻¹⁴. We use fixed zero outer sites. This is an empirical boundary check.
* Clock location still depends on a spatial survey. The signal has not demonstrated self-binding or long-term coherence. These runs include no multiplication operands. They test transport of two available internal harmonics and say nothing about transporting an arbitrary arithmetic state intact.

Run `sh replay.sh` with Python 3 and a C++17 compiler. The [protocol](protocol.md) preceded the runs. Results (`results.json`) use d = 1/ε, shape 0 for the polynomial and 1 for cosine. Negative gamma selects separate tangent runs. Their joint fields refer only to each mode's own center. Nonnegative gamma selects the real 25-component solver with a common center. The sign field of zero denotes the untargeted check. Unprefixed diagnostics use individual centroids, max uses individual peaks and joint uses the shared centroid for the two-mode runs. Exact byte comparison assumes the same floating-point environment.
