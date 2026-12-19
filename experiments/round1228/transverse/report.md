# R1228 | Transverse momentum breaks common timing

[R1221](../../round1221/memory/report.md) has a precise plane-wave memory. A localized three-dimensional packet still gives exactly the same final waveform for two pulses of equal area. Its timing offset can differ from the plane prediction, even at arbitrarily weak amplitude. At transverse width 24 the first clock misses the nominal +9.01173 offset by .09061. The two clocks differ by .04201 at time 240.

## Exact mode solution

Use the isotropic continuum linearization in d+1 spatial dimensions, with d transverse to the traveling neutral background. Set u=t−x/c, v=t+x/c, c²=.95, Δ(u)=∫(ρ²−1)du from the undisturbed past. Fourier transforming the transverse coordinates gives

    4 ∂u∂v q + (m²ρ²+c²|p|²) q = 0.
    M²=m²+c²|p|²,  β=c²|p|²/M²,
    U_p=u+(1−β)Δ(u),  V=v.

Since M² dU_p/du equals the coefficient of q, the sector is a pullback of a free longitudinal field of mass M. At the original mapped center x=cδ, T=t+δ with δ=Δ(t−δ)/2, this free field is sampled at T_p=T−βδ and X_p=cβδ. No common [R1220](../../round1220/null/report.md) shift works across arbitrary p. For a single p the difference remains mass dependent. Sectors sharing |p|/m share a shift. The nominal shift is exact at p=0 and vanishes in the high transverse momentum limit. A pulse returning to unity sets constant Δ after passage, so the post-pulse solution depends on its area only. This applies to the full waveform given the same incident free packet.

Launch Gaussian displacement of longitudinal width 12 and transverse width W, velocity −im times displacement, m²=(1−cos(2πk/5))/4, k=1,2. For incident Gaussian Fourier weight exp[−(12²q²+W²|p|²)/2], average the kernel

    cos(q X_p) [cos(Ω T_p) − i (m/Ω) sin(Ω T_p)],   Ω²=M²+c²q².

Both frequency signs enter. Evaluate the same integral at δ=0 for stationary calibration. As in R1221 invert the sampled negative phase with a monotone piecewise cubic at cadence .25. Clock error is calibrated age minus T. On every pair separated by ≥32 in T compare the change of error to elapsed T in ppm. Compute heavy minus light on identical pairs before taking maxima. These tests concern incoming mapped data and the predetermined detector, without a finite-box solver or a claim about physical localization.

## Results

Quintic r=1.25. The first three error columns give signed discrepancies at time 240 or worst signed interval errors in ppm. The final column uses the largest absolute value among the two individual and differential scores over 200…256. Full intervals span endpoints from 0 through 256.

|Spatial dimensions|W|Phase errors, rad|Age errors|Full ppm, light / heavy / gap|Post ppm|
|---|---:|---|---|---|---:|
|2|12|−.0092, −.0135|−.0220, −.0200|−1007 / −796 / +234|263|
|2|24|−.0191, −.0164|−.0454, −.0244|−1198 / −549 / +655|203|
|2|48|−.0085, −.0054|−.0203, −.0080|−401 / −156 / +245|10|
|3|12|−.0181, −.0270|−.0434, −.0404|−2030 / −1595 / +469|521|
|3|24|−.0383, −.0328|−.0906, −.0486|−2385 / −1096 / +1303|404|
|3|48|−.0169, −.0108|−.0405, −.0160|−800 / −312 / +488|20|
|3|96|−.0045, −.0028|−.0107, −.0041|−206 / −79 / +127|.50|
|3|192|−.0011, −.0007|−.0027, −.0010|−52 / −20 / +32|.05|

For the 3D width 12 packet, 17 of 4753 post intervals fail 500 ppm despite passing the .05 offset criterion. At width 24 the reverse occurs. At r=.8 the 3D width 24 errors at 240 are +.06080 and +.03270, peak full errors +2531 and +1153 ppm and gap −1380 ppm. Across both quintic contrasts the first sampled width passing all intervals is 48 in 2D and 96 in 3D. Minimum relative amplitude exceeds .074 and phase steps stay positive below π. The plane control has exact phase agreement at T and below .20 ppm error from sampled calibration. All scores (`scores.csv`)

## Why intermediate width is worse

At fixed elapsed time the centered free packet has zero first spatial derivative. Expanding the shift gives a calibrated age error −δ d c²/(m²W²) to leading order in 1/W. The mean of |p|² is d/W² under the Gaussian amplitude weight. This ignores dispersion when W is small. Keeping paraxial dispersion in the positive frequency branch, Ω T_p ≈ mT + c²[q²T+|p|²(t−δ)]/(2m). The transverse Gaussian integral then gives the approximate age correction

    d/(2m) [atan(c²(t−δ)/(mW²)) − atan(c²(t+δ)/(mW²))].

It peaks in magnitude near W²=c²√(t²−δ²)/m. At t=240 the lighter clock peaks near W=23.4. At 3D widths 12 and 24 the paraxial estimates for that clock are −.04443 and −.09025. The exact quadrature includes dispersion and the reverse frequency branch without this approximation. A sufficiently wide packet suppresses timing error while spreading the clock over a larger transverse region.

## Checks

The primary integral rotates each Gaussian radial momentum by −π/8 for the forward term and uses conjugation for the reverse term. Generalized Gauss–Laguerre quadrature after squaring each radial momentum converges from 40 to 64 nodes with waveform change below 1.8×10⁻¹¹ and peak rate changes below 6×10⁻⁹ ppm. The independent real-axis integral uses 300 Gauss–Legendre nodes per nonempty radial coordinate over 0…9.5 standard deviations with direct sine and cosine evaluation. At seven laboratory times and the end of the stationary calibration the signal discrepancy is below 2.6×10⁻¹⁴. The original R1221 trajectory agrees within 10⁻¹² in position. Equal-area sine pulses at width 12 agree with the quintic after 200 within 2×10⁻¹⁴ in complex signal. Checks (`verify.csv`) · Refinement (`grid.csv`) · [Protocol](protocol.md) · [Replay](replay.sh)
