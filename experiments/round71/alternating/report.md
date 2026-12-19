# A staggered wave permits a tuned static pole on an unstable background

**One sign change per W step reverses the long-wave stability test along W.** At a special amplitude a separate unstaggered mode even responds to steady driving like 1/k². The full slab nevertheless amplifies perturbations that vary along both x and W. The static pole is a property of the linearized, continuously timed problem at a special background. This does not demonstrate a gravitational force.

## Which spectrum matters

Use the 5 × 25 × 5 internal cell and W circle of [round68](../../round68/matched/slab.cu). W must have even length. The real carrier is u = (−1)^w U(t). Both W strides are odd, so its positive spatial Laplacian eigenvalue is C = 4B + 1 with B = 1.01F² − .01 at refinement F and C = 5 at F = 1. The scalar oscillator obeys

    U″ + [1+C − .1 log U²] U = 0.

In the actual update replace the second derivative by its centered difference. The tangent on-site term depends only on U². Thus every spatial mode, including those depending on the counter, decouples exactly at linear order and obeys

    v″ + [λ + .8 − .1 log U²] v = source.

The eigenvalue λ is absolute. In the [uniform oscillator calculation](../../round69/collective/report.md) the corresponding perturbation parameter is λ − C, by shifting the linear coefficient of the oscillator. In continuous time on the lattice the entire first instability interval is therefore **C < λ < C + .2** for every regular zero-crossing oscillation. The relative phase mode is at λ = C. Its half-period trace is −2. The phase modulation along W with wave number k has λ = C − L(k), where

    L(k) = 4B sin²[k/(2F)] + sin²[k/(10F)].

The sign reversal makes sufficiently long axial modulations oscillate. As in the uniform case, the phase mode is odd under a half-period shift, and a steady drive, even a spatially staggered one, has zero projection onto it.

For the coarse slab the x harmonic exp(2πi x/5) contributes sin²(π/5) = .345492. Combining it with either sign of k = 5π/32 about the W edge gives λ = 5.106926. This is an exact unstable mode even on a 320-site W circle. The pure x modulation of the carrier has λ = 5.345492 and is stable at A = 1. The mixed perturbations grow at 0.02029 per time unit there. These counter-independent modes are invariant under the y-dependent internal transport and suffice to disprove full stability. This run tests both signs of W momentum. A direct counter-dependent check uses exp(2πi z/5) times a five-component x vector, independent of y. Its internal matrix has diagonal 1 − .5 cos(2πx/5) and cyclic off-diagonal −.25. The lowest eigenvalue .258388003 has numerical residual below 2 × 10⁻¹⁷. On an infinite W axis choose k = .39861349 to give λ = 5.1. Growth is .020347 at A = 1. Thus the counter-dependent sector also admits instability.

## A different mode couples to steady forcing

Write q for the trace of the half-period propagator. A half-periodic solution with constant additive acceleration has denominator det(I−M) = 2−q. At the carrier this equals four. At zero physical momentum, λ = 0, it can vanish. We integrated the quarter-period equation from a background zero to a peak in continuous time. Reflection makes the forced solution Neumann at both ends. The initial slope is zero and the initial value cancels the terminal slope. For a unit unforced initial value let the terminal slope be c. We tune the peak A by solving c = 0 at λ = 0. This is a periodic temporal eigenfunction, distinct from the carrier phase shift.

At A = 1 and λ = 0 the mean forced response χ is 1.06481. At A = 109.49960520 the tuned period is 2.782436. Positive λ = .001 gives a stable Floquet frequency squared of 1.000196 λ. Decreasing λ from .01 to .00001 gives λχ from .99995099 to .99995102. The limiting residue of a simple periodic eigenmode e is ⟨e⟩²/⟨e²⟩ by projection of the constant source. Here brackets are time averages. This is strong coupling. It depends on adjusting the background to a critical value. At this same amplitude the mixed mode grows at 0.02208, an e-folding time of 45.29. A periodic particular solution on an unstable background is not an attractor.

## What the sampled rule actually does

At dt = .2 shoot exactly antiperiodic scalar orbits with m = 6 or 7 steps per half-period, both with zero crossings between samples. For even m maxima lie halfway between ticks, for odd m at a tick. The two cases have different amplitudes. Compute the tangent monodromy and solve the affine forced return map over m steps.

* For m = 6 the sampled peak is 0.0357453, the carrier phase gap is .01976 and the mixed growth rate is .01477. The ordinary λ = 0 mean response is .63496.
* For m = 7 the peak is 229.7844, the phase gap is .02103 and the mixed growth rate is .01804. Even the ordinary mode grows at .41046. Its formal forced response is −5.93285.

At fixed spatial stencil and fixed respective periods, reducing dt by eight moves the lower instability edges from 5.04836 and 5.04116 to 5.00582 and 5.00500. All upper edges are 5.2. Neither sampled example realizes the tuned continuous-time pole. They do not exhaust possible time series. A direct nonlinear test initialized at the predicted periodic response uses additive forces ±εA, takes half the difference and projects onto the forced spatial mode. This is a diagnostic external drive. Across both orbits and five patterns the response error at ε = 10⁻⁶ stays below 1.2 × 10⁻¹⁰ over one half-period. The nonlinear axial control uses k = π/4 so it fits the 320-site ring. The unforced continuous axial comparison uses k = π/12.

## Spatial refinement is a separate limit

In continuous time, retuning the pole at F = 1, 2, 4, 8, 16, 32 gives A declining toward 109.1963. As C grows the orbit approaches a sinusoid in rescaled time. Averaging the ordinary coefficient gives .8 − .2 log(A/2), predicting the limiting critical amplitude 2 exp(4). The mixed growth declines to .000777 at F = 32. But the spatial energy density at the peak, C A²/2, rises from 29,975 to 24.67 million. This sequence has no finite-energy-density smooth carrier limit. This time-continuous refinement does not approximate a resolved carrier at fixed dt = .2/F without further time refinement. Moreover W is the only extended direction here. A 1/k² kernel alone says nothing about a three-dimensional inverse-square force, universal source strength, positive attraction or backreaction.

## Replay

Run `shasum -a 256 -c preregister.sha256` and `python3 run.py`. The Python standard-library script saves results.json. The continuous integration uses x = |U|/A = sin(πs⁴/2) with s from zero to one to handle integrable log crossings. Critical amplitude estimates at 128 and 1024 steps agree to 3.2 × 10⁻⁷. The independent nonlinear test uses the full x and W stencil in the invariant y- and z-independent sector.
