# An undamped pulse weakens as its internal modes change

## Main comparison

[Round 99](../../round99/long/report.md) showed late depletion of a concentrated wave under exterior damping. Here we run to the same T=2892.8 with no damping, taper or external drive. The initial width is 9.5 and the upper-carrier axial phase increment is .16 per site. The box has 500×500×1000 positions with five real counter values at each site. All boundaries remain periodic. This tests whether the artificial layer is necessary for delayed conversion. It leaves sensitivity to the domain size open.

For the amplitude-70 launch, the moving cylinder of radius and axial half-length 19 contains 81.66% of initial projected first-harmonic action at T=1446.4 and 72.40% at T=2169.6. By T=2892.8 it contains only **39.72%**. The central first-harmonic amplitude at the end is 54.47% of launch. The corresponding damped trial ends with 33.45% of action in the cylinder. The .06273 difference exceeds the prespecified .05 sensitivity threshold. Both trials exhibit substantial late losses.

## Transport and mode exchange are different

For the two complex counter harmonics Zⱼ=(2/5)Σₖ uₖ exp(−2πijk/5) the same [exact balance](../../round96/core/methods.md) applies separately. Inside the moving aperture K,

    Jⱼ(K,n) = Σₓ∈K Im[conj(Zⱼ,ₙ) Zⱼ,ₙ₋₁] · .008 / h.
    Sⱼ(K,n) = −h Σₓ∈K Im[conj(Zⱼ,ₙ) Fⱼ,ₙ] · .008.

Here Fⱼ is the same Fourier projection of the pointwise nonlinear force at the current tick. In units of initial whole-volume J₁, the final-quarter decrease in enclosed J₁ is .32673. Integrated nonlinear loss accounts for .28081, or **85.94%**. Net outward transport accounts for .04592. In contrast, the enclosed J₂ increases by .08011, with .07691 arising from the nonlinear source and .00320 from net inward transport. The two projected actions need not sum to a constant.

The independent density measurement separates the scalar contrast into M₁+M₂=(5/2)(|Z₁|²+|Z₂|²). Whole-volume M₂ grows from .00587 of initial total contrast at the midpoint to .02140 three quarters through the run and .13938 at the end. The moving core contains 88.71% of the final M₂. This indicates a second mode concentrated near the depleted first mode, even as most of the original first-harmonic core action disappears.

![Counter contrast and momentum of the three counter components](momentum.svg)

## Translation and the component invisible to contrast

The [one-site momentum diagnostic](../../round101/momentum/report.md) is computed on the real field in the same observations. The common component of the five counter values carries 45.07% of initial axial momentum by the end. Of this signed contribution, only 1.83% lies in the measured cylinder. The first Fourier pair carries 42.01% of initial momentum and the second 12.83%. Whole-volume momentum decreases by .085% over the run. The spatial split uses the checkerboard-subtracted, time-antisymmetrized density. Signed cancellations and the spatial convention matter. This measurement cannot by itself identify a persistent wake or an outgoing radiation mechanism.

The axial phase gradient of the first harmonic falls to .08617 at the end. The initial linear velocity prediction was −.21112. Updating the prediction with the evolving local gradient gives −.12848 in the final quarter. The measured velocities are −.14135 from the total contrast centroid and −.14005 from the first-harmonic centroid alone. Changes in centroid weighting explain only a small part of the residual. The end centroids of the first and second harmonic are respectively +.86 and −2.74 spatial units from the combined center. The full transverse and axial RMS widths of the contrast are 2.01 and 4.30 times the initial widths. Only part of the disturbance is confined.

## What the nonlinear balance does not explain

The [secondary diagnostic](channels.md) uses the integers of the counter symmetry. Under a counter translation the two phases advance by 2π/5 and 4π/5. Hence a term in the local real potential with phase lφ₁+mφ₂ must satisfy l+2m=0 modulo 5. Its phase derivatives generate projected sources in the signed ratio m/l if that term is the sole contribution. The lowest phase-dependent potential degrees permit ratios −1/2, 2, 1/3 and −3. The measured integrated source ratio is −.274. None of these four single-term approximations passes the joint source and axial phase test. The comparison is exploratory and the logarithmic nonlinearity does not terminate at these degrees. The calculation illustrates how arithmetic restricts a proposed coupling while allowing several distinct processes.

## Checks and replay

For the weak launch the maximum second-harmonic contrast is below 3.15 × 10⁻⁸ of the initial total, and whole-volume first-harmonic action drifts by less than 6.28 × 10⁻⁸. The final core holds 7.51% of the original action. The matched periodic observations through T=1446.4 agree exactly in normalized enclosed action and central amplitude at both strengths. The added momentum sensor agrees with the earlier independent reduction to within 1.4 × 10⁻¹⁵ of launch momentum. These observations support the [prespecified test](protocol.md) of delayed conversion in the undamped dynamics.

Run sh replay.sh with Python 3 and shasum. The script verifies the baseline, added [harmonic](modes.md) and [mean](neutral.md) measurements, archived data and reduced outputs. The acquisition versions before the additional passive detectors are stored in base and original. The active launcher uses neutral.sha256. The matched periodic and damped controls are read from rounds 96, 99 and 101.
