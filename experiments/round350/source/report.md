# A varying monopole can radiate weakly because another part of the source cancels it

**The low-energy shells radiate mainly because the matter changes size.** Their action is conserved, so only the fifth-power interaction changes the total source. Yet its contribution to the outgoing wave is just 1.9% to 9.1% of the contribution from matter at N=1. In a separate test with a prepared breathing state, a modest increase of N brings the two contributions close to equal magnitude and opposite phase. The detector then sees very little of either.

These are tests of the radial equations in [R346/matter](../../round346/matter/README.md) in three spatial dimensions. The [local radiation test](../../round346/dimension/report.md) assumed an imposed source with a varying monopole. Here both the source and the evolving field that changes it are calculated. No external pulse is applied.

## Which source does the wave sample?

Let q=|u|² and f=−N⁶v⁵/r³. The scalar wave equation is v_tt−v_rr=(q+f)/r. Define the two spatial transforms

    S_s(t,k) = ∫₀ᴿ sinc(kr) s(t,r) dr,      s=q or f,     sinc(x)=sin(x)/x.

S_q(t,0)=1 by action conservation. With I₂=∫r²q dr, S_q(t,k)=1−k²I₂(t)/6+O(k⁴) at fixed time in the finite domain. For the two compact shells with common chirp, N=1, over times 2400 to 4000 sampled every 8, the standard deviation of S_q was 6.83×10⁻¹⁴ at k=0, 1.32×10⁻⁹ at 10⁻⁶ and 5.29×10⁻⁹ at twice that k. The fifth-power term had standard deviation 2.30×10⁻⁵ at all three. The sampled ordering reverses between .000128 and .000256. The smallest nonzero temporal Fourier bin of this observation is .003927. A wave at the crossover momentum requires a much longer observation to resolve.

To test what actually travels outward, measure Y=(v_t−v_r)/2 at radius D and time τ+D. Oddly extend v through the regular origin and integrate on a characteristic. With vanishing initial field and no incoming boundary disturbance, the separate contributions are

    A_s(τ) = ½ ∫₀ᴰ s(τ+r,r)/r dr − ½ ∫₀ᴿ s(τ−r,r)/r dr,      s(t<0,r)=0.
    Y(τ) = A_q(τ) + A_f(τ).

With a prepared initial field and zero velocity, add −v_r(0,τ)/2 when 0<τ<R, writing arguments as (time,radius). In the infinite-domain far-field limit, for a sufficiently localized source proportional to exp(−iωt), A_s equals −iω times its spatial transform at k=|ω|. This is the momentum sampled by a propagating wave of unit speed. The finite-distance identity above is the primary test. Frequency estimates on finite windows mix neighboring frequencies. The measured outgoing derivative can also contain a static near-field gradient. Its square isolates one characteristic contribution and is not by itself a net flux. We do not assign separate positive radiated energies to two interfering sources.

## Unprepared shells

Using the [same launches](../../round346/matter/README.md) with zero initial scalar, compare RMS amplitudes over 2400≤τ≤4000. D=2200 and R=4800. At N=1 the ratios RMS(A_f)/RMS(A_q) were .04089 for common chirp, .09014 for staggered chirp, .08146 for zero chirp and .01906 for reversed outer chirp. The normalized inner products were between −.997 and −.965. In the common-chirp case the matter amplitude 4.460×10⁻⁶ fell to a measured 4.279×10⁻⁶ after interference. The largest matter frequency bin was k=.007854, with amplitude ratio .03910. No fifth-power term won in any of the first 25 bins of the four launches. The peak-bin comparisons are safer than the very weak high-frequency bins.

In the common-chirp run RMS(A_f)/RMS(A_q) fell to .000640 at N=.5, .0000100 at N=.25 and zero at N=0. At .25 the calculated contribution lies below the full detector reconstruction discrepancy. Its size comes from the source integral alone. In exploratory variants outside the N≤1 range of the [R346 proof](../../round346/matter/theorem.md), the ratio reached .961 for staggered chirp at N=1.5 and **2.41 for common chirp at N=2**. The fifth power can dominate when its coefficient increases. These two variants were screened at a single resolution.

A separate check tests the mechanism behind the matter term. Taylor expanding s(τ±r,r) gives

    A_q ≈ d(∫q dr)/dτ + I₂‴/6 + … = I₂‴/6 + …

Here the first term means the time derivative of total action. The approximation requires sufficiently slow changes across each contributing radius. The global matter distribution includes escaping waves, so no uniform accuracy is assumed. Using only the sampled transforms, a cubic extrapolation in k² followed by centered differentiation in time predicts A_q with relative RMS error 6.3%, 7.0%, 7.4% and 3.6% in the launch order above. These values use k=0,.000128,.000256,.000512 and an 11-point time stencil, leaving 48 units off each end. Varying the wavenumbers and stencil gave errors below 7.5% on these launches. For common chirp the simpler monopole approximation dS_f(t,0)/dt predicts A_f to .44% relative RMS. Thus both a size change and a varying total source matter, with different leading time derivatives.

## Nearly cancelling radiation in a prepared state

Start from a [stationary solution](../../round126/dynamic/report.md), perturb the matter size by a factor a using u(r)→u(r/a)/√a, leave the equilibrium scalar profile unchanged and evolve freely. Use D=600, R=1800, 100≤τ≤900. This excites a different state from the falling shells.

1. At N=1, a=1.10, the fifth/matter ratio was .661 on the finest mesh. Holding both shapes fixed gives a rough cancellation estimate .661 N⁶=1, or N≈1.072. The shapes actually change with N. We recomputed the equilibrium for each N.
2. At N=1.075 the ratio reached .963 with a normalized inner product −.99915. At N=1.125 the ratio was 1.209. At N=1.25 it reached 1.946. These 10% tests helped select a crossover. They do not measure an exact zero.
3. We then predicted strong suppression near N=1.084 and changed the test to ±3% size perturbations. At h=.125 the individual detector RMS amplitudes were **1.55% and 1.80%** of their respective matter terms. To reduce effects even in the perturbation, subtract the two runs and divide by two. The resulting odd response had fifth/matter ratio 1.00382 and cosine −.999951. The measured amplitude was 1.064% of its matter contribution. For comparison the ratios of detector to matter in this odd response at h=.25 were 33.84%, 1.153% and 20.84% at N=1,1.084,1.125. At the strongest matter bin, ω=.031416, the real part of detector divided by matter crossed from +.338 to −.208. The finest N=1.084 value was −.00396.

N changes the interaction coefficient in these normalized equations. For each run both terms are evaluated along **the same actual trajectory**. Removing the fifth power from the equations would change that trajectory. The cancellation is a measured interference effect. It establishes neither a nonradiating normal mode nor a longer lifetime. The near cancellation suggests testing the complex radiation amplitude of the linearized breathing mode with outgoing boundary conditions, followed by long-time tracking of energy loss into scalar and dispersive matter channels separately.

## Checks and limits

* The 35 trajectories used the R346 solver with Δt=h/2. The primary shell grid h=.5 repeated at .25 gave .04089 and .04079 for the amplitude ratio. The reconstruction RMS error relative to Y was .0061% or less in both. Halving the domain radius to 2400 gave .04086 with an outgoing wall and .04136 with a reflecting scalar wall. On this small box the waveform reconstruction error reached **4.6%** in both runs, falling to 1.15% after averaging in 8-unit blocks. Boundary and short-scale errors are unresolved there. In the primary box moving the detector to 1200 gave .04095. No strict matter propagation bound is assumed.
* At h=.5,.25,.125 the unperturbed stationary detector residual decreased from 7.57×10⁻⁷ to 1.90×10⁻⁷ to 4.69×10⁻⁸. The N=1, 10% perturbation detector amplitude converged to 2.19×10⁻⁵. In the N=1.084 odd response, switching D from 600 to 300 at h=.25 changed the detector/matter ratio by less than 10⁻⁶ absolute. Refinement changed it by .00089. The finest measured residual remains nonzero. The equilibrium profiles themselves have a fixed logarithmic mesh .005.
* This experiment resolves one source assumption behind the dimension study. A low-frequency expansion at fixed spatial support and an actual family of slowing oscillators may give different conclusions if the source size or coupling changes. No slow-frequency sequence of bound states or comparison across spatial dimensions was performed here.

## Data and replay

Run `sh replay.sh scores` for hash verification and recalculation. Use `sh replay.sh` in a copy for the full serial C++17 and Python 3 replay. The standalone solver.cpp incorporates the R346 evolution and R126 profile interpolation. The optional build.py regenerates it from base.cpp and the neighboring R126 source. The extended profile generator reuses radial.py from R125. See [protocol](protocol.md), [size moment](moment.md), [coefficient scan](extension.md), [centered response](node.md), [data key](columns.md), results (`results.json`) and checks (`checks.log`).
