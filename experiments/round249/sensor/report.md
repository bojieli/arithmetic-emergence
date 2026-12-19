# What can one position reveal about the interaction?

A controlled sensor can in principle distinguish the counter size, mixture of bond laws and interaction strength from six distinct positive amplitudes and their negatives. This statement holds even with one unknown common amplitude unit, assuming exact data and the specified family. In double precision 19 of 96 forced estimates with that unit hidden were wrong despite predicting held-out amplitudes within 1.8 × 10⁻¹⁵. Measuring a second return at one signed pair made all 48 active estimates correct in a fresh clean panel. Observation noise still causes errors.

## Observation model

The sensor resets all fields and momenta, writes one counter slot at one position to h = tH, and reads that scalar one tick later in units of t. It can write both signs and repeat. It knows the update, timing, saturation function, relation among free weights, support of the two possible bond laws and the 24 × 12 × 20 spatial periods. The counter twist and a possible shift by 12 along x upon crossing the final axis are concealed. It does not read neighbors or other counters. The time step is .025 and ε = 1/8. The free weights at distances 1 and 5 are k = K/64 and J = 1 + K − k. K is unknown in [.17,.25]. The interaction weights at 1,4,5 are

$$
w_\lambda=(1-\lambda)(.8k,.2k,0)+\lambda(k,0,J).
$$

The first endpoint is called blend, the second full. The coefficient of the local sixth-power potential is η. The unknowns include m in {1,…,12}, γ ≥ 0 and λ in [0,1]. The simulated active γ lie in [.01,.06]. The test uses t = 1 or hidden t in [.8,1.2]. This assumes a common input and output unit.

## Exact first return

Write δ for the spatial impulse, L for the positive free Laplacian, C = 12(1 + K), α = (I − L/C)δ. Its nonzero values are a = 1/2, k/C, J/C at the center, six unit and six fifth neighbors respectively. Define T = Σ αᵢ⁶, D = .02/r with r the known second carrier factor in tile.inc. At signed level H the odd part of the return is

$$
O(H)=[1-6D(1+K)]H-D\epsilon^4 T\frac{\eta t^4}{m^5}H^5.
$$

Thus two levels fix K and the indicated sextic combination. In the filtered field the neutral part is hαᵢ/m and the remaining part at the source is h times a unit counter vector minus its mean. Across a bond the two differences are orthogonal after summing over counters. The counter sum of squared differences equals h²/m times the bracket below. A single occupied endpoint makes counter permutations irrelevant. Group bonds by their starting value a and define

$$
R_a(m,\lambda)=\sum_{i:\alpha_i=a}\sum_{j\sim i}w_{ij}
\left[(m-1)(\delta_i-\delta_j)^2+(\alpha_i-\alpha_j)^2\right].
$$

The interaction potential on this launch line is −γh² Σ Rₐ b(ha/m)/(2m), with b(z)=z/√(1+z²). Differentiating along the single launched scalar gives the even part

$$
E(H)=\frac{D\gamma H}{2m}\sum_a R_a [2b(z_a)+z_a b'(z_a)],\qquad z_a=tHa/m.
$$

The half kick is included in D. The independent energy derivative in identity.py agreed with direct force columns to 6.67 × 10⁻¹⁶. Maximum discrepancy of the first return against the full graph integrator was 1.78 × 10⁻¹⁵ across 340 settings.

## Why six pairs suffice in exact arithmetic

Assume γ > 0 and t > 0. Set x = H² and βₐ = (m/(ta))². Then

$$
\frac{2E(H)}{DH^2}=\frac{\gamma}{m}\sum_a R_a F(x,\beta_a),
\qquad
F(x,\beta)=\frac{2x+3\beta}{(x+\beta)^{3/2}}
=\frac32\int_\beta^\infty v(x+v)^{-5/2}\,dv.
$$

**Step 1. Six observations determine the three nodes and their weights.** Every square matrix of F with strictly increasing positive x and β lists has positive determinant. Here is a direct argument.

First, the kernel (x+v)^(−5/2) has the Laplace representation integrating exp(−xu) exp(−vu) against u^(3/2) du / Γ(5/2). Expand the determinant and order the integration variables. This gives the integral over 0 < u₁ < … < uₙ of the product of the two exponential determinants against the product measure. Both determinants have the same fixed nonzero sign. Indeed a nonzero combination of n exponentials with distinct real exponents has at most n−1 distinct zeros, by dividing by the first exponential, differentiating and applying Rolle's theorem inductively. Continuity on the connected ordered domain then fixes the sign. The integral is positive.

Next subtract column j+1 of F from column j for j increasing from 1 to n−1. The integral in each column now ranges over [βⱼ,βⱼ₊₁], with the last ending at infinity. Multilinearity leaves the integral of a positive determinant over ordered v values with positive weights. This proves the assertion. A difference between two possible responses has at most six distinct nodes. Evaluate at that many distinct x values among the six and invert this matrix. Every difference coefficient must vanish.

All three R entries are strictly positive for either endpoint, including m=1, since every group has an edge with changed α and positive weight. Ordered nodes therefore recover t/m using the already known a values. A remaining ambiguity would require two different m to give proportional R vectors at different mixtures.

**Step 2. The mixture cones are disjoint.** Write Bₘ = R(m,0), Fₘ = R(m,1) in center, unit, fifth order. For every m ≠ n in the specified set, both determinants

$$
\det(B_m,F_m,B_n),\qquad \det(B_m,F_m,F_n)
$$

have the same strict sign throughout the K interval. Hence no positive combination at n lies in the plane at m. This also proves independence of each endpoint pair, because the certificate runs all 132 ordered comparisons.

The finite proof in certificate.py uses exact integers. Substitute k = (17+25z)/(6400(1+z)), d = 6400(1+z). Multiplying every R by 5 C² d³ gives a vector polynomial of degree at most three by the displayed bond sum. The two determinants then have degree at most nine. The script recovers all coefficients by exact forward differences at z = 0,…,9. Within each comparison all coefficients are strictly of one sign, including the leading coefficient for the upper endpoint z → ∞. This covers the full interval. The script uses ordinary periods because the one-hop support and the bonds counted there do not see the shifted identification. It includes the short y period.

With m known, the two independent endpoint columns fix γ(1−λ) and γλ, then t and η follow. This is a sufficient measurement count. It gives no lower bound on the measurement precision.

## Where the inference fails

* At γ = 0, λ is absent from the dynamics forever. One tick retains only ηt⁴/m⁵ besides K. On m = 8 with t = 1 and m = 9 with t = (9/8)^(5/4), η = 1 yields identical first returns for every H. The observed maximum difference was 8.89 × 10⁻¹⁶ or less. If η also vanishes the first return is independent of m and t.
* One signed pair permits exact tradeoff. At m = 6, K = .21, η = t = 1 the settings (γ,λ) = (.04,.1) and (.01622504074664277,.25) agree at ±.8 by construction. The remaining first readings differ by up to 9.71 × 10⁻⁷.
* Independent unknown multipliers of each bond law leave only the products of those multipliers with γ(1−λ) and γλ identifiable. Rescaling the multipliers can mimic any other interior λ exactly. A common amplitude unit is a narrower assumption.
* Even a separate positive overall readout factor multiplying every first return can be treated in exact arithmetic when γ > 0. The node proof works before K is known. The ratio of the smallest β to the largest equals (2k/C)² and strictly increases with K. The fitted linear coefficient divided by 1−6D(1+K) then gives the readout factor, which is nonzero. This extension was not tested numerically. Independent gain drift between launches is outside the proof.
* For small H the leading even part is 3DγtH² Σ aRₐ/(2m²). Only a single combination remains at quadratic order. At m=12, K=.21 the sine of the angle between the two sampled columns fell from .00158 to 1.61 × 10⁻⁷ upon reducing all levels by 100. With these weak launches 14 of 48 passed the gate, only seven correctly. The gate cannot certify accuracy.

## Numerical tests and replication

The plans and thresholds are in protocol.md, second.md and correction.md. The joint criterion requires the exact m, errors below 10⁻⁵ in γ and λ, 10⁻⁸ in K and 10⁻⁴ in t, with first-return forecast error under 10⁻¹⁰ at ±5.15. η is a nuisance parameter. Simulated measurements and keys are separate files. Decoder hashes precede scoring. This is procedural blinding on a shared computer.

**One tick.** Both calibrated panels together yielded 96/96 correct active estimates and maximum absolute errors of 8.26 × 10⁻⁹ in λ and 4.94 × 10⁻¹⁰ in γ. At additive Gaussian σ = 10⁻¹², 93 of the 96 accepted settings met the criterion, with 94 correct endpoint/interior labels. At 10⁻¹⁰ all abstained. With hidden t only 38/96 clean cases passed, all correct. Among forced estimates 77/96 were correct. Near-perfect forecasts did not identify the parameters. This grid and local refinement procedure need not reach the global optimum. All 96 clean inactive settings across the two instrument types abstained.

**Second tick.** Keep each m's fitted parameters fixed. Add only the two second readings at ±5.15 to the fit residual. The first readings there stay hidden for forecasting. At the first update the charged residual is confined to the center and the 1,4,5 shells. Neighboring occupied sites joined by an interaction bond are collinear there, so their transported counter slots align. The neutral mean and one residual amplitude suffice for the next source readout. The neutral filtered field extends farther. Initially second.cpp assumed ordinary axial periods and missed the shifted case by up to 1.56 × 10⁻⁶, accepting only 32/48 active cases. That failed attempt is preserved.

The corrected solver both.cpp takes the smaller residual over the two possible axial identifications for each m. It agrees with the actual second readings at true parameters within 1.34 × 10⁻¹⁵. It accepted all 48 active cases correctly on the diagnostic panel and all 48 on a new independent panel. In the latter, one tick alone accepted 21 and forced 36 correctly. All 48 disabled settings across the two panels abstained. Peak scaled amplitude stayed below .945. On the fresh panel, σ=10⁻¹³ gave 44/48 jointly correct among 48 accepted. At σ=10⁻¹¹, 29 of 34 accepted were jointly correct and 47/48 forced sizes were right. This extra measurement improves conditioning in the sampled family. It supplies no universal noise guarantee.

Run `sh replay.sh --fresh` here with Python 3.10+, C++17 and shasum to regenerate all observations and score them. Omit --fresh to reuse recorded observations. Bitwise hashes use the original platform. Numerical comparisons on other platforms should allow for floating-point and math library variation.
