# The slowing pulse transfers axial momentum to the counter mean

## Motivation

In [round 97](../../round97/translation/report.md), a strong packet slowed while its observed phase per site fell from .160 to .119. A freely spreading weak packet kept nearly the same velocity. To distinguish loss of a localized signal from redistribution between counter modes we returned to the undamped, strictly periodic rule. Each run spans T=1446.4 on 500×500×1000 spatial positions with five counter values. The amplitude is .2, 70 or 80. The [protocol](protocol.md) specifies the classifications and independent checks.

## A balance with a known source

Let uₙ denote the complete real field at tick n and Dⱼ the skew centered axial difference with offsets ±j, divided by 2j in site units. We use j=1 and 5. Write the update as

    uₙ₊₁ = 2uₙ − uₙ₋₁ + h²[Luₙ + F(uₙ)].

The real symmetric spatial operator L commutes with Dⱼ. With the spatial inner product including cell volume .008 and all counters, define

    Pₙ = ⟨uₙ, Dⱼuₙ₋₁⟩ / h.

Substituting the update, the terms with uₙ and Luₙ vanish by skew symmetry, and the previous-slice term returns Pₙ. Thus

    Pₙ₊₁ − Pₙ = h ⟨F(uₙ), Dⱼuₙ⟩.

The right side vanishes for a spatially uniform linear coefficient. The actual nonlinear force permits signed drift. The momentum diagnostic depends on the chosen finite difference. It is not an exact Noether charge. Independent one-step calculations on random two-slice data verify the identity to below 10⁻¹⁸ of summed absolute momentum for both offsets. The two matched center trajectories agree with the earlier reference centers within 3 × 10⁻¹⁴ and the projected actions agree to relative 6 × 10⁻¹⁵.

Projecting the five real values onto their mean and first and second Fourier pairs decomposes P into three orthogonal contributions. Within a moving cylinder use the time-antisymmetric local expression from the protocol. For an upper plane wave the ratio of first-harmonic momentum to its action is sin(jq)/j after using the same Fourier normalization. The measured ratio gives a separate estimate of the local phase gradient, subject to spectral broadening.

## Where the central first harmonic loses momentum

The weak pulse loses nearly all its central first-harmonic momentum to the exterior first harmonic. That exterior gain accounts for over 99.9999% of the loss for both j values. Whole-volume momentum changes by less than 10⁻⁷ of launch and the final q estimates are .16024 and .16006.

At amplitude 70, for j=1 the first harmonic in the core falls from 9.837 million to 6.150 million model momentum units. Dividing each change by that loss gives the following signed contributions.

* The counter mean gains 66.24%.
* The second harmonic gains 2.79%.
* The first harmonic in the exterior gains 30.92%.
* The whole-volume nonlinear decrease accounts for the remaining 0.05%.

The whole-volume j=1 diagnostic falls by only 0.018% of its own initial value. At j=5 the same partition gives 75.04%, 2.07%, 32.00% and −9.11%. The negative final term reflects a 3.07% whole-volume increase for this alternative difference. Despite the difference in drift, both estimates assign the largest increase to the counter mean. The final phase estimates are .11942 and .11907, consistent with the independent gradient estimate for the damped run.

At amplitude 80 the counter mean accounts for 72.38% and 80.97% of the core loss in the two diagnostics. The inferred final gradients decrease further to .10903 and .10868. This confirms that the dominant measured contribution at both strong amplitudes differs from ordinary weak spreading.

## Interpretation and limits

The mean is invisible to a detector that uses only differences among the five counter values. A signal can therefore look well localized to that detector even while a substantial share of this momentum diagnostic enters the common component. The sum rule locates the change in Fourier space. It does not establish a microscopic radiation mechanism or the spatial location of the mean. [Round 103](../../round103/periodic/neutral.md) separately measures the part inside the same moving cylinder.

Run sh replay.sh with Python 3 and shasum. The script checks archived GPU observations, the matched periodic references from round 96, and the independent random-array identity. The included launcher uses cloudml GPU 0 and skips existing outputs.
