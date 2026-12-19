# Can repeated noisy pulses recover the word distance?

**Result.** Under independent Gaussian readout noise, a repeat budget selected for ≥99% exact timing at radii 1–8 recovers only **39.31%** of first-arrival ticks at radii 9–12. A 1% correlation between repeats can prevent recovery altogether on the most difficult probes. These are model probabilities, not physical measurements.

## Independent signal and distance calculations

Use the free class-two group on X,Y with Z = XYX⁻¹Y⁻¹ central. Launch a unit point impulse at the identity with u(−1) = 0 and u(0) = δₑ. At each tick use

    u(t+1,g) = u(t,g) − u(t−1,g) + (1/4) Σ_s u(t,gs),

where s runs over X, X⁻¹, Y, Y⁻¹. The algorithm propagates integer 4ᵗu(t) on the whole finite support through tick 16. At a site of word radius r, signals vanish before r. At r the amplitude is 4⁻ʳ times the number of shortest paths, since only outward moves can reach the front in r ticks. On an axis Xʳ there is exactly one such path. Code checks these support and amplitude bounds at all 8,871 sites through radius 12 by comparing a matrix-coordinate breadth-first search to the separate wave computation in normal coordinates XˣYʸZʷ. The upper-right matrix entry is w+xy.

## Detector, split and estimator

An experiment repeats the same impulse N times after resetting the field. Measurements are synchronous with known zero offsets, clock, scale and emission time. Noise at one site and tick has the form

    ε_j = σ [√ρ C + √(1−ρ) E_j],    σ = 2⁻¹².

Here C and E_j are independent standard Gaussian variables redrawn across sites and ticks. C is shared by all N repeats at that site and tick. The pooled waveform has standard deviation s = σ√(ρ+(1−ρ)/N). Arrival is the first pooled sample ≥ 5.5s, tested one-sided because the true leading coefficient is positive. Absence of a detection by tick 16 is right censoring. This is a localization problem. Detecting the pulse later still fails the timing test.

For a correctly calibrated threshold the union bound on *any* false trigger among all null site-ticks in a fixed held-out run is at most 7,078 × 17 × Q(5.5) < 0.002285, where Q is the upper standard normal tail. This bound is per run, not simultaneous over all model comparisons. A deliberately misspecified control uses threshold 5.5σ/√N despite ρ = .01.

For each site and each tick t, the probability of a threshold crossing is pₜ = Q((threshold−uₜ)/s). With independent tick noise, the first-hit probability at t is pₜ times the product of (1−pⱼ) over j < t. The code sums these probabilities in binary64 and averages uniformly over sites. In particular, for the calibrated rule the probability of exact recovery is

    (1−Q(5.5))ʳ Q(5.5−uᵣ/s).

The calibration set contains 1,792 non-source sites of radii 1–8. Select the first N in the displayed grid with expected exact accuracy ≥99% under independence. The 7,078 more distant sites do not enter the selection. These are spatial extrapolation tests from one stipulated dynamics. No hardware measurements or prospective preregistration are claimed.

## Results

| Pooled pulses N | Calibration exact, independent | Held-out exact, independent | Held-out exact, ρ=.01 calibrated | Held-out early, ρ=.01 ignored |
|---:|---:|---:|---:|---:|
|1|12.32%|<0.001%|<0.001%|<0.001%|
|64|44.87%|<0.001%|<0.001%|0.009%|
|4,096|88.50%|6.235%|0.0024%|90.62%|
|262,144|>99.999%|39.312%|0.0026%|99.84%|
|67,108,864|>99.999%|89.829%|0.0026%|99.92%|
|4,294,967,296|>99.999%|>99.999%|0.0026%|99.93%|

At the selected 262,144 repeats, 60.69% of held-out sites trigger late under independence. For correctly accounted repeat correlation, 92.78% trigger late and 7.22% remain censored. If correlation is ignored, early triggers dominate. A parallel check uses one independent draw of the Gaussian pooled sample per site and tick with seed 781224. Across 18 scenarios, the largest absolute deviation in exact accuracy from the analytic result is 0.163 percentage points or less. Large N is handled by the exact distribution of the average, with no claim to have physically emitted or individually simulated billions of pulses.

## Resource requirement and falsification

For r ≤ 12, requiring uᵣ/s ≥ 5.5 + 2.33 suffices for ≥99% recovery **per site** because (1−Q(5.5))¹²(1−Q(2.33)) > .99. Under independence this gives N ≥ ceil((7.83σ4ʳ)²), or 15,696 pulses at radius 8 and 1,028,592,659 at radius 12. The worst-axis leading amplitude forces a 16-fold cost per added step at fixed leading-edge signal-to-noise ratio. This is specific to this readout and pulse, not an information-theoretic bound on all estimators. The population-average calibration criterion also differs from this worst-site sufficient criterion.

At ρ=.01, s ≥ σ/10 for every N. At X¹² the leading-edge signal-to-noise ratio is bounded above by 10/4096. Thus even infinite pooling cannot make this detector reliably identify the leading edge there. Failure of measured travel times to equal the word metric need not indicate an extra channel or a changed group law. Conversely, observing the predicted timing does not uniquely determine unobserved paths. A physical test should include source-off synchronized blanks and repeated blocks to estimate the noise floor and correlations, then freeze the threshold and repeat budget before probing more distant sites. A shifted onset with reliable off-source calibration could motivate separate tests of alternative propagation laws, clock errors or hidden paths. This experiment leaves waveform fitting, source jitter and spatiotemporally correlated electronics untested.

Run `python3 run.py` in this directory with Python 3.9+ and the standard library. Full precision results and check samples are in `results.json`.
