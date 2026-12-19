# What determines the rate of a clock after a kick?

The [prepared slab experiment](../../round52/clock/report.md) launched an already boosted waveform. Here a local change of field or velocity gives the slab momentum and it evolves freely. No launch contains a Lorentz factor, contraction, or relativistic time coordinate. **The kick also changes the clock’s internal energy. Comparing the moving clock to its original rest rate often gives the wrong answer, even when the signal remains coherent.**

## Initial state and measurements

The real five-residue logarithmic wave, exact X and W slab reductions, energy center, two phases and localization readouts follow the previous experiment. The nominal mesh is H, microscopic spacing H/5, time tick H/5 and $c^2=1+0.01H^2$. The longitudinal circumference is 120. All calculations use the modified rule with ordinary paired differences weighted by 0.25 and five-step differences by $1/H^2$. The X slab has no Y or W dependence. The W slab repeats every five X sites and has no Y dependence. Such slabs are extended objects.

Write $u=z/c$ for longitudinal position in units of c, $G=\exp(-0.05u^2)$ and $B=2\pi/5$. The tag is $a\cos Br$ with initial velocity $-aF\sin Br$, where $a=0.01q_j$ for $j=x\bmod5$ and $F=\sqrt{1.1+0.25\lambda}$. Here q is the positive lowest mode of the five-site operator $q_j\mapsto (4-2\cos Bj)q_j-q_{j-1}-q_{j+1}$ with eigenvalue $\lambda$ and $q_0=1$.

We tested three families. In each case multiply the sum of tag and carrier, and their velocities, by G.

* The velocity kick starts the carrier at one with velocity $0.1Ku$.
* The field kick starts it at $Ku$ with velocity $-\sqrt{1.2}$ near a zero crossing.
* A phase tilt starts it at $\cos(-Ku)$ with velocity $-\sqrt{1.1}\sin(-Ku)$. Only in this family do we also shift the tag angle from Br to $Br-Ku$.

The initial previous frame uses the prescribed field and velocity plus half the squared tick times the discrete acceleration. The free recurrence imposes no velocity or trajectory afterward. All rest controls have K equal to zero within their own family. The numerical code encodes the three families as K, 10+K and 20+K respectively in configuration field six.

Measure phases every 0.4 units using the residue-mean field and its fixed-site velocity for the carrier, and the first residue Fourier coefficient for the tag. Read on branch j=0 at the interpolated energy center. The [prospective criteria](plan.md) require net speed at least 0.1, subluminal measured increments, both core weights at least half within radius five, amplitudes at least 0.2, center separation at most two and resolved phase increments. Both measured slopes must agree within 0.1% of prediction and be closer to it than to plain coordinate-time replay. The primary window is 0 through 240.

## First test with a measured trajectory and an unchanged rest clock

We sampled the matched rest traces at the accumulated time
$$
\tau(t)=\sum_i 0.4\sqrt{1-(\Delta X_i/(0.4c))^2}.
$$
The forecast script reads only matched rest and the moving energy center before freezing the predictions. In this first stage the full trajectories already existed. The blind separation was internal to our analysis using file columns, without an external registry or independent observer. We used all nine nonzero kicks in each direction at H=1/4, 1/8 and 1/16.

Of 54 moving cases, 30 met the readout conditions. **Only six passed both rate tests**, all for phase tilt 0.15 in both directions on all three meshes. This count held separately over both halves of the run. The larger velocity and field kicks usually separated the tag from the carrier. Even when usable, velocity kick 1.5 missed by about −0.39% for the carrier and −0.37% for the tag. Field kick 0.15 missed by about −0.61% and −0.56%. The errors survived refinement.

At H=1/16 the X tilt of 0.15 traveled at 0.1310. The carrier and tag slope errors were +0.0385% and +0.0353%. The RMS phase residuals were 0.057 and 0.074 radians, versus 1.22 and 1.40 radians for the coordinate-time replay. The favorable case alone would have overstated generality.

## Second test with an energy measurement

For a resting, transversely neutral Gaussian of peak A, the integrated energy at its turning point relative to the unit-amplitude energy is
$$
R(A)=A^2(1.2-0.2\log A)/1.2.
$$
The Gaussian contributes two equal terms from its spatial gradient and logarithmic potential correction. In units of its integrated squared profile each contributes 0.05. Lorentz kinematics would assign a moving, isolated packet rest energy $E\sqrt{1-v^2/c^2}$. We therefore solve for A near one by equating R to the measured moving-to-rest energy ratio times this factor. This approximation treats the packet as one object, neglecting radiation, internal excitations and the small tag energy. The ordinary total energy diagnostic is averaged over time and is not an exactly conserved discrete invariant.

The isolated nonlinear internal oscillator from the [limiting model](../../round52/clock/report.md) gives a predicted frequency change with no fit to the moving phases. For each of the 25 internal positions the oscillator obeys
$$
Q''=0.25\Delta_{jr}Q+(-1.1+0.1\log Q^2)Q.
$$
Use neutral amplitude A at a turning point, or velocity $-\sqrt{1.2R(A)}$ at a zero crossing. Keep the initial tag unchanged. Compute the ratio of model slopes with and without the energy adjustment, on the measured kinematic time sequence, then multiply by the original replay forecast.

After seeing the first tests we recorded [the energy hypothesis](mechanism.md). We froze both forecasts on 36 further moving trials using measured velocities, rest histories and energies before scoring the moving phases. Every trial was usable. The unchanged replay passed 8 of 36. The energy-adjusted prediction passed **36 of 36**, improving all 72 slopes. Mean absolute relative errors fell from 0.316% to 0.0113% for the carrier and from 0.291% to 0.00780% for the tag. Halving the internal integration step changed predictions by less than one part in ten million. These results condition on observables measured during the test. The initial kicks were chosen after inspecting the first series and sampled more of the coherent regime.

## Third test with only the initial fields

For [a stricter experiment](initial.md), we computed predictions from the launch formulas and froze their hash **before generating the new trajectories**. This uses twelve previously untested kick settings, both axes and H equal to 1/12 and 1/16. We did not need a measured speed, energy history or rest trace to predict the two rates.

In the limiting slab, write Q for the initial field vector, P for its temporal derivative and $D=\partial_u Q$. Average over the 25 internal positions. In the formulas below each forward link in the internal X,Y graph occurs once. In common dimensionless units the energy and momentum are
$$
E=\tfrac12\int\langle P^2+D^2+(1.1-0.1\log Q^2)Q^2+0.25\sum_{\ell}(Q_{\ell}-Q)^2\rangle\,du,
\qquad M=-\int\langle PD\rangle\,du.
$$
The normalization cancels in the ratios. For energy transported together by an isolated packet we predict $\beta=M/E$, speed $c\beta$ and $p=\sqrt{1-\beta^2}$. Estimate the rest amplitude using $R(A)=pE/E_0$, where $E_0$ is the integral of the corresponding zero-kick launch. Then evolve the small oscillator alone at times $pt$ to predict both slopes. This step explicitly hypothesizes Lorentz kinematics and the separated oscillator approximation.

All 48 moving runs met the readout criteria. **40 passed the two-rate criterion.** These represent ten of twelve distinct kicks reproduced across both axes and both mesh resolutions. Mean absolute errors were 0.0779% for the carrier and 0.0717% for the tag. The worst individual error was 0.540%. Changing the initial quadrature and oscillator steps changed forecasts by less than $5.2\times10^{-8}$ relative.

Four comparisons used the same oscillator and the 0.1% threshold. Including slowing while keeping the initial unperturbed amplitude passed eight cases. Assigning the total energy to the oscillator without slowing passed zero. Using the estimated rest energy without slowing also passed zero. Keeping both the original amplitude and coordinate time passed zero. These are comparisons against specified alternatives, not an exhaustive model search.

Only phase tilts 0.54 and 0.64 missed the full criterion. At H=1/16 along X the larger tilt traveled at 0.49898 according to the circular energy center, versus the prediction 0.48945. Both rates were about 0.54% slower than forecast. The present experiment compares clocks built in one synthetic field and one family of slab geometries. It does not demonstrate universal time dilation, emergence of a metric from arithmetic, or the behavior of a localized three-dimensional particle.

## The whole energy distribution and the moving clock have different velocities

A [large-box diagnostic](volume.md) tested the speed discrepancy after the strict forecast. With length 640, H=1/16 and X tilt 0.64, the average velocity of the ordinary linear centroid of all energy was 0.48929, close to the predicted 0.48945. The corresponding velocity of the energy within 12 units of the circular center was **0.49823**. At time 240 only 1.033% of the energy was outside that core. Its own mean position was −88.3 while the core was near +119.6. That small backward component shifts the global center appreciably. At time 120 the global and core velocities were already 0.48929 and 0.49830. Recorded energy weight in the outermost ten units at each boundary was zero at output precision. The relative excursion of the total energy diagnostic was below 0.000012.

For H=1/8 the same test gave global and core velocities 0.48884 and 0.49776 for both axes. Refining H on X cut the discrepancy between the total linear speed and its prediction by about a factor of four. The core and global speeds remained distinct. A circular center further depends on the circumference. At H=1/8 the steepest tilt gave 0.49851 on the short circle and 0.49419 on the long circle.

Thus the initial energy and momentum can predict the transport of the full distribution even when they fail to predict the motion of the clock that remains localized. The proposed energy correction still lacks a prediction for how much momentum the core sheds. The 40-of-48 result stands unchanged.

## Reproduction

See [replay instructions and field definitions](replay.md). Run `python3 all.py` to reconstruct the scores from raw sampled histories and frozen files, and `python3 verify.py` to recompute the additional oscillator forecasts with a C++ compiler. The internally frozen pre-simulation prediction has SHA-256 `008f9a4a48cb49a8b6a934499e382f4b340bd9f0121aaefe6a89ee65711c7d28`.
