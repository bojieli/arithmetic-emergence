# R457 · A second approximate charge and the physical origin of the beat

**Result.** The conspicuous oscillation of N₁+N₂ in orig is largely reversible transfer between two waves. A different charge I=N₂−4N₁ is exactly conserved by the interaction producing this transfer. The remaining vertices violate I. The first resonant approximation predicts the observed trend of the frequency to within about 7%, but overpredicts the swing. A correction constructed from the discarded interaction suppresses the fifth harmonic of I by more than 40-fold. The slow change of I survives. It must not be interpreted as a universal radiation rate.

## Which processes survive

Set q(1)=−2, q(2)=1, q(−k)=−q(k) with q(0)=0. This gives the stated I because N₁ already includes a factor of 1/2. The intersection of the exact mod-five rule with integer q conservation keeps all pairwise balanced terms and 0122 plus its conjugate. The other vertices violate I by five units. Up to conjugation they have labels (−2,−1,−1,−1), (−1,−1,0,2) and (−1,2,2,2).

Flip the sign of the ±2 amplitudes by T₂. Define Vres=(V+V∘T₂)/2 and Vodd=(V−V∘T₂)/2. This is a different projection from rev, which flips ±1. Let Vλ=Vres+λVodd. At λ=1 we recover orig, at λ=0 I is exact. Averaging under T₂ realizes the rotating-wave truncation because the excluded terms carry phases ±5ω for co-rotating fields. It does not give a small parameter for every configuration. A freely propagating counter-rotating mode can violate that approximation.

For positive-frequency counter label 2 and its second harmonic label −1, write J and K for their ordinary nonnegative actions. Then

    Q=N₂+N₁=J−K/2,   I=J+2K,   Q=I−(5/2)K.

Hence the amplitude of N₁ at the Q peak should be exactly 1/5 of Q in Vres. This explains R451's 20% fraction and the lack of a corresponding large energy loss.

## Predicting the slow oscillation

Freeze the rev profile and retain the reflection-even k=1 eigenchannel with μ=.66855175 identified independently by R451 ablation. From R447 take the second harmonic Hessian block projected onto this eigenvector. Solve the one-dimensional Dirichlet equation for radial r times the field to R=250. The lowest bound frequency Ω runs from .76636 to .74852. Its source overlap squared takes 99.0–99.9% of the sum for the first five states. Other channels, including continua, were omitted in this projection.

Keeping the source wave externally fixed would predict the period 2π/|2ω−Ω|. It gives almost no dependence on J, and fails. Instead normalize the bound radial eigenfunction b by ∫b² dr=1. The complex Fourier amplitude of the second harmonic is √(5K/(8πΩ)) b/r times its unit cell eigenvector e. Write S₂ for the R447 source at J₀. Then

    g = √(2π/(5Ω)) |∫ dr r b eᵀ S₂| / J₀
    H = ωJ + ΩK + 2g J√K cosφ + c K²   (at fixed I),
    K̇² = K [4g²(J₀−2K)² − K(2ω−Ω−cK)²].

The last equation follows from initial K=0 and the conserved Hamiltonian. The period is twice the integral dK/|K̇| to the first turning point. No frequency or amplitude is fit. The simplest approximation has c=0. For the quartic correction evaluate the phase-averaged diagonal quartics A J²+B JK+C K² on the two fixed shapes, subtracting constant and linear pieces already incorporated in ω,Ω. Then c=4A−2B+C. shift.py also tests a static mean-field readjustment. Its predictions are worse, which argues against assuming instantaneous adiabatic relaxation of all neutral modes.

| ω | frozen | depletion | + quartic | + static neutral | orig R451 | Q width predicted, measured |
|---|---:|---:|---:|---:|---:|---:|
| .394592 |275.3|205.7|207.1|191.0|218.5|12.89, 10.31|
| .391000 |273.7|192.2|194.3|174.5|198.6|16.42, 12.77|
| .388200 |276.5|184.2|187.1|164.0|187.3|19.43, 14.42|
| .385336 |283.6|177.9|182.0|154.9|179.6|22.79, 15.92|

These are early-window periods, not loss times. The R451 values use radial domain 1600, h=.5, dt=.1 over t=0–1200. Increasing radial eigenfunction resolution h=.25→.125 changes predicted periods by less than .03. Treat exact-looking matches as accidental given the systematic width error and short observation windows.

## Test by changing the force

The radial runs repeat R451's preparation, no absorber, before reflections from the outer edge. Initial profiles were solved under rev. The exact Vres truncation retains most of the oscillation.

| profile | period orig, Vres | Q width orig, Vres | I width orig, Vres |
|---|---|---|---|
| J38 |218.5, 214.9|10.306, 10.159|.483, 3.8×10⁻¹²|
| J44 |180.2, 175.3|15.924, 15.564|1.117, 3.9×10⁻¹²|

The diagnostic cadence is .4 with Hann interpolation on a discrete Fourier grid, causing small differences from R451. At fixed dt=.1 halving h from 1 to .5 changes these Q widths by <.003. At fixed h=1 halving dt=.2→.1 changes periods by up to 3 time units. Truncating V enforces conservation, so only the survival of the Q signal tests the physical mechanism.

## What violates I

Write θ for the co-rotating phase. For a perfectly rigid field the torque is İ=−λ∂θ∫Vodd. Therefore the first corrected action

    I* = I + λ∫Vodd / ω

cancels the leading oscillatory violation when θ̇≈ω and the envelopes are slow. Using only the initial ω at h=1,dt=.1, the Hann Fourier norm in angular frequencies [1.6,2.2] falls to .01483 of the original for J38 and .02346 for J44 at λ=1. The fast standard deviations above a Gaussian low pass of σ=10 fall from .0655 to .0173 and .1230 to .0511. The slow standard deviations fall only from .0146 to .0114 and .0434 to .0384. Correcting a visible fast oscillation does not establish long-time conservation.

Pairing ±λ runs separates odd and even response. Over t=50–1150 the slow RMS change in the even component divided by λ² is .0557, .0546 and .0429 at λ=.05,.25,1 for J38. It is .2693,.2567,.1596 for J44. The odd component divided by λ is .00762,.00797,.01306 and .04182,.04354,.06993 respectively. This fails the expectation that phase averaging alone eliminates all linear response. The fifth harmonic dominates the odd spectrum but J44 also has a low angular frequency near .027. The signed intervention changes the interaction, without averaging over independent initial ensembles.

### A failed quantitative prediction for the residual

For a co-rotating forced sideband n=3,4,5,6 the counter weight is n−5. Relative to the extended phase action, each such quantum lowers I by 5. side.py uses the cubic force of the two-mode solution at K and the local vacuum resolvent [(nω)²−M(2n)]⁻¹, neglecting gradient, scattering and outgoing flux. With sideband actions Kₙ it predicts an in-phase I/Q ratio of 2 Σ ΔKₙ/ΔK. At the turning point this gives .00574 for J38 and .01020 for J44, dominated by n=3. Compare the signed-even Fourier ratios divided by λ² at λ=.05. J38 gives .00549+.00311i and J44 gives −.00081+.00137i. The simple estimate misses the phase and even the in-phase sign of J44. This remains a limitation.

### Outgoing steady contribution

Use a separate path Vrev+ε(Vorig−Vrev) for comparison with R447. To leading order the two emitted harmonics have weights +2 and −2. A slowly moving rev branch loses action at (P₂ω+P₃ω)/ω if it supplies the radiated energy, while the escaping I current is P₂ω/ω−2P₃ω/(3ω). Thus

    dI_core/dt + I flux out = −5 P₃ω/(3ω)

in the coherent steady approximation. This is independent of P₂ω, the dominant energy channel. R447 predicts P₃ω/ε² of about 4.22×10⁻¹⁵ and 1.14×10⁻¹¹ for J38 and J44. R444 measures 4.21×10⁻¹⁵ and 1.13×10⁻¹¹ at ε=.01, radius 200 and Hann window 1000–8000. The implied torque coefficients are only about −1.8×10⁻¹⁴ and −4.9×10⁻¹¹. This comparison checks the outgoing harmonic, not a direct measurement of total I drift. Neither relation extrapolates to λ=1 early transient, a populated free mode, or steady full orig without further checks.

## Replay

Run sh run.sh, sh signed.sh and sh improved.sh from this directory with cloudml3 access. The signed scripts use rad.cpp generated by the first script. Local analysis needs NumPy and SciPy and sh analyse.sh. sol*.npz are the four archived profiles. A mode suffix 0 means orig and 1 means Vres on the r files. The s and i files give λ directly. The files in R444, R447 and R451 are independent cross-checks. R457 uses CPU only.

## Six further tests at weak binding

Using the R458 rev initial profiles, I repeated the unchanged two-mode analysis on the weak branch. The predicted period grows with the diminishing nonlinear coupling. The μ=.668552 channel opening near .408825 does not abruptly disrupt this early exchange. The stronger effect seen in R447 concerns escaping power in a different perturbative limit.

| ω | quartic prediction T | measured T | predicted ΔQ | measured ΔQ |
|---|---:|---:|---:|---:|
| .407 |301|314|3.024|2.746|
| .4085 |321|330|2.132|1.965|
| .4089 |327|334|1.913|1.779|
| .410 |344|347|1.354|1.301|
| .412 |380|380|.549|.548|
| .414 |423|426|.091|.094|

The frequency-domain model uses fixed R=700 and interpolated input samples from a unit lattice. The measured column uses radial orig over t≤1200, h=1,dt=.1 and a Hann-window peak. Only about 3–4 oscillations fit, with fewer than three for .414. They indicate early behavior only. Replay via sh held.sh, sh refine.sh and python3 held_score.py after the previous radial commands. Requires the R458 h=1 files under /public-tools/r458.

At dt=.05 the .407, .4089 and .414 periods become 312.08, 331.83 and 422.81 with swings 2.720, 1.756 and .09216. The small step dependence does not affect the trend. A fine-space check on these additional weak starts remains outstanding.
