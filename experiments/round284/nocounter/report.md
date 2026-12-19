# A single scalar can delay a pulse, but the visible field need not determine its own future

The projected model carries five real values per position. The alternative studied here carries one. They can produce similar mean sources and positive pulse delays. They disagree on a phase-sensitive spatial harmonic, on how fast moving carriers respond to a homogeneous bias and, most directly, on whether two visible time slices determine the next one. These are tests of particular model variables. None identifies which variables an observer of nature can measure.

## An exact obstruction for a specified observer

Suppose a receiver sees every position at counter value z=0 for two consecutive time slices. In the projected model take the same initial field on both slices,

    q(j,z) = A cos(θj+φ) sin(θz),     θ=2π/5.

Here j is the grid index in one spatial direction. The input to the observer is zero everywhere, for every φ. Choose φ=0 and π/2. These two states agree in total squared field, summed spatial bond energy and initial temporal differences. Their local hidden bond energies differ. The neutral interaction energy initially vanishes. Because the charge remains proportional to sin(θz), the observer sees only the neutral field it generates.

The exact next visible value is

    .04 γ A² ℓ₁/(4d²) [1−cosθ (1−ℓ₂/(d²C)) cos(2θj+2φ)],

where ℓᵣ=2Kₓ(1−cos(rθ)), Kₓ=.1562399186263294, C=12(1+K₀), K₀=.20890894205034952, and d is inverse relative spacing. The squared bond differences give a constant plus a second harmonic. The filter multiplies that harmonic by 1−ℓ₂/(d²C). At j=0 the two phases give different values. **No deterministic rule using only the two complete visible slices can predict both continuations.** Increasing its spatial radius cannot help because the visible inputs agree globally. A different observation map, extra history or restrictions on the hidden preparation could change this conclusion.

The first-step identity holds within 6.67×10⁻¹⁶ relative in the real five-counter calculations. Its physical time step decreases as d increases. The difference also persists over a fixed interval. At time 4, d=64, A=.05√M, M=.3006716653840582, the observed difference at j=0 is 1.20944×10⁻⁶, compared with 1.21062×10⁻⁶ from the weak source integral in closure.md. With one fifth the amplitude it is 4.83775×10⁻⁸. The zero-coupling and vacuum controls remain zero. The initial exact-zero control exposed a floating-point sine asymmetry. The revised sampling uses opposite integer representatives, as documented in closure-correction.md.

## A discriminator with nonzero visible inputs

Start the scalar at qⱼ=A cos(θj+φ). In the projected control prepare qⱼ𝓏=A cos(θ(j+z)+φ), using the commuting spatial transports of R280. The observer at z=0 gets exactly the same two input slices as the scalar, including the rotating predecessor. In the projected model the counter average makes the bond density spatially uniform. The visible field contains a constant and a first harmonic. The second harmonic vanishes. For the single scalar, the square of the first harmonic generates a second harmonic whose phase follows 2φ.

At time 4 both measured means agree with the same leading prediction within .079% at d=64. Over eight phases and two amplitudes, the single scalar's complex second harmonic agrees with the quadratic prediction in phase.md within .151%. The projected signal is below 4.1×10⁻⁹ of that predicted amplitude. At A=.05√M the single-scalar mean is 2.08177×10⁻⁵ and the phase-demodulated second coefficient is (−1.53071−7.14073i)×10⁻⁶. The corresponding zero-coupling harmonic is below 1.2×10⁻⁷ of the prediction. The controls are numerical realizations of the specified preparations, not a claim that every possible five-state model lacks second harmonics.

A separate derivative test takes a spatial carrier with the same gap and momentum giving .9c in the smooth limit. In the scalar model, the change in the spatial eigenvalue under a weak homogeneous bias is proportional to L(1−L/C)² for the full free eigenvalue L. In the projected control it is proportional to the short-bond eigenvalue. Normalize the negative log-frequency derivative by its rest value. Differentiating the exact four-step transfer gives .999970 against .190014 at d=64. The respective smooth predictions are 1 and 1−.9²=.19. This derivative uses an infinitesimal background at fixed momentum.

## Why the leading mean source can be similar

For the single scalar all spatial translations commute, and there is no additional counter or projection. The short and fifth links still select a period-five carrier. Let D be the positive full-bond Laplacian. The quadratic force is q Dq+D(q²)/2, by expanding its two endpoint factors. In the smooth limit the carrier D has eigenvalue ℓ₁ on a uniform envelope. Averaging the carrier square supplies the same leading mean source ℓ₁ A²/2 as a matched charged preparation. When the envelope varies, extra derivative terms enter. See equations.md for the reduction.

At the R252 geometry, the leading weak prediction for a width-3 neutral pulse is a central delay of 117.967×10⁻⁶ and inward timing tilts of 1.617, 2.569 and 2.608 microradians. The projected calculation gave 109.995×10⁻⁶ and 1.479, 2.353 and 2.417 microradians. In the new calculation the altered mean field changes the direct delay from 110.016 to 117.852. Carrier feedback adds .114. The change in emitted mean field therefore accounts for most of the difference. Numerical refinement from .2 to .1 changed the central shift and slopes by less than .13%. This is a smooth weak-wave prediction. A rotating high-frequency preparation, period-five links and a rest-gap match are all supplied by design.

Run sh replay.sh with Python 3 in this folder for the two direct cell experiments and the continuum scores. The optional sh weak.sh .2 .1 integrates the continuum fields with g++ and OpenMP on cloudml. The transit subfolder is a separate finite-spacing experiment.
