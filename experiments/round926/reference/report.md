# R926 · One calibrated local clock is sufficient on these records

**One W reference phase per exposed observation passes 92/100 irregular and 97/100 bounded-dropout schedules.** The four observed exposures never share a post-launch acquisition. The second reference and W amplitude needed in R922 are now restricted to a prior calibration. The price is a repeatable reference. Adding 1 ppm differential drift to one co-read clock reduced 97 passes to 13 on a separate panel.

## What the detector receives

[Protocol](protocol.md) fixes the [R922](../../round922/latent/report.md) geometry. For each shift j versus zero the W₀, Wⱼ, M₀ and Mⱼ exposure schedules are disjoint after launch. These four assignments repeat for j = 1 through 4. The raw observations are the 125 channels at the fixed launch site. Phase is the unwrapped argument of the complex k=2 projection against its launch direction.

**Prior calibration.** Use the isolated W and M histories from [R840](../../round840/source/), with corresponding observations in both. Fit the R922 local ellipse in W phase, using projected W amplitude, Gaussian width 2 radians, quadratic variation and compact support ±10 radians. The resulting common monotone coordinate C gives two tables, W phase to C and M phase to C. Both are available before observing any exposure. Learning the mapping needs paired isolated readings and a calibration spanning the phase range of use.

**At each exposure.** Read only the exposed phase p of species q and one reference W phase w alongside it. Map both through their respective tables using eight calibration knots on each side. The local response is

    D = C_q(p) − C_W(w).

Align the four D streams by interpolating on their C_W labels to W₀ labels, using two observations on either side. Form (Mⱼ−M₀)−(Wⱼ−W₀). No online isolated M reading, W amplitude, time label, frame count as duration or fitted frequency enters this step. It is delayed. At tested cutoffs previously emitted values agreed exactly, and the most recent available result was at most 14 archived frames old. The evaluator supplies the cutoffs. No table extrapolation is used.

The local co-reading is obtained from isolated [R860](../../round860/memory/) W at the same acquisition as the exposure. This is a deterministic repeat with projected W phase within 5.1×10⁻¹⁴ rad of R840, and M within 6.6×10⁻¹⁴. It represents an ideal co-read standard. The data do not demonstrate construction or transport of such a clock. Switching to one M standard or one standard of the exposed species reproduces the main scores at reported precision.

## Frozen results

The evaluator selects three nominal arrival intervals from [R899](../../round899/phase/protocol.md). On each retained interval fit response against the W₀ reference label, producing twelve contrasts in ppm. Pass requires RMS below 1 ppm and correlation above .8 with the frozen R899 prediction. External time regression gives the same pass counts. Each primary mask family required 90/100. Rejected masks count as failures.

| Schedule | Valid | Passes | RMS ppm 5th / median / 95th on valid masks |
|---|---:|---:|---:|
| Four regular slots | 24 | 24/24 | .367 / .472 / .725 |
| Random adjacent swaps | 100 | 92/100 | .288 / .578 / 1.057 |
| Bounded dropout | 100 | 97/100 | .298 / .493 / .950 |
| Unrestricted dropout | 41 | 39/100 | .303 / .522 / .856 |
| Bounded dropout plus swaps | 5 | 5/100 | .324 / .383 / .720 |

Seed 926. Dropout proposals have probability .10, bounded deletions are separated by at least three acquisition slots. Unrestricted and mixed schedules often violate the principal-angle branch check. Assuming forward motion between zero and one turn per gap instead gives 95 and 90 passes on those two panels. Order alone cannot verify that assumption. These are alternative masks on the same simulated histories. Results (`results.txt`)

## How much calibration is needed?

Controls (`controls.txt`) use 100 fresh bounded-dropout exposure panels, seed 927. Keeping the original dense donor gives 97 passes. Independently thinning the calibration with bounded dropout gives 91. Synthetically shifting the donor by half a frame gives 97, randomized fractional offsets give 94. The synthetic measurements use cubic interpolation of the complex donor fields, with timestamps confined to generation. Dense donor support helps. Reading only every second calibration point gives 1 pass, and retaining raw W phase without ellipse correction gives zero.

Perturbing the co-read W phases independently with Gaussian noise of standard deviation 10⁻⁶, 10⁻⁵ or 10⁻⁴ rad gives 96, 86 and 2 passes. Multiplying only the Mⱼ slot's reference phase by 1 plus a differential drift of 1 ppm gives 13 passes and median RMS 1.11 ppm. At 10 ppm there are zero passes and median RMS 9.98 ppm. A common drift shared by all slots is a different perturbation. These are sensitivity tests on phase readouts rather than measured device noise.

## Why no shared clock is ambiguous

Suppose only ordered phases and the two calibration tables survive. Each exposed reading determines an internal age y = C_q(p). There is no observed label x for when it occurred. Under any strictly increasing reassignment x′ = h(x) fixing launch, the same readings are consistent with response y−x′ at the new labels. The measured slope changes from dy/dx−1 to (dy/dx)/h′−1. Distinct schedules permit different assignments for each slot, even with the interleaving order preserved for sufficiently small changes.

Constructive check (`ambiguity.txt`) keeps every measured y fixed in a stride-four panel and dilates only the hidden Mⱼ labels by 10 ppm. Every interleaved label remains ordered on the usable support, with minimum separation .404 rad. Contrast slopes move by −9.97 ppm at the median. The opposite dilation moves them by +9.97 ppm. Both explanations agree on the exposed readings. This is an identifiability obstruction for ordered phase-only data with unknown sampling schedules. A supplied dynamics model, event synchronization, a known cadence or extra waveform information can impose further constraints.

Run `sh round926/reference/replay.sh` from project root. [Main estimator](one.py), [calibration and drift controls](calibration.py), [ambiguity check](ambiguity.py).
