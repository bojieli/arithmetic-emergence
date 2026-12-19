# R486 · A radial mixed-orientation family in the original potential

**The weak y-orientation candidate survives the full nonlinear field equations as a radiating approximate core.** The calculated profiles retain large components of all five y momenta. There is no y projection, counter averaging or potential replacement in their subsequent evolution. This finding is about localized solutions in three-dimensional radial space with 125 internal fields. It does not test formation, general spatial perturbations, permanence or the remaining internal w modes.

## Field construction

Use the R482 weak quartic minimum as a seed in the lowest eigenvectors of the linear operator. For each y momentum q the fundamental shape is translated by 3q in x and multiplied by exp(2πiqy/5). The five coefficients in q=0,1,2,3,4 order are .69177581, .02803415−.46928567i, .19001402−.06002362i, .19001402−.06002362i and .02803415−.46928567i. The radial starting amplitude and neutral field come from R466's rev branch at the same frequency. Newton updates change all coefficients separately at every radius.

Expand the real field as Σ Aₙ(x,y,r) exp[in(4πz/5−ωt)] with A₋ₙ=Aₙ*. For each n, the 25-dimensional cell matrix Mₙ is the x,y nearest-neighbor Laplacian divided by 8 with y hops carrying factors exp(±4πinx/5). The orig force is

    Fₙ = Σⱼ Aⱼ Mₙ₋ⱼ(Σₛ Aₛ Aₙ₋ⱼ₋ₛ)/2.

Enforce simultaneous inversion x,y→−x,−y, giving 13 independent complex sites per harmonic. The reduced operator is self-adjoint in the metric of orbit sizes. check via test.py expands back to all 125 fields and evaluates the unprojected orig force independently by index rolls over 48 time phases. Largest convolution and analytic-Jacobian errors are 5.7×10⁻¹⁴ and 6.8×10⁻⁹ on random real test fields through N=4.

For each frequency solve (−Δ−n²ω²)Aₙ+Fₙ=0 with radial midpoint second differences on r times field deviations, 1/r neutral exterior and discrete outgoing or evanescent ghost per mass eigenchannel. A local penalty on the first harmonic imaginary component at x=y=0 near r=5 fixes time phase. Dissipative imbalance requires a residual there, which is reported. The evolution removes the penalty. Harmonic truncation misses terms at frequencies above Nω. Accordingly these profiles are approximate and cannot be interpreted as exact periodic localized objects.

## Quantitative tests

At N=4, R=500, profile mesh h=.5, the normalized integrated squared amplitudes of A₁ in the y Fourier basis give the weights below. Each ± column is per mode. I is the phase-averaged N₂−4N₁ evaluated on the harmonic profile, integrated to R including any radiative tail, so it is not a strictly localized or conserved charge.

| ω | I | y=0 | y=±1 | y=±2 | discarded force norm | outgoing power estimate |
|---|---:|---:|---:|---:|---:|---:|
|.394591845|44.513|.508865|.202775|.042793|7.22e−4|5.01e−10|
|.407|27.040|.489072|.214809|.040655|1.87e−5|7.34e−17|
|.412|17.136|.482757|.218557|.040064|5.81e−7|5.85e−11|
|.414|11.370|.480401|.219939|.039860|2.09e−8|2.13e−15|

The discarded force is the L² norm summed over omitted positive and negative harmonics through 3N, with internal averaging. For .394592 the norm drops .02785 → .00492 → .000722 as N=2→3→4. The phase penalty contributes only 4.2×10⁻⁹ in that norm at N=4. Across the table the Newton equation residual is below 10⁻¹¹ per real component.

At .394592 the y=0 fraction becomes .508850 on halving h and .508865 on doubling R. The corresponding .414 values are .480401 and .480401. Starting Newton from the uniform-y subspace instead gives y=0 fraction one and reproduces the other R466 family. At .394592 the uniform preparation predicts 5.77×10⁻⁹ versus 5.01×10⁻¹⁰ here. Thus selection of internal orientation also affects radiation. These are equal-frequency comparisons. Smaller predicted radial emission by itself does not establish stability.

## Unforced 125-component test

The time-domain solver uses all x,y,z sites, no inversion restriction and the real orig cell force. Use fourth-order radial differences, leapfrog dt=.05 h=1 and a damping layer from r=300 to 500. Neutral exterior follows 1/r, high harmonics are tapered between 200 and 280. We sampled energy inside radius 100 every two time units through 12000. For the wider weak profiles this captures only part of the energy.

| ω | E100 at start | E100 minimum | E100 final | range of y difference norm |
|---|---:|---:|---:|---:|
| .394591845 |18.037932|18.037900|18.037906|3.93172–3.93777|
| .407 |11.105400|11.104650|11.104650|3.09154–3.09260|
| .412 |6.981984|6.981876|6.981990|2.45303–2.45333|
| .414 |4.088971|4.088798|4.088931|1.87984–1.87993|

The y norm is the radial L² norm of adjacent-y differences including momenta divided by .4 in quadrature, normalized by cell count, without the 4π factor. At .394592 halving h gives E100 minimum 18.037903 and halving dt gives 18.037914. A first-pass diagnostic had the wrong sign on a neighbor in the energy derivative. Those files were replaced by complete reruns after correcting it. The independent direct-space initial energy estimate from checkforce.py gives 18.0385, with crude quadrature.

A finite perturbation adds ε cos(2πy/5) sin(2πz/5+.7x) times the initial local cosine amplitude in the k=2 pair. At ε=.01 all four persist. At ε=.05 the strongest two starts retain E100 ≥18.05349 from 18.05588 at .394592 and ≥11.11453 from 11.11635 at .407. This is one perturbation family, not a full tangent-spectrum test. R482's small negative curvature at the strongest point warns that a slow instability may lie outside the observation window.

At .394592, Hann-demodulating the flux at r=100 in the unforced test over t=1000–6000 gives 2ω power 4.92e−10 and 4.98e−10 on halving dt, consistent with the 5.01e−10 boundary prediction. The corresponding broadband estimates 7.32e−10 and 6.00e−10 are less precise. At the weaker points the current at 100 cannot be used to confirm small outgoing power. The evanescent tails are significant there and some measured currents are inward. A cutoff and detector study is required before inferring a radiation rate in those cases.

## Replay

Use sh replay.sh after R466 and R470 on cloudml3. Standard compressed m files give r at spacing .25, real X (vacuum one) and P in [r,x,y,z] order and w. Raw coefficient files store the inversion-reduced real array A, reconstructed by mixed.unpack and lookup. metrics.txt covers profile convergence, test.txt the independent force checks and score.txt the nonlinear measurements. The u files have columns t, y-core norm, y-total norm, field norm, E100, current100. Their inherited header omits the last two labels. In score.txt the columns after filename are initial/min/max y norm, initial/min/max/final E100 and Hann mean current. radiate.txt gives window start, total current and first through fourth temporal harmonics.

## Subsequent transverse test

R470 resolved the R482 warning on the .394592 N4 mixed branch. A targeted inversion-odd perturbation grew by a factor of about 49.65 by t=160000. Nonlinear and tangent rates were 2.43844e−5 and 2.43852e−5, near the R482 estimate 2.46836e−5. E100 stayed above 18.037825 from 18.037932. Energy retention alone missed this instability.
