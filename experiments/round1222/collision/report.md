# Two incoming pulses break the exact timing transformation

Two backgrounds can have **identical central field history** and give different readings of the same finite clock at a fixed center. In the weak probe equation at h=.0625, two additive +.2 pulses gave peak timing errors of 3,492 and 2,367 ppm. A separable prescribed mass with the same central history gave errors below .2 ppm. Both tests use the same stationary phase calibration. In the original coupled lattice with weak but finite clock amplitudes, the errors track the additive prediction. A calculation from the overlap of the two incoming pulses predicts the first nonzero discrepancy.

## Design and theory

Follow the [frozen plan](protocol.md), extending the [R1219 neutral launch](../../round1219/wave/protocol.md) with the compact pulse from [R1221](../../round1221/memory/protocol.md). Set c=√.95, u=t−x/c and v=t+x/c. Z(s) rises from zero to one between s=96 and 128 using S(y)=10y³−15y⁴+6y⁵ with y=(s−96)/32, returns symmetrically to zero by 160, and vanishes elsewhere. Write L=Z(cu), R=Z(cv). Clock harmonics have mₖ=sin(πk/5)/√2, k=1,2. Launch the normalized complex modes from q=exp(−x²/288), qₜ=−imₖq. Reflection symmetry fixes the detector at the single node x=0. Gauge each unwrapped negative phase against its own stationary reference by monotone cubic inversion.

The smooth weak equation is

    4 qᵤᵥ + m²ρ² q = 0.

The three positive backgrounds are

* **Sum** ρ=1+δ(L+R). This solves the free neutral equation.
* **Product** ρ=(1+δL)(1+δR). This agrees with the sum outside the overlap.
* **Matched product** ρ=√[(1+2δL)(1+2δR)]. This agrees with the sum on the entire detector worldline.

Only the first is prepared as a dynamical neutral wave. The other two are prescribed coefficients of the linear equation. If ρ²=F(u)F(v), set U′=F(u), V′=F(v), using identity coordinates before arrival. Then the transformed equation is exactly free with variables U,V. At the fixed center the transformed time (U+V)/2 equals τ=∫ρ(0,t)dt. The transformed rest packet therefore gives the correct central reading and amplitude. Exact matching of initial data holds for compact support inside |x|<96. The simulated Gaussian has tails at and beyond 96, below 1.27×10⁻¹⁴ at launch. Those data and the discretization preclude literal exact equality in the tests.

For the sum, ∂ᵤ∂ᵥ log ρ² = −2δ²(∂ᵤL)(∂ᵥR)/ρ², nonzero on open parts of the overlap. No such independent reparameterizations of the null axes can remove this term. Failure of that transformation alone would not imply an observable discrepancy at x=0. We test that separately.

## Measured weak response

[KG integration](kg.cpp) uses the even half-domain 0…384, second differences and RK4 at h/4, with sampling every quarter time unit. The distant boundary is outside the continuum domain of dependence to the final times. The [scorer](score.py) integrates the central polynomial exactly and compares increments on every sampled interval with Δτ≥32. Entries are signed extrema of the two errors and their difference, in ppm relative to Δτ. The columns marked Δ at 240 are the excess of indicated age above τ in simulation units.

| Background | δ | h | Δ₁ at 240 | Δ₂ at 240 | First | Second | Pair |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sum | +.05 | .125 | .02605 | .01912 | 323 | 214 | −125 |
| Sum | −.05 | .125 | .03121 | .02440 | 439 | 306 | −160 |
| Sum | +.10 | .125 | .09544 | .06868 | 1,125 | 739 | −426 |
| Sum | −.10 | .125 | .13517 | .10943 | 2,071 | 1,491 | −690 |
| Sum | +.20 | .0625 | .32017 | .23001 | 3,492 | 2,367 | −1,212 |
| Sum | −.20 | .0625 | .61490 | .53021 | 11,244 | 8,871 | −3,005 |
| Product | +.20 | .0625 | −.000003 | −.000004 | −.15 | −.22 | .20 |
| Product | −.20 | .0625 | −.000003 | −.000005 | −.23 | −.27 | .22 |
| Matched product | +.20 | .0625 | −.000002 | −.000004 | −.14 | −.18 | −.19 |
| Matched product | −.20 | .0625 | −.000004 | −.000006 | −.27 | −.32 | −.21 |

The full window is [0,256]. The additive .05 cases meet the operational 500 ppm threshold despite their nonzero discrepancies. The additive ±.2 cases fail on every one of 4,753 qualifying intervals even in [200,256], after ρ(0,t) has returned to one. The two modes can still agree with one another to 368 ppm there. At δ=+.2, h=.25, .125 and .0625 the first-mode sum peak is 3490.61, 3491.59 and 3491.84 ppm. The matched-product peak falls from 1.66 to .42 to .14 ppm in magnitude. At the finest spacing the normalized complex field departure from the free solution at τ reaches .147 for the positive sum and .267 for the negative one. Both separable controls remain below 4×10⁻⁶ for the same signed pulses. Full results (`scores.csv`).

## The overlap predicts the leading discrepancy

After the main runs, [a separate test](prediction.md) predicted the second-order coefficient without using either collision waveform in the calculation. Squaring the sum and subtracting the squared product gives −2δ²LR + O(δ³). Through second order the field difference is δ²w with zero initial data and

    (∂ₜ² − c²∂ₓ² + m²) w = 2m²LR q₀,

where q₀ is the freely evolved packet. At t=240 the product age exceeds the sum’s central prediction by δ²J, with J=∫Z(ct)² dt=25.7249637. If the phase is regular, the additional phase-induced age difference per δ² is Im(w/q₀) / Im(q₀′/q₀) at x=0. The [independent Fourier calculation](predict.py) evolves the free packet analytically mode by mode and integrates the source with the retarded propagator sin(ωₖΔt)/ωₖ. Three refinements agree to seven decimal places. The field terms are −14.2516375 and −17.1078126, giving predicted sum excess coefficients **11.4733262 and 8.6171511**.

To compare at finite h=.125, subtract the product readings, take the even average over ±δ, divide by δ² and add J. This suppresses odd terms and common discretization errors. New ±.02 simulations gave 11.46536 and 8.64055. At ±.01 they gave 11.47109 and 8.62358, relative discrepancies .019% and .075%, both within the follow-up 1% target. Quadrature and new trials (`predict.log`). The leading response depends on the entire overlap through the retarded propagation of the packet. It cannot in general be computed from the clock’s local ρ history alone.

## Full coupled equations

[The full solver](full.py) modifies the R1219 launch, velocity and path while retaining its five-field dynamics and equilibrated bond preparation. No external potential is applied. Each harmonic starts at A divided by the reported scale, A=.009208151015845567. At h=.125, A/256 and δ=+.2 the measured excesses at 240 are .320152 and .230012. At −.2 they are .614916 and .530184. These differ from the corresponding linear sums by less than .00003. Total energy drift stays below 1.5×10⁻¹¹ and the nonneutral energy center stays within 1.1×10⁻⁹ of zero. At least 71% of that energy lies within radius 24 in those cases. The measured central mean differs from the incoming analytic background by up to .000071. The finite lattice supports dispersive neutral signals and compensated edge dynamics, so it need not reproduce the prescribed continuum coefficient exactly.

At A/16 the positive residuals are .3230 and .2333. At full A and h=.25 they are 1.2494 and 1.1507, with a background discrepancy nearly .07. At full A for negative δ they even change sign. The full-amplitude comparison is against the free incoming prediction and includes clock feedback. This evidence concerns a finite-width wave clock. It does not rule out pointlike clocks, different preparations, or additional measurements recovering the scalar history.

Run sh replay.sh to score the saved arrays and repeat the Fourier calculation and new small-pulse trials. Run sh replay.sh full to regenerate the main integrations too. Requires C++17 and the R408 Python environment with NumPy and SciPy. [Saved-record replay](replay.sh) passed locally.
