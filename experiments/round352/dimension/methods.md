# R352 calculation and checks

## Autonomous preparation

Use the counter-uniform sector of [R344](../../round344/dimension/methods.md) with n=1 and α=3/D. The stiffness symbol is h(Y)=2[1−z(P(Y))], where Y=αΣ y(pᵢ,1) and P is the proposed fourth-degree polynomial. Its range is [0,3.952) and the only acoustic zero is p=0. Near zero h∼c²|p|² with c²=2m(m−2)α(1+κ). At D=2,3,4,5 the speeds are 5.3865, 4.3980, 3.8088 and 3.4067 sites per cycle respectively. A cycle means four original ticks.

The change M=I+ρvv* is made directly to the stroboscopic rule. We give no implementation reducing this new term to the original tick interactions. M⁻¹=I−ρvv*/(1+ρ), so the changed update is finite range for every finitely supported v tested here. Put X=M^(1/2)u and L=M^(−1/2) H M^(−1/2). Then 0≤L≤||H||I<4. Write Z'=I−L/2. Starting at X₀=0, X₁=v gives the same conserved quadratic energy ½ in all tests,

    E = (||Xⱼ||² + ||Xⱼ₊₁||² − 2⟨Xⱼ₊₁,Z'Xⱼ⟩)/2.

For s=2−2cos θ, let ν be the unit spectral measure of L at v. The centered velocity readout ⟨v,(Xⱼ₊₁−Xⱼ₋₁)/2⟩ equals ∫cos(jθ)dν. The magnitude of its complex spectral extension ∫exp(ijθ)dν is the coherence used here. This is a return observable, not an energy fraction. Recurrences on finite graphs are compatible with decay in infinite volume.

## Coupled resolvent and line width

Define G(z)=⟨v,(H−zI)⁻¹v⟩. Since M^(1/2)v=√(1+ρ)v, the one-dimensional inverse update gives

    ⟨v,(L−zI)⁻¹v⟩ = (1+ρ)G(z)/(1−ρzG(z)).
    G(s+i0)=R(s)+iI(s),       I(s)=π times the bare density per unit s.
    dν/ds = (1+ρ) I(s) / [π((1−ρs R(s))²+(ρs I(s))²)].

The density formula applies to the continuous part. Discrete eigenvalues must be checked independently. Solve ρxR(x)=1 for the low reactive zero x. Linearizing the real denominator at x while holding the imaginary part fixed predicts a half width

    Δs = x I(x)/(R(x)+xR′(x)),     Γ=Δs/(2sin θ₀),    θ₀=2asin(√x/2).

The pair control computes half-height crossings relative to the density at θ₀ using the full transformed frequency density (dν/ds)2sin θ. This is a check on the linearization, rather than a separate fit. The predicted time 1/Γ is not an asymptotic lifetime theorem.

In D dimensions with unit long-wave point coupling, I(s)∼π area(S^(D−1)) s^(D/2−1)/[2(2πc)^D]. For D>2 the static R(0)>0 is finite, x∼1/(ρR(0)) and Γ scales as ρ^((1−D)/2). Thus only D=3 gives a positive finite limit of ρΓ, equal to [1/(4πc³)]/[2R(0)²]. The reported radiation resistance I(x)/θ₀ is distinct from ρΓ. It tends to the R346 coefficient in D=3. At D=2, R(x) grows as a positive constant times log(1/x), giving Γ of order ρ^(−1/2)(log ρ)^(−3/2) asymptotically. The finite-range exponent is affected by the regular part of R.

For v=(δ−δ₁)/√2 the spectral weight gains 1−cos p₁. Its spherical average is asymptotic to s/(2Dc²), so the power of ρ in Γ decreases by one and R(0) becomes finite even at D=2. For the positive pair the weight is 1+cos p₁. Its measure is twice the point measure minus the dipole measure, with twice the point density at low s.

## Permanent trapping

For each simple profile an eigenmode in the infinite graph must satisfy

    (h(p)−s) û(p) = ρs v̂(p)⟨v,u⟩.

If the right side vanishes identically then the level set has zero volume and no nonzero square-integrable solution exists. For 0<s<max h there is a regular wave surface on the increasing part of h(Y) where v̂ is nonzero. Indeed the one-axis symbol is a nonconstant trigonometric polynomial with finitely many critical values. Distribute the required interior Y among the D axes with each contribution interior and away from those finitely many values, possible since D≥2. This also avoids p₁=0,π. Division by h−s fails local square integrability there. At max h the same argument applies at a regular point of Y=17.69285…, where h−s has a quadratic zero. The lower endpoint is not an eigenvalue since the constant is not square integrable. Positivity and the upper norm bound exclude the rest. Away from the finite critical energies of h, the free densities are smooth and strictly positive by the same regular-surface argument. The rank-one formula then gives a locally continuous spectral density there. The exceptional finite set cannot carry a singular continuous part. Hence for the simple profiles the infinite-volume return vanishes at late time by Fourier integrability.

For the engineered profile v=(H−rI)δ/√N let μⱼ=⟨δ,Hʲδ⟩, N=μ₂−2rμ₁+r². Then the free resolvent is [μ₁+s−2r+(s−r)²G_point(s)]/N. An interior eigenmode is possible only at s=r. It requires ρ=N/[r(μ₁−r)]. At the tuned value the normalized eigenvector is M^(1/2)δ/||M^(1/2)δ||. Its spectral weight at v is (1+ρ)w/(1+ρw), w=(μ₁−r)²/N. The analytic identity gives exact trapping. The decimal inertias in results.txt approximate the required ratios. Changing r from .01 to .02 violates the tuning condition.

## Numerical method

The spectral calculation avoids taking a finite box whose mode spacing would greatly exceed the narrowest widths. All low-energy quantities use the continuous Brillouin zone.

* For Y≤1/8 each axis must satisfy t=2−2cos(5p)≤.125/(.6 B)<.173. Then |5p−2πj|<.42 for some j. The seven interpolation moments imply that F(exp(iφ)) differs from exp(iφ/5) by less than .0001 there, by summing the order-seven Taylor remainders. A nonzero j modulo five would give at least .6κ(2−2cos(2π/5)−.0002)>.17, impossible. Thus only the acoustic neighborhood contributes. The upper branch of h(Y) remains well above h(1/8) on the tested interval Y≤24.28.
* To compute the low density let Y_axis(p)=p²P(p²). For an even weight w(p²) the one-axis density on Y has coefficients [uᵏ]w(u)P(u)^(−k−1/2)/(2π) multiplying Y^(k−1/2), by a change of variable in the residue formula for series inversion. Use w=1 or 1±cos√u. Convolve D densities by multiplying series after weighting coefficient k by Γ(k+½), then divide coefficient k by Γ(k+D/2). If the resulting series is Y^(D/2−1)C(Y), substitution s=h(Y) gives coefficients [uᵏ]C(u)[h(u)/u]^(−D/2−k) multiplying s^(D/2−1+k). study.py uses 12 terms and compares with seven. This is a numerical truncation, with no rigorous series remainder claimed.
* Let A=h(1/8). For low principal-value integrals of t^(ν−1)/(t−s) on [0,A], the seeds at ν=1 and ½ are log((A−s)/s) and log((√A−√s)/(√A+√s))/√s. The recurrence is J_{ν+1}=A^ν/ν+sJ_ν. The rest of the bare spectrum contributes a convergent series in s/A, with coefficients ∫_{t≥A}(A/t)^k dμ(t)/t. We use 48 terms. The geometric remainder is bounded by (s/A)^48/(A−s) for a normalized measure.
* density.cpp bins each axis on [0,32) by linear interpolation and performs exact discrete convolution of those histograms via FFT. The true Y support lies below 24.28, so circular overlap is absent. The two bin counts are 131072 and 524288. The same number of half-period momentum intervals is used. A bin at the low cutoff contributes half to each part. The first two moments are independently checked by the polynomial h(Y) and a per-axis 1024-point trigonometric quadrature, which covers the maximum harmonic 512 in h². The numerical mass and moment errors appear in checks.txt.
* For coherence we integrate over |s−x|≤min(80Δs,.45x), center the phase at θ₀ and evaluate at j=round(1/Γ). Use the scaled coordinate (s−x)/Δs and midpoint rules with 4096 and 8192 bins. Near the center the subtracted resolvent difference uses the local derivative for relative offsets below 10⁻⁶. An exact sine difference identity avoids subtracting nearly equal phases. The carrier frequency is less accurately known than some extremely narrow widths. The centered envelope and width remain meaningful under recomputation at the shifted center. These calculations cannot predict the absolute oscillation phase at extreme times. Omitting the remaining positive spectrum incurs an absolute error at most its omitted mass, in addition to numerical discretization. Changes under the stated resolution, series and quadrature comparisons were below 3×10⁻⁸ in relative frequency and width or absolute mass and coherence. This is a convergence check, not a formal interval enclosure.
* verify.py constructs a real-space neutral stencil on a 20×20 periodic graph and solves the changed resolvent at z=−.7 by conjugate gradients. The independent torus sum and inverse formula agree within 3×10⁻¹⁵. The same real-space code checks the compact eigenidentity and 40 cycles with initial displacement zero and first displacement δ.

Run `sh replay.sh` with Python 3, C++17 and shasum. In high.txt columns are D, profile, bin count, total, μ₁, μ₂, acoustic mass, negative numerical mass and 48 high-resolvent moments. Type 0 is point, 1 dipole, 2 positive pair. The lines in results.txt report center angle, I/θ, Γ, 1/Γ, integrated peak weight and magnitude of the integrated return at the predicted damping time. Trap rows give the required inertia, spectral atom weight, detuned energy parameter and estimated detuned width. pairs.txt lists half-height offsets divided by the predicted width.
