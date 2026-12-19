# Does a traveling packet actually reverse its longitudinal acceleration?

Yes, for the prescribed weak field. At speed 0.68 the lower-momentum packets accelerated against the gradient for both tested internal harmonics. At 0.5 they accelerated with it. On the higher-momentum branch both speeds gave reversed acceleration. The same prediction from an ideal relativistic dispersion with a universal lapse would give positive coefficients of 0.0752 and 0.5 at these speeds.

The comparison here uses a complete one-dimensional tangent wave evolution with two transverse parity components. It tests the local-dispersion calculation of [round 107](../../round107/lapse/longitudinal.md) on a finite packet. The imposed field is external. This leaves out source dynamics and backreaction.

## Measurements

The coefficients below divide longitudinal acceleration by coupling γ times the signed gradient. The two branches are different momenta with equal group velocity in the same dispersion. The speed label refers to the central Fourier mode. The finite packet's mean vacuum speed differed by at most 0.0011 in this table.

| Harmonic | Branch | Speed | Central ray | Finite-width prediction | Wave centroid | Intensity centroid |
|---|---|---:|---:|---:|---:|---:|
| 1 | Low | 0.50 | 0.475159 | 0.471862 | 0.471860 | 0.475243 |
| 1 | Low | 0.68 | −0.011576 | −0.011567 | −0.011566 | −0.008471 |
| 2 | Low | 0.50 | 0.463581 | 0.461146 | 0.461145 | 0.463737 |
| 2 | Low | 0.68 | −0.048631 | −0.048534 | −0.048535 | −0.046237 |
| 1 | High | 0.50 | −1.004097 | −1.004036 | −1.004036 | −1.003999 |
| 1 | High | 0.68 | −0.933864 | −0.933770 | −0.933770 | −0.933649 |
| 2 | High | 0.50 | −0.992288 | −0.992211 | −0.992211 | −0.992168 |
| 2 | High | 0.68 | −0.896269 | −0.896144 | −0.896144 | −0.895988 |

The most delicate result is harmonic 1 at 0.68 on the low branch. A positive force contribution of 0.452220 combines with −0.463787 from the explicit change in group velocity. Their sum is negative. For harmonic 2 the terms are 0.415918 and −0.464452. For the higher branch, the longitudinal curvature of the dispersion is negative, so the two contributions have the same negative sign.

## Independent wave evolution

Use lattice spacing and time step h = 0.2, short-edge weight K = 0.20890894205034952, long-edge weight 1, and C = 12(1+K). For each residue harmonic r, let λ₀ be the lowest transverse eigenvalue at zero transverse momentum. Compute it from the largest eigenvalue z of the five-site cyclic matrix with diagonal $4+2\cos(2πrj/5)$ and nearest off-diagonal entries 1, by $λ_0=K(8-z)$.

For this transverse state the ordinary positive difference operator along the axial coordinate acts as

    L₀ uᵢ = (λ₀ + 2K + 2)uᵢ − K(uᵢ₋₁ + uᵢ₊₁) − uᵢ₋₅ − uᵢ₊₅.

Multiplication by the checkerboard sign σ reverses every odd-length edge. Writing the field as the transverse state times $u+σv$ therefore gives $L=\operatorname{diag}(L_0,C-L_0)$. With no transverse source gradient this two-component reduction closes. The spatially independent eight-tick background amplitudes are $U=(A,B,-B,-A,-A,-B,B,A)$ with A = 84.79318771573914 and B = 35.209983648649875.

Prescribe the background $σ U_n + P_n(x)$, where $P_n(x)=G_n R(t)gx$. The gradient g is 0 or ±0.0001. Linearly taper the spatial factor to zero over the outermost 30 units on each side of the 4096-site periodic interval. Set $η=1+0.04f'(A)$, $f'(a)=-0.8+0.2\log|a|$, and $G=2(1,η,η,1)/(1+η)$ repeated every four ticks. The ramp is $R(t)=(1-\cos(πt/40))/2$ up to 40, then one. This profile is prescribed directly, without solving for the source required to produce it.

For the field pair ψ, advance the centered second difference with

    δ² ψ = M ψ − L ψ + γ [S L ψ + L(S ψ)].

M has identical diagonal entries equal to the average of $f'(U+P)$ and $f'(U-P)$ and off-diagonals equal to half their difference. S is P filtered by $1-L_{\mathrm{neutral}}/C$ using the same axial differences with zero transverse eigenvalue. Both terms of the charged Hessian are included. The linear region has S = P. The main coupling is γ = 0.001. The simulation advances the fields directly, with no ray velocity or force in its update.

## Launch, center and timing

For angular lattice wavenumber q the eigenvalue is $λ=λ_0+4K\sin^2(q/2)+4\sin^2(5q/2)$. Form the four-step vacuum transfer matrix T by iterating the scalar update. Define $ω=\arccos(\mathrm{tr}(T)/2)/0.8$. Each Fourier component has initial pair $(1,p)$ with $p=(e^{-0.8iω}-T_{11})/T_{12}$. The second parity component starts at zero. Sum these launches with Gaussian amplitude $\exp[-w^2(q-q_0)^2/(2h^2)]$, w = 20, truncated at eight spectral widths on the box frequency grid relative to the selected central q. Noncommensurate central q produces a negligible seam error for these localized envelopes.

The primary center uses the signed weight $\mathrm{Im}(ψ_n^*ψ_{n-1})$ summed over the two components. Its total is conserved because the instantaneous spatial operator is self-adjoint even during the ramp. The secondary center uses the squared field magnitude. The primary weight need not be positive at every site.

For each sign subtract the vacuum trajectory. Use the second difference of the resulting center coordinates at 40, 120 and 200 divided by $80^2$. Average the two results after dividing by the corresponding signed γg. This selects the response odd in the gradient. For the small low-branch reversal at harmonic 1 the two separate coefficients were −0.012425 and −0.010708. For harmonic 2 they were −0.049145 and −0.047924. Both signs independently support the reversals.

## Predicting the finite packet and the ramp

Write the local frequency as $ω(p)+γH(p)Φ$ to first order with physical momentum p = q/h. Compute its derivatives by differentiating the four-step matrix recurrence including the factor $1-2γG_nΦ$ on λ. The off-diagonal parity response has no first-order diagonal shift for these nondegenerate waves. The wave simulation still includes that mixing.

For each spectral component let $F=-ω''H$ and $V=ω'H'$. Weight them by squared launch amplitude times the imaginary part of the previous-slice multiplier. Hamilton's equations to first order predict

$$
\frac{δX(t)}{γg}=\langle F\rangle\int_0^t(t-s)R(s)\,ds+
\langle V\rangle\int_0^t sR(s)\,ds .
$$

The separate time integrals account for momentum accumulated during turn-on and the local change in velocity along the moving trajectory. After the ramp the acceleration coefficient is $\langle F+V\rangle$. The measured odd displacement at t = 200 agreed with the ramp prediction within 0.0000019 coordinate units for all eight main cases. The post-ramp coefficient agreed within 0.0000016, against the protocol tolerance of 0.005.

An exploratory scan after the main test bracketed the reversal by ±0.002 in central speed around the predicted finite-width root. Linear interpolation between measured wave coefficients gives approximately 0.67649 and 0.66624 for harmonics 1 and 2. The intensity centers give 0.67744 and 0.66694. At the predicted roots the primary coefficients fell below $10^{-7}$ in magnitude, but the final odd displacements were still −0.000162 and −0.000157. A signed displacement alone would give the wrong conclusion about the late acceleration.

## Checks and replay

For the two low-branch 0.68 runs halving g changed the primary coefficients by less than 0.00000004. Increasing w to 36 gave −0.011570 and −0.048601. Turning γ off while retaining the logarithmic background response gave zero odd shift to numerical precision, as expected from parity symmetry. Across the scenarios, the total symplectic weight changed by less than $6\times10^{-15}$ relatively and the outermost 32 units contained less than $6\times10^{-21}$ of sampled intensity. These controls test the specified tangent experiment. They give no guarantee for a transversely confined packet in a self-generated field.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with Python 3 and a C++17 compiler. A clean-directory repeat reproduced both JSON files byte for byte. In results.json the three traces are vacuum, positive gradient and negative gradient. Columns are time, total symplectic weight, primary centroid, intensity centroid, signed-weight width diagnostic, outer intensity fraction and second parity intensity fraction. The first 14 configurations implement the protocol. The final six and transitions.json record the exploratory reversal scan.
