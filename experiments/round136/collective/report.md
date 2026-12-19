# Coherent waves can produce two sharp stress lines at one momentum

Two deliberately prepared scalar waves give a transverse traceless stress covariance proportional to the identity on its two polarizations at κ=π/10. The signal persists at fixed pump density in the infinite-volume free theory. Three checks distinguish it from a new massless tensor. Its dispersion leaves the neutral wave branch when κ changes. The preferred directions are measurable. The resonant causal response has the sign of a folded negative-frequency scalar. A fixed finite distribution of free pumps cannot reproduce the tensor line on an interval of axial momenta.

This test changes the state assumption in [R133](../../round133/polar/report.md). It introduces no tensor field and retains the weak affine vacuum transfer. The two coherent waves are prescribed when calculating the linear response. A check below quantifies the backreaction omitted by this approximation.

## Why a coherent wave matters

Take the transverse stress components proportional to Tₓₓ−Tᵧᵧ and 2Tₓᵧ at external momentum k along z. Under rotation by π/2 about z both reverse sign. An invariant scalar background cannot convert a single axial scalar perturbation, which is unchanged, into either channel. A transverse plane wave at P provides the missing orientation and momentum. The linearized observable then contains the product of its amplitude A with a scalar perturbation at k±P. At a fixed k one channel has a rank-one covariance for a single nondegenerate contributing scalar mode. Two independent modes can give rank two.

For per-site Fourier coefficients the variance of an ordinary free probe mode scales as 1/volume. The conventional intensive stress spectrum multiplies the variance by volume. A coherent plane wave of fixed site amplitude therefore contributes a line of order |A|². Holding total pump norm fixed makes this weight fall as 1/volume. Cross terms of the two prescribed waves alone can also make deterministic Fourier lines. We subtract the prescribed background and calculate the linear response of the stress.

In the relativistic continuum an equal-mass scalar pair cannot create or exchange a nonzero lightlike momentum unless both are massless and collinear. This follows from the sum and difference of two future-directed on-shell four-vectors. Collinearity makes the transverse derivative vertex zero. Unequal-mass transitions may cross the cone at isolated momenta. A periodic microscopic time evolution allows additional crossings by folding frequencies.

## An engineered false positive

Use the neutral graph at ε=1 with K=.20890894205, fifth weight one, and h=.2. The spatial symbol is λ(P)=Σᵢ f(Pᵢ), where

    f(x)=4K sin²(x/2)+4sin²(5x/2),
    j(x)=f′(x)/2=K sin x+5sin(5x).

Let α(P) be the positive four-tick phase of R133. With η=1.00352172… and x=1+η−.04λ, y=1+1/η−.04λ,

    cos α=1+[(xy)²−(x+y)²]/2.

We use the R133 transverse probe v(P)=(j(Pₓ)²−j(Pᵧ)², 2j(Pₓ)j(Pᵧ)). This diagnostic does not assume a unique conserved stress for the interacting model. A real pump has components A U_P(n) exp(iP·x) and its conjugate, with U_P(0)=1 and U_P(n+4)=exp(−iα(P))U_P(n).

[pump.py](pump.py) first sets P_z=π and solves a scalar equation for the common transverse stiffness. At k₀=(0,0,π/10) impose

    α(P)+α(k₀+P)+α(k₀)=2π.

One realization has Pᵧ=π, the other Pₓ=Pᵧ. We choose the second amplitude to equalize the magnitudes of A v. The resulting tuned inputs (`tuned.json`) are

    P₊=(.24551910249,π,π),       A₊=.001,
    P×=(.42475544056,.42475544056,π),   A×=.00060100151.

The plus and cross vertex magnitudes are 22.64988 and 37.68690. Their independent partners Q=k₀+P have the same phase 2.43622124. The pump phase is 2.70595332 and the target phase is 1.14101074. The folded error is below 3×10⁻¹⁵. The sideband at positive target frequency uses the conjugate scalar solution at Q, with momentum k₀+P and temporal phase +α(Q). The opposite pump component supplies momentum −P.

Use a regular probe variance 1/(2s_Q) per volume, with s_Q=−Im[U_Q(0)*U_Q(1)]/h>0 and star denoting complex conjugation. At every fourth tick each contributing line has weight

    W=(2A|v|)²/(2s_Q)=.0003557225844.

The factor two comes from differentiating a quadratic observable. The off-diagonal covariance vanishes for independent probe amplitudes. Equality of the two weights is deliberately tuned. For example a 10% amplitude change in one pump changes only its corresponding weight by 21%.

## Four falsification checks

**Momentum continuation.** The target phase slope at κ₀ is 2.87967043. The folded sideband slope is 1.41651514. Halving the derivative step changed these estimates by less than 4×10⁻¹². At .9κ₀ and 1.1κ₀, keeping both pumps fixed, the phase errors (`continuation.txt`) are +.049856 and −.042234. Toward zero momentum the folded line stays gapped, while the beat branch has zero initial slope because P_z=π. Neither is the acoustic branch.

**Direction.** With the same two pumps, the nearest crossing errors (`directions.txt`) at the same momentum magnitude along x exceed .109 radians per four ticks for both. Along y only the first pump is resonant. Even averaging the covariance over the 48 signed permutations of the cubic axes leaves twice as much plus weight as cross weight (`cubic.txt`). This is an ensemble average over rotated copies. It does not assume that all these waves can be added without interference.

**Volume.** The periodic-grid check (`volume.txt`) rounded each wave vector independently to the nearest allowed Fourier mode, with L from 40 to 5120. These are exact spectral evaluations of the selected modes, not evolutions of L³ sites. The rounded momenta approach the tuned pair, with line weights .00035553 and .00035640 at L=5120. A window of half-width 2π/L includes both lines at L=2560 and 5120 but intermittently misses one or both on smaller tori. A window of half-width 1/L² misses them on every tested finite torus. This is a consequence of the rounding error and the order of limits. With the L=40 total pump norm held fixed, the weights at L=5120 are each about 1.70×10⁻¹⁰.

**Full temporal response.** Write U_P(n)=exp(−iα(P)n/4)g_P(n), with period-four g. The subharmonic selected at the target in the full tick sequence has coefficient

    c₁=¼ Σ_{n=0}³ g_P(n)g_Q(n) exp(−iπn/2).

Its squared magnitude is .000175129. The zero harmonic has squared magnitude 1.02130. Sampling only every fourth tick greatly overstates the full-tick mixing at the desired frequency.

A reciprocal test couples an infinitesimal external drive exp(−iα(k₀)n/4) to the measured stress. For the partner Q the scalar recurrence receives the drive multiplied by 2Av U_P(n), and the readout multiplies the induced displacement by 2Av U_P(n)*. We also include the opposite pump component. For unit scalar forcing the causal kernel after tick m is

    [U_Q(n)* U_Q(m) − U_Q(n) U_Q(m)*] / (2i s_Q)

times h in the forced recurrence. At positive bare resonance it selects the second term and produces a positive imaginary secular coefficient. At this folded crossing it selects the first term. Demodulating at the drive and dividing the imaginary slope by h predicts **−W|c₁|²=−6.22973018×10⁻⁸**. The sign distinguishes the two responses in the same convention. A negative signed response of an externally prepared background is not evidence for a fundamental negative-energy field.

[response.py](response.py) directly iterates the real-coefficient scalar recurrence using a complex probe for both quadratures. We estimate the slope from the difference of demodulated averages on the second and first halves. The 262144-tick check (`response.txt`) gave −6.22975704×10⁻⁸ in both channels. Moving κ by ±10% and driving on the corresponding target leaves a magnitude below 1.3×10⁻¹³. A direct bare scalar drive gave +.35536896423 against +.35536896426 including its periodic zero-harmonic overlap. The calculation measures a response coefficient of the fixed-background linear equations.

## Why a fixed family of free pumps cannot follow the cone

The R133 polynomial test can be used with the external momentum as the variable. For a fixed nonzero pump phase α_P, let A(κ)=cos α(k), B(κ)=cos α(k±P). Each is a trigonometric polynomial of degree 20 in κ. Any sum or difference crossing with any temporal alias must satisfy

    A²+B²−2cos(α_P)AB−sin²(α_P)=0.

Both highest harmonics, of orders 20 and 16, are nonzero at positive short and fifth weights. As in [R133](../../round133/polar/report.md), vanishing of the resulting coefficients of orders 40 and 36 would require cos α_P=cos(20P_z) and sin(20P_z)sin(2P_z)=0. Together these force α_P=0 or π. The upper case is outside the stable graph band. The zero mode is the uniform scalar and its transverse derivative vertex vanishes. The same reasoning allows different constant transverse gaps. Every remaining fixed pump and partner band therefore crosses the target at most 80 times in one axial Brillouin period.

For a fixed finite positive pump spectral measure with regular independent probe modes, integrate the indicator of exact resonance over κ and the pump distribution. For each pump the κ section has measure zero. Interchanging integrations gives zero resonant weight for almost every κ. With a well-defined positive covariance this excludes a line of nonzero weight throughout an open interval, even for a singular pump distribution. The reasoning concerns linear fluctuations about a fixed free state. Retuning the state at each measurement, imposing correlations of the probes, or allowing a nonlinear collective dispersion changes the problem.

## The prepared waves have a finite regime of validity

The leading omitted mean source can be computed from [R119](../../round119/affinestability/report.md) with b′(0)=1. Write eₙ for the positive temporal zero mode of mean one, T=I−L/C, C=12(1+K), γ=.001. Spatial averaging removes the cross terms of the two distinct pump momenta. To quadratic order the source averaged against e is

    J=2γ Σ_P |A_P|² λ(P) [1−λ(P)/C]² ⟨eₙ |U_P(n)|²⟩.

The backreaction estimate (`backreaction.txt`) gives J=1.76338×10⁻⁹ and peak initial wave bound .003243. For the unregulated R119 rule the projected mean grows initially as

    ½ h² J ⟨1/(eₙ eₙ₊₁)⟩ n².

This expression reaches .01 around 16839 ticks. Extrapolating it over the entire response test gives 2.42, outside the affine tube and well outside the perturbative approximation. The long forced test cannot be interpreted as an unforced orbit of that amplitude. Reducing the pump amplitudes by 100 lowers the leading mean estimate over the same time to .000242, and also lowers every signal weight by 10000. In the sextic extension the frozen-source balance scale [J/⟨e⁶⟩]^(1/5) is .01775 at the original amplitudes. It is only a balance estimate. Resonance detuning, backreaction on the pumps and nonlinear stability would need a coupled calculation.

Run `sh replay.sh` here with Python 3. The [initial protocol](protocol.md) and [backreaction follow-up](backreaction.md) distinguish the designed test from the later consistency check.
