# R666 • Does weakening the core close the unstable channel?

**Every sampled frequency from .407 to .414 has a growing radial mode.** Following the R641 even j=2 pole gives a decrease in its growth rate by a factor of about 42,000. The power leaves mainly through j=−1. A second mode overtakes it at .414. Neither the absence of visible decay over a short exposure nor the smallness of the unperturbed carrier flux implies linear stability.

## Why the channel stays open

Write m=.41562694 for the light fundamental mass, b=.81765014 for the relevant heavier j=2 mass, and δ=m−ω. The perturbation convention is exp[(γ+iΩ−ijω)t] for each signed j, as in [R641](../../round641/native/report.md). The bound harmonic has frequency magnitude 2ω−Ω. Define its defect ratio λ=(b−2ω+Ω)/δ. The opposite j=−1 channel has frequency magnitude ω+Ω. Its detuning above the light mass obeys

    ω+Ω−m = 2m−b+(λ−3)δ.

Thus the continuum threshold approaches a positive detuning .013604 as binding vanishes, provided λ remains finite. The outgoing wave has negative signed action and positive energy flux. It drives growth for positive integrated action of the bound mode. Other channels can provide competing damping. Kinematic access alone does not guarantee a nonzero rate.

A parameter-free limit follows from the weak radial mean field. Write x=r√(2mδ), and let U=m(1−⟨X⟩)/δ, where ⟨X⟩ is the internal mean. At leading order the carrier and the monopole obey the scaled Schrödinger–Poisson equations below, normalizing the carrier envelope F to absorb its constant source coefficient.

    −ΔF + (1−U)F = 0
    −ΔU = F²

At this order the background multiplies the mass b by the same mean field. Projecting on that band and dividing the radial equation by 2mδ gives

    [−Δ−(b/m)² U] χ = −(b/m) λ χ.

This uses the limit δ→0 at fixed nonzero channel separations. Off-resonant harmonics and orientation splitting enter beyond this leading binding equation. The decaying positive solution with a 1/x tail in U has F(0)=1.02149 and U(0)=1.93832. The radial spectrum (`weaklimit.txt`) recovers λ=1.00000045 for b=m and gives λ=2.73119 for b=.81765014. A secondary band b=.67249851 gives λ=2.08807. The limiting prediction addresses the bound frequency. The emitted power still needs the full channel couplings.

## Numerical continuation

Solve the original N4 mixed harmonic equations by Newton iteration at fixed ω using R486 profiles rescaled by δ as starting data. Use h=1 R500, a fourth-order radial bulk stencil, continuous time and a local outgoing or decaying exterior. The carrier phase is pinned as in R486. The table reports the power of this carrier separately. For modes use the R641 outgoing pencil with continuum time. The near-center internal overlap with the .407 pole identifies the branch when nearby roots exchange order in the search. All eight entries have overlap above .998. Each has at least 99.8% of the outward perturbative power in j=−1.

|ω|Ω|λ|Pole γ|Unperturbed carrier power|
|---|---:|---:|---:|---:|
|.407|.02134745|2.89762|2.5653×10⁻⁷|7.85×10⁻¹⁷|
|.408|.02036390|2.88635|1.5390×10⁻⁷|1.13×10⁻¹⁸|
|.409|.01939400|2.87375|8.2247×10⁻⁸|1.33×10⁻⁸|
|.410|.01844048|2.85957|3.5847×10⁻⁸|3.55×10⁻⁹|
|.411|.01750678|2.84355|1.2260×10⁻⁸|6.33×10⁻¹⁰|
|.412|.01659710|2.82531|2.8217×10⁻⁹|5.80×10⁻¹¹|
|.413|.01571682|2.80439|3.1011×10⁻¹⁰|1.57×10⁻¹²|
|.414|.01487299|2.78015|6.0623×10⁻¹²|2.13×10⁻¹⁵|

These quantities have different dimensions. The pole amplitude grows as exp(γt) from a preparation-dependent initial projection, whereas carrier power starts even in the absence of a seeded perturbation. At .409 the 2ω channel has opened above b, and the carrier can change appreciably before one e-fold of the weak pole. A stationary approximation then needs updating. The localized phase pin balances outgoing power during the stationary solve, so these backgrounds are approximate radiating states. The fourth-order bulk uses an approximate exterior at the carrier boundary and the near-threshold Coulomb tail introduces extra uncertainty.

### Endpoint and other channels

The full scan (`summary.txt`) includes a separate inversion-even pole with near-center overlap .0502 with the original reference at .414. Its estimated growth overtakes the continued mode between .413 and .414. Relative power in j=0 rises quickly. This is the uniform massless channel because the frequency is below all nonzero neutral thresholds. Its wavelength at Ω=.014 is about 449, much longer than the wavelength of the outgoing light j=−1 wave. The flux estimates (`rows.txt`) give the following trend.

|ω|Continued λ|Continued γ|Continued j=0 power share|Neighbor γ|Neighbor j=0 power share|
|---|---:|---:|---:|---:|---:|
|.413|2.80439|3.10×10⁻¹⁰|.0069%|8.14×10⁻¹¹|3.75%|
|.414|2.78015|6.06×10⁻¹²|.128%|1.23×10⁻¹¹|33.28%|
|.415|2.75171|2.08×10⁻¹⁴|92.17%|8.41×10⁻¹³|99.97%|
|.4154|2.73890|1.03×10⁻¹⁵|≈100%|3.79×10⁻¹⁴|≈100%|

At .4154 the scaled monopole (`tail.txt`) gives U(0)≈1.93837 and xU≈3.50856 at the outer edge, close to the leading mean-field solution. The continued defect ratio differs by .28% from the predicted limit. The odd partner (`odd.txt`) on this family falls from 1.13×10⁻⁷ at .407 to 2.97×10⁻¹² at .414. Inversion symmetry forbids that mode from radiating into a uniform neutral eigenvector. The secondary b=.672499 pole emits mainly in j=0 and falls from 1.03×10⁻⁷ to 2.33×10⁻¹⁴ over the same interval. At .411 the first guess selects a different root, while a neighboring seed in extend.py restores the large-overlap branch. The initial fixed-ratio scan, its misses, and the exploratory 1.56 scan remain archived.

### Checks and scope

At .407, .409, .412 and .414, increasing R from 500 to 800, halving h, or increasing perturbation harmonics from 4 to 5 changes the continued rate by less than .02%. These harmonic checks keep the background at N4. At .414 the competing pole is equally robust to these changes. The .415 and .4154 calculations use R1000 and R1200 respectively with checks at R1500 and N5 for the continued pole. There the real part of the eigenvalue approaches numerical resolution. Estimate the rate from the signed flux divided by minus twice the integrated signed action at .7R. For .4154 this gives 1.026×10⁻¹⁵ on the three tested configurations, with the raw real part varying about 1%. The discarded carrier harmonics and long-time drift of the assumed static background have no rigorous error bound at these tiny rates.

The evidence rejects a radial stability window on the sampled grid for the approximate equations. Isolated cancellations, additional poles or a different class of cores remain possible. The ratio limit is an asymptotic argument for an available channel. Absolute rates depend strongly on the overlap and radial form factor. No direct time-domain measurement at .4154 is implied.

Use `bash replay.sh` here for the stored-data summaries and weak-limit solve. Use STATIC=1 to regenerate the cores and poles. Solver variants depend on the R486 and R641 source versions in this checkout. The N5 perturbation required treating absent harmonics of the N4 background as zero. harmonic.py repeats this check and the corrected solver now handles it directly.

**Follow-up.** [R671](../../round671/selection/report.md) derives the internal selection rule and finds a third even pole with larger growth than the two tracked here at .414, .415 and .4154. Its prediction and direct calculation use the same background family. The tables here retain the original two branch identities.
