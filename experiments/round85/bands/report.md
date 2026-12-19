# Can one static metric predict how both clocks bend?

**Two packets on the same lattice traveled at nearly identical speeds. One bent 4.59 times as much as the other.** They had the same internal harmonic and initial width. Their carrier wavelengths differed. A common static metric calibrated on the first packet overpredicted the second bend by 441%. A prediction using each packet's dispersion missed by 5.72%.

![The two no-drive paths nearly coincide. Their transverse displacements separate when the field is turned on.](bands.png)

## Why compare two wavelengths?

The earlier R81 experiment found a small outward deflection around an externally sustained source. It persisted when the source reversed sign and grew nearly quadratically with its strength. We tested whether one effective static metric, with a time component perturbed in proportion to the squared field, could explain that signal. A metric with ordinary geodesic motion assigns a single trajectory to a point probe at a given event and velocity.

In this lattice the group velocity rises and then falls with wave number. This lets us change the wavelength while holding the translation speed fixed. We refined each launch using only the no-drive trajectory. Since extended packets spread differently, we averaged the predicted force across each measured vacuum profile throughout the encounter. That average and the prescribed measurement window give a template $T$ for the expected bend at unit coupling.

In the first comparison the fitted speeds were 0.679992 and 0.679955. Their no-drive paths stayed within 0.00755 units over 64 time units, against an initial packet width of 9.5. The source sat 12 transverse units off the path. We repeated the encounter with opposite source signs. We averaged the two lateral displacements relative to the same packet traveling without the drive. We define bend as the increase in outward speed from the first to the final 16 time units.

The long-wave packet bent by $1.0412\times10^{-6}$. The short-wave packet sampled a slightly stronger average field gradient, so the calibrated metric predicted $1.2272\times10^{-6}$. The observed bend was $2.2686\times10^{-7}$. Accounting for the profile difference increases the discrepancy in inferred coupling from a factor of 4.59 to 5.41. Their final projected phase changes also differed, 5.87 versus 2.54 microradians. These phase differences depend on the readout and were excluded from calibration.

## Why dispersion matters

Two properties of the wave enter a leading ray prediction. A weak local ordinary field $\Phi$ changes the frequency by approximately $\beta\Phi^2$. The transverse curvature $D_x$ of the frequency as a function of wave number sets how much the sideways velocity changes for a given change in momentum. To leading order the predicted outward bend is $T\beta D_x$. The calibrated version multiplies this by one common factor determined from the long-wave packet. The common dispersion multiplier was 1.29049. The dispersion model predicted $2.3984\times10^{-7}$ for the short-wave packet.

There is a separate local check independent of finite-width averaging. At precisely matched group speed 0.68 the two monochromatic first-harmonic rays have $\beta D_x$ differing by **5.36402**. For the second harmonic the ratio is **3.94561**. A common geodesic law at a fixed event and velocity conflicts with those coefficients within the leading, isolated-band ray approximation. The [independent decimal calculation](rays.md) explains the assumptions and verifies the numerical result at two precisions.

## One calibration and 35 predictions

The [primary design](protocol.md) varied speed (0.58, 0.68 and 0.73), width (6.5, 9.5 and 12.5), internal harmonic (1 and 2) and wave-number branch (lower and higher). This gives 36 combinations. We calibrated once at speed 0.68, width 9.5, first harmonic and lower wave number. We required all other predictions to agree within 20%.

* The static metric met the tolerance in **6 of 35** trials. Its median absolute relative error was 288.50%, and the largest was 622.39%.
* The calibrated dispersion model met the tolerance in **35 of 35**. Its median error was 6.68%, and the largest was 11.74%.
* Without any calibration the dispersion calculation met the tolerance in **15 of 35**. Its median error was 20.99%, and the largest was 31.17%. An overall normalization still matters.

The transverse position is estimated from a circular moment because the lattice is periodic. A prespecified control weighted the field by the cosine that enters the derivative of that moment. This reduced the calibrated dispersion error to 0.72% at the median and 1.67% at worst. Even the uncalibrated dispersion calculation then passed all 35 trials, with 14.42% median and 16.23% maximum error. The metric still passed only six. This dependence on how position is measured matters for absolute accuracy.

Could the calibration packet simply have been unlucky? Across the primary set any normalization of the common metric template must miss at least one bend by **82.64%**. For the dispersion model, 24 of the 36 possible calibration choices place every other prediction within 20%. This post-hoc sensitivity analysis (`bounds.json`) leaves the original score unchanged.

## Which comparison rules out a common response?

Changing only the internal harmonic gave inferred coupling ratios between 0.963 and 1.420. All 18 such pairs admit some common coefficient within the 20% tolerance if each pair is considered separately. The fixed calibration did miss the second harmonic on the original lower-wave-number branch by 37.3%. An individual miss here is insufficient to rule out every other normalization.

Changing the wavelength branch **within the same harmonic** gave ratios from 2.356 to 9.296 after accounting for the measured vacuum profiles. All 18 pairs rule out a shared response within the tolerance. The raw deflection ratios were already 2.144 to 7.542. The largest speed difference in these pairs was 0.000176 or less, and the greatest separation along the no-drive paths was under 0.062 compared with the smallest launch width of 6.5.

## A simpler predictor from vacuum dispersion

Both $\beta$ and $D_x$ contain the same derivative of frequency with respect to the spatial eigenvalue. That factor cancels in the ratio $\beta/D_x$. The remaining factors need not be constant across bands. An independent perturbation calculation suggested their variation here was small enough to test a simpler prediction, $B\propto T D_x^2$. This uses the vacuum curvature and measured profile, the specified applied field and the same one-bend calibration. It drops the separate calculation of how the local bias perturbs the clock.

We [specified the supplemental test](curvature.md) after seeing the first speed-0.68 pair and before acquiring the 0.58 and 0.73 series. It predicted **24 of 24** of those later primary bends within 20%, with median error 6.65% and maximum 11.97%. This relationship is conditional on these bands, this background and this range of wave numbers.

Across all 44 matched configurations the independent calculation gave $\beta/D_x$ between $3.5390\times10^{-5}$ and $3.5489\times10^{-5}$, a spread below 0.28%. Mixing with the alternating spatial partner reduced the direct bias correction by roughly 0.32–0.39%. The analytical perturbation and the frozen numerical derivative agreed to within 1.1 parts per million for $\beta$ and 0.09 parts per million for $D_x$.

## What survived the controls?

We moved the source from transverse distance 12 to 18 in four settings. In four others we increased box length from 100 to 120 and lengthened the ramp. With the original calibration, dispersion predicted all eight bends within 14.58% using the primary weighting and within 9.35% using the cosine weighting. The metric met tolerance on two of the eight. The uncalibrated cosine-weighted calculation missed two of four at distance 18, so its primary accuracy did not transfer throughout the controls.

All 44 vacuum speeds matched their target within 0.000195. The minimum whole-packet projection amplitude was 55.2% of launch to the quoted precision. Across these weak-probe trials the largest transverse bend odd in source strength was below $1.02\times10^{-17}$, and the signed projected phase difference remained below $1.33\times10^{-15}$ radians. Total action varied by less than $3.11\times10^{-15}$ in relative terms. These are numerical checks on deterministic simulations, without statistical interpretation.

The main calculations follow the first variation of the lattice rule around an independently evolved background. They omit any feedback by the packet. We therefore repeated the four central cases with all five real components and nonlinear evolution on the full lattice.
The nonlinear action deflections agreed with the tangent values within 1.53 parts per million. Independently tracking the packet energy center gave bends within 3.20% of those tangent values. The nonlinear action totals varied by at most $1.39\times10^{-9}$ and the diagnostic energy by at most 0.262% in relative terms.

## What this establishes

The observed field response depends on the packet's dispersion. In the tested regime, one calibration and the vacuum dispersion give a useful predictor for how a clock bends in an externally maintained field. A universal static lapse perturbation proportional to the squared field fails this particular test. The results leave open other couplings, other averaging prescriptions, a possible low-momentum regime and other microscopic rules. The source still has to be imposed. We have no demonstration that packet energy creates a universal gravitational field.

[Primary protocol](protocol.md) · [Equations and observables](methods.md) · [Reproduction instructions](replay.md) · Full results (`results.json`) · Independent checks (`audit.json`) · Curvature model (`curvature.json`)
