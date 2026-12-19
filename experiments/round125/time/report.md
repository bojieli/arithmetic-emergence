# Two standing clocks agree in vacuum and split in the same weak field

The [local quartic potential](../../round124/local/report.md) gives the neutral perturbation a field-dependent restoring force. At the same location, two oscillations with exactly equal vacuum frequencies therefore cease to agree. With a held dimensionless field Φ=.01, the neutral oscillation sped up by **490 parts per million** while the charged oscillation slowed by **10 parts per million** at ε=1. Direct trajectories gave these shifts over 200 scaled time units. Refining the scale preserves the split.

The common propagation cone survives in the soft limit. So does the common first-order response about zero field in that limit. The split comes from an additional term quadratic in the field in the neutral **squared frequency**. This defeats a universal multiplicative time rate for these probes at finite field. It leaves open whether the physically available clocks in a more restrictive model would include both probes.

## A pair with no vacuum calibration difference

Let \(\delta=2\pi/5\), \(c=\cos\delta=(\sqrt5-1)/4\). On the five-counter graph consider two real standing waves with no y or axial dependence.

\[
N(x,z)=\cos(\delta x),\qquad
Q(x,z)=v_x\cos(2\delta z),\qquad
(v_0,\ldots,v_4)=(1,c,c,c,c).
\]

Both are invariant under fifth hops. Write \(K=\kappa_0\epsilon^2\), \(\kappa_0=.20890894205034952\), \(J=1+\kappa_0-K\). The short transverse Laplacian at counter harmonic r, divided by K, is

\[
(A_r v)_x=(4-2\cos(r\delta x))v_x-v_{x+1}-v_{x-1}.
\]

The neutral wave has eigenvalue \(2-2c\). Direct substitution, using \((1+\sqrt5)c=1\), gives the same eigenvalue for Q at r=2. Its positive eigenvector makes it the lowest eigenvalue of this irreducible cell matrix. Both thus have spatial eigenvalue \(\lambda=K(2-2c)\). An axial momentum k adds the same \(4K\sin^2(k/2)+4J\sin^2(5k/2)\) to either. This exact pair was identified after the planned momentum-matching experiment and then checked in physical space.

## The held background and the tangent equation

Use the critical R119 affine checker at step h=.2. Let \(a_0=.2\log(84.79318771573914)-.8\), \(\eta=1+h^2 a_0\), \(1+h^2a_1=1/\eta\), and repeat the slopes \((a_0,a_1,a_1,a_0)\). Set \(g=2(1,\eta,\eta,1)/(1+\eta)\), which has unit temporal mean. The imposed neutral deviation is \(m_n=\epsilon\Phi g_n\). For a constant-in-time control use \(m_n=\epsilon\Phi\). The additive force required to sustain m is \(\delta^2m_n/h^2-a_nm_n+\beta m_n^3\). It is prescribed independently of the perturbation. Both sectors remain free to respond.

Let \(P\) be counter averaging, \(T=I-L/C\), \(C=12(1+\kappa_0)\), \(S=TPu\), and \(b(m)=m/\sqrt{\epsilon^2+m^2}\). The R118 bond energy uses \((I-P)u+S\). A homogeneous background has no bond differences. The bound on the new restoring energy is determined by its Hessian, which here contributes \(3\beta m_n^2T^2P\). For a mode of spatial eigenvalue λ write \(t=1-\lambda/C\). Each amplitude obeys

\[
x_{n+1}=\{2+h^2[a_n-D_n]\}x_n-x_{n-1},
\]
\[
D_n^{\rm charged}=\lambda(1-2\gamma b(m_n)),\qquad
D_n^{\rm neutral}=\lambda(1-2\gamma b(m_n)t^2)+3\beta m_n^2t^2.
\]

The two factors of T are the field filter and its adjoint. The interaction changes the charged stiffness identically for every counter harmonic at the same λ. The quartic contributes zero there. In a neutral mode even β=0 leaves a small finite-spacing difference due to the filter.

Denote the first two bracketed update coefficients including the leading 2 by X and Y. The four-step transfer matrix has determinant one and trace \((XY-2)^2-(X-Y)^2-2\). On the low branch, the scaled angular frequency is \(\Omega=\arccos(\mathrm{tr}/2)/(4h\epsilon)\). We use ratios to each mode's vacuum frequency at the same momentum, separately reporting the gap where the vacuum frequency is zero. Frequencies at nonzero k are at fixed spatial phase. The pair at k=0 provides the stationary comparison.

## What survives refinement?

Write \(k=\epsilon p\), \(F_n=\Phi g_n\), \(H=\langle 1/(g_ng_{n+1})\rangle\), and average over the four fast phases. At zero transverse Bloch momentum let \(\ell\) be the transverse eigenvalue divided by \(\epsilon^2\). Expanding the trace at \(D_n=0\) gives \(\Omega^2=H\langle g_n^2D_n\rangle/\epsilon^2+O(\epsilon^2)\). Consequently

\[
A(\Phi)=H\left\langle g^2\left(1-2\gamma F/\sqrt{1+F^2}\right)\right\rangle,
\]
\[
\Omega^2=A(\Phi)[\ell+25(1+\kappa_0)p^2]+
\mathbf1_{\rm neutral}\,3\beta H\langle g^2 F^2\rangle+O(\epsilon^2).
\]

Both clocks therefore see the same coefficient of axial momentum squared. For nonzero p we also measured
\[
R_c=\sqrt{\frac{\Omega^2(p,\Phi)-\Omega^2(0,\Phi)}
{\Omega^2(p,0)-\Omega^2(0,0)}}.
\]
Its predicted limit is \(\sqrt{A(\Phi)/A(0)}\). The maximum absolute error across the sweep was \(1.78\times10^{-4}\) at ε=1, \(2.88\times10^{-6}\) at 1/8, \(1.80\times10^{-7}\) at 1/32, and \(1.76\times10^{-10}\) at 1/1024. This finite-difference slope of the dispersion tests the common cone in the limit. It is distinct from group velocity of a massive wave at a particular momentum.

For Φ=.01, γ=.001 and β=1, the squared gap added in the limit is .0003000074. The standing-pair neutral and charged frequency ratios were 1.0004898423 and .9999899907 at ε=1, reaching 1.0005094401 and .9999900004 at ε=1/1024. With β=0 the latter two agree to within \(4\times10^{-13}\). Setting γ=0 preserves the quartic split, demonstrating that the positive bond source is unnecessary for it. A static hold changes the fine-scale neutral ratio by less than \(10^{-8}\). At the finer scale reversing Φ to −.01 gives 1.0005294288 and 1.0000099995. An odd-in-field measurement suppresses the leading quartic shift. A test of the derivative at zero field alone would miss this failure.

For the originally planned comparison, vary k to impose \(\lambda=.35\epsilon^2\) on the lowest r=0,1,2 bands. At ε=1/1024 and Φ=.01 the respective ratios are 1.0004184909, .9999900004 and .9999900004. The split thus also occurs for the ordinary long-wavelength neutral branch. As an exploratory check, replacing the quartic by \(\beta S^6/6\) changes its curvature to \(5\beta m^4\). The added shift relative to β=0 for the stationary neutral member falls from \(8.33\times10^{-8}\) at ε=1 to \(8.26\times10^{-14}\) at 1/1024. This control is spectral only. It loses the quartic's particular screening scale.

## Verification and limits

The [protocol](protocol.md) lists momenta, field strengths and controls. The spectral code uses 58-digit decimal arithmetic and a power iteration for the charged transverse eigenvectors. The independent spatial check evaluates the nonlinear force on all five x residues and all five counter states, including y-hop counter increments on the y-independent sector. Periodic axial length is \(100/\epsilon\), and momentum indices are 0,1,2. Centered perturbations on each initial slice at amplitudes \(10^{-4}\epsilon\) and half that, with Richardson extrapolation, give the four-step transfer trace. Across 288 cases at ε=1 and 1/8 the largest trace discrepancy was \(1.78\times10^{-15}\). The largest frequency discrepancy was \(5.38\times10^{-12}\) on 272 positive-frequency cases. At the 16 zero-frequency controls the inverse cosine is ill-conditioned, with apparent frequencies up to \(4.17\times10^{-8}\). Compensated projection summation was needed near zero.

The additional standing-wave trials used the full nonlinear held update at ε=1,1/8,1/32 with physical amplitudes \(10^{-4}\epsilon\) and \(10^{-5}\epsilon\), equal initial slices, and 200 scaled time units. For each projected amplitude sequence y sampled every fourth tick, fit \(y_{j+1}+y_{j-1}=2\cos(4h\epsilon\Omega)y_j\) by least squares. The weaker launches agreed with the predicted frequencies within \(1.04\times10^{-10}\) across 36 settings. At ε=1 the measured positive-field ratios were 1.00048984205 and .999989990742. No drive depends on the measured signal. These are extended modes on a periodically repeated cell. This experiment does not determine rates of autonomous localized matter clocks in a self-generated field.

Run `sh replay.sh` for local checksums. In `spectra.json`, r=−1 labels the added neutral transverse cosine rather than a counter charge. Mode entries contain p, Ω, frequency ratio, gap-subtracted ratio and residual squared frequency from the soft prediction. `summary.json` collates paired controls. The trajectory results are in `clock.json`, the derivative checks in `probe.json` and the sextic comparison in `compare.json`.
