# Can the arithmetic phase survive while all magnetic anisotropy disappears?

For a single non-neutral harmonic of the six-edge scalar wave, a rectangle of bounded area in wavelength units cannot retain finite phase contrast if propagation becomes isotropic at that scale. Larger loops, different probes and direct access to the residue can separate these observations. There is another restriction on counting modes. The limit that suppresses anisotropy for an accessible non-neutral harmonic gives spectral dimension five when all harmonics are included. A projected observer may instead see three.

## Two dimensionless measurements

The graph has physical spacing h, three unbounded base coordinates X,Y,W and a central residue modulo p. Y adds the X-index to the residue. Take a marked residue harmonic k with $0<|k|\le p/2$; the neutral case k = 0 has no phase. Let ℓ denote a resolved length with $h/\ell\to0$. The spectral filter uses $t=\ell^2$, probing wavenumbers of order $1/\ell$. Define
$$
B=\frac{2\pi k}{p h^2},\qquad \xi=|B|\ell^2,\qquad x=\xi/|k|.
$$
On an XY rectangle of integer sides a and b, the exact relative phase is $2\pi kab/p=B A$ with signed area $A=ab h^2$. XW rectangles of the same area have zero phase. This itself distinguishes the two planes whenever the phase survives. The distance between their complex unit signals satisfies
$$
C=2|\sin(BA/2)|\le\min(2,\xi |A|/\ell^2).
$$
Thus $C\ge\delta>0$ with $|A|\le M\ell^2$ implies $\xi\ge\delta/M$. This is exact, including cases where the phase winds by multiple turns. Large ξ alone does not guarantee detection because a particular loop can lie on a phase zero.

## An independent directional test

Let H be the positive graph Laplacian divided by $h^2$, giving $\phi_{tt}=-H\phi$. Use the magnitude of the kernel of $e^{-tH}$ from the origin at displacement $2\ell$ along X divided by the one along W, in the same harmonic. This is a spectral correlation built from the wave operator. It does not require that real-time waves obey a heat equation. For finite ξ in the continuum limit,
$$
R(\xi)=\exp(1-\xi\coth\xi).
$$
To see this, choose symmetric gauge on the plane. The point-source planar heat equation on a radial Gaussian reduces to $\partial_t K=(\partial_r^2+r^{-1}\partial_r-B^2 r^2/4)K$. Direct substitution and normalization at short time give
$$
K(r,t)=\frac{|B|}{4\pi\sinh(|B|t)}
\exp\!\left[-\frac{|B| r^2}{4}\coth(|B|t)\right].
$$
W contributes a free one-dimensional Gaussian. Gauge changes only multiply the kernel by phases. Evaluating the two displacements cancels the prefactors. Since $\xi\coth\xi$ increases strictly from one, the directional ratio tends to one only as ξ tends to zero. At small ξ the deficit is $\xi^2/3+O(\xi^4)$. The phase responds linearly before this particular directional test responds appreciably. For example ξ = π/60 gives phase contrast 0.05235 on a unit-scaled loop and a ratio of 0.999087.

Combining the tests, the limiting directional ratio for a finite-ξ subsequence with $C\ge\delta$ is at most $R(\delta/M)<1$. The assertion rules out **complete** isotropy for a scalar magnetic probe at the same scale. The leading short-wavelength propagation speed alone can still be isotropic. A prepared current or an internal-state filter could hide some directionality.

The large-ξ case needs a separate argument. The lattice spectrum in that sector has
$$
\frac{s}{(1+s)h^2}\le\omega_{\min}^2\le |B|,\qquad s=2|\sin(\pi k/p)|.
$$
The lower bound follows by writing the XY commutator as a commutator of differences and bounding its expectation by the energy. With normalized f of dimensionless energy E, $s|\langle f,YXf\rangle|\le E$ and the overlap's real part is at least $1-E$. The upper bound uses a Gaussian in X with width set by the cell phase, as derived in round11/scaling. The lower bound is at least $2|B|/(3\pi)$. Consequently if ξ diverges, no modes in this sector remain at bounded $\omega\ell$. A vanishing filtered signal in every direction cannot be used to claim isotropic propagation. The continuum large-ξ extrapolations in the JSON describe the continuum formula, without assuming uniform relative accuracy for exponentially small lattice signals.

## Counting all modes versus preparing one

The spatial heat trace per physical base volume in the continuum is
$$
Z(t)=(4\pi t)^{-3/2} F(x),\qquad F(x)=1+2\sum_{r=1}^\infty \frac{rx}{\sinh(rx)}.
$$
The neutral fraction is $1/F(x)$. At each fixed geometry the local spectral exponent is $3-2xF'(x)/F(x)$, strictly greater than three for finite positive x. At large x only the neutral sector remains at this resolution. At small x, $F(x)\sim\pi^2/(2x)$ by summing the Riemann integral of $y/\sinh y$. Thus doubling the heat time at the same geometry gives limiting spectral exponents three and five respectively. Taking the exponent within each geometry avoids comparing raw counts per graph vertex as the vertex density changes.

For a joint lattice limit these fixed-band continuum expressions can be controlled as follows. At a rescaled time of order one, each harmonic with $|r|x$ bounded approaches the continuum magnetic kernel as $h/\ell$ tends to zero. One justification uses the unweighted random walk in the XY plane, conditioned to its endpoint. The magnetic phase is the exponential of its signed lattice area. Alternatively, Fourier transforming Y reduces the problem to a one-dimensional oscillator difference operator with potential $2(1-\cos(b+2\pi rj/p))$. In units of ℓ, each well converges to the oscillator at frequency $|r|x$. The well separation diverges and the quadratic lower bound between adjacent maxima confines states, as in round14/dimension. For the trace away from zero scaled field, band convergence holds along any sequence with $|r|x$ tending to a fixed positive value, since this argument uses only the cell phase and spacing in ℓ units. For the small-x Riemann sum, a small interval next to zero can be bounded separately. The contribution above a large scaled field is bounded uniformly. In detail, the spectral lower bound at half the heat time and domination of the remaining diagonal heat kernel by the neutral walk give a bound proportional to $\exp[-|r|x/(3\pi)]$ in units of the free trace. Domination follows by taking absolute values of the walk phases. This supplies a summable tail for fixed x, and an integrable tail after multiplying the sum by x when x tends to zero. Finite heat-time ratios need no differentiation of the lattice limit.

For an isotropic surviving non-neutral harmonic we need $\xi\to0$. Since $x\le\xi$, this forces the five-dimensional regime for unrestricted spectral counting. At any fixed finite p, the large-distance word growth is still three. If one measures a sharp frequency cutoff below the first internal gap, the cumulative power is exactly three in the continuum and there is no propagating internal mode under that cutoff. These are distinct measurement conventions. With a detector restricted to finitely many harmonics the count can appear three-dimensional even for x near zero.

## Scaling tests and escape routes

Set $h=1/n$ and use $p=12n^a$, $k=n^b$, square side $L=n^c$ and probe length $\ell=n^d$. The code uses integer choices on square n and exact loop counts. Before reduction modulo a full turn, the phase scales as $n^{2+b-a+2c}$ and ξ scales as $n^{2+b-a+2d}$, both with coefficient π/6. Tracking marked group elements faithfully under every refinement is an additional requirement. For example the cubic period sequence below does not satisfy the quadratic commutator embedding of round17/rigidity. It is a family of comparison graphs.

* With $p=12n^2$, $k=1$ and $L=\ell=1$, the phase stays π/6 and the directional ratio approaches 0.914153. With the same physical loop and $\ell=1/\sqrt n$, directional anisotropy at the shorter scale vanishes. The loop now spans a growing number of wavelengths.
* With $p=12n^3$, $k=1$ and $\ell=1$, at n = 1024 the unit loop has phase 0.0005113 and the predicted ratio is 0.999999913. Enlarging its side to 32 restores phase π/6. At that same enlarged probe length the ratio returns to 0.914153. Choosing $k=n$ instead restores both phase and anisotropy at unit length.
* With $p=12n$, $k=1$, the shrinking square $L=1/\sqrt n$ retains phase π/6. Unit-frequency signals in this sector disappear. A probe shortened to $\ell=1/\sqrt n$ resolves it again and sees the same directional deficit.
* If a finite detector can distinguish a shift of one residue directly, the integer endpoint operation remains exact regardless of phase sensitivity. This requires an additional readout. Multiple traversals, increasing precision or coherent use of multiple harmonics likewise change the measurement resources. For any fixed superposition whose occupied harmonics all satisfy a common small upper bound on ξ, the same contrast bound follows by taking the maximum diagonal phase difference. The conclusion does not rule out neutral pairs or alternative dynamics.

## Numerical verification

The program computes the finite lattice directional response independently of the continuum formula. Use m = 4, 8, 16 and 32 lattice spacings per ℓ, with cell phase $\xi/m^2$. Fourier transform Y and use the tridiagonal XY adjacency divided by four in X. Evaluate $\exp[-4m^2(1-B_{\mathrm{adj}})]$ by a Chebyshev recurrence. For resolution F the truncated X interval has half-width Fm/2, with Fm Fourier angles, Fm Chebyshev coefficients and 3Fm cosine nodes for those coefficients. A separate one-dimensional momentum integral gives the axial factor. Changing F from 16 to 20 shifted ratios by less than $2.1\times10^{-13}$. At ξ = π/6 the lattice ratio converged from 0.914347 to 0.914156. At ξ = π/2 the finest error was 0.0000831. The neutral control stayed within $10^{-12}$ of one. These finite checks concern the listed ξ values. No laboratory detector noise or nonlinear backreaction is modeled.

Run python3 run.py with a C++17 compiler to regenerate results.json. The ten families separate exact phase and gap bounds from continuum heat predictions.
