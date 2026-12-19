# Two simultaneous transfers expose a missing term in the gravity constraint

**The one-transfer correction does not compose when two transfers share a matter wave.** The cubic constraint defect contains a mixed contribution in all 36 tests. This term survives correcting the responses of the two isolated pairs separately.

A second finding changes the interpretation of the long-wavelength failure. Dropping the third interaction between the same three waves creates a divergence that no bounded stationary stress can cancel. Including that interaction removes the singularity in the measured limit. A correction based on the resulting shifts of the matter frequencies then passes for stationary positive-frequency waves, including actual evolution with recoil. The same correction fails for other temporal signs and incident tensor radiation. A general local gravitational theory remains open.

## 1. Question and experiment

This is a spectral truncation of the added R283 tensor action. The three scalar modes X,Y,Z have spatial phases (u,v,w), (−u,v,w), (u,−v,w). Their common free angle θ follows from the reflection symmetries of the R250 lowest band. At (u,v,w)=(.19,.23,.11) test charges 0,1,2, resolutions ε=1,1/4, each temporal sign separately and superposed, with and without free transverse traceless radiation. The two active transfers are X−Y and X−Z. The three-transfer control adds Y−Z. The R263 orthonormal staggered momentum vector d and L=|d|² are computed separately at each transfer. All are nonzero.

Use the stationary or oscillating particular tensor response V to the free scalar sources. A source at block phase ω contributes its coefficient divided by L−4sin²(ω/2). The smallest absolute denominator was 1.493, so no forced resonance was encountered. The free tensor radiation has the actual neutral frequency 2asin(√L/2), opposite time signs on the two transfers, and opposite diagonal amplitudes .21+.13i and −.21−.13i on each transverse plane. The radiation is independently conserved. Scalar amplitudes and all mode definitions are in model.py.

The original two-transfer data are a test of the specified truncation. No spatial mean is removed from a full simulation. The periodic mean obstruction, omitted harmonics and nonlinear tensor dynamics are separate issues. The protocol precedes the measurements. The frequency correction and its tests in sections 4–5 are exploratory follow-ups.

## 2. Independent prediction of the mixed failure

Use the dimensionless block equations. F(x) collects the two-slice bilinear sources for all retained pairs. The mixed components have a half-time offset. ℛ is trace reversal with indices lowered, using √2 to pack off-diagonal components. D denotes the staggered divergence. The tensor equation and its constraint satisfy

    L_T U = g F(x),        L_T (D U) = g D F(x),
    (L_T U)ₙ = Uₙ₊₁ − (2−L)Uₙ + Uₙ₋₁.

At a free scalar history x₀ let B be the real-linear variation of F and write the scalar kinetic operator as

    (L_s y)ₙ = (sin θ/θ)(yₙ₊₁ − 2cos θ yₙ + yₙ₋₁).

There is an identity for arbitrary scalar variations y,

    D B y = M L_s y.

It follows by continuing the central pair of scalar samples one step in each direction with the free recurrence. The divergence on those continuations is zero for every choice of the central samples, by the four-sign calibration in R283. Only a residual at n+1 enters the forward 00 term. Only a residual at n enters the backward 0j term with a minus sign. M inserts those residuals divided by sin θ/θ into the appropriate shifted bilinear slots. This argument includes free superpositions of both temporal signs. Random histories verified the identity within 7.59×10⁻¹⁶.

With x=x₀+g²y+O(g⁴) and U=gV+O(g³), reciprocity gives

    L_s y = B† ℛ V,        g D F(x) = g³ M B† ℛ V + O(g⁵).

The adjoint uses the real part of the Hermitian pairing over all sites and times. For different channels i,j the mixed coefficient is Mᵢ Bⱼ† ℛ Vⱼ. A correction depending only on the field of i and the free amplitudes of its own pair supplies no term linear in Vⱼ at this order. This is the mechanism missed by isolated-channel tests.

We computed B†ℛV both algebraically and by varying the matter interaction action in real and imaginary directions. The maximum absolute difference was 1.87×10⁻¹⁶. Propagating y independently and differentiating the source gave agreement within 2.51×10⁻¹⁵. Across the 36 cases the peak mixed coefficient per case ranged from .01335 to .15137. Every case had a longitudinal spatial component.

In the original finite-g evolution we subtracted each isolated trajectory from its corresponding component of the coupled trajectory. Over 11 interior block times, after division by g³, the peak discrepancy from the mixed prediction was 2.64×10⁻⁵, 6.61×10⁻⁶ and 1.65×10⁻⁶ at g=.006,.003,.0015. This gives the expected quadratic decrease. The constraint recurrence discrepancy was below 7.56×10⁻¹⁹. No projection was used in these measurements.

## 3. The apparent long-range singularity depends on the modes retained

Keep the hard transfer X−Z and let u=.16/2ʲ, j=0,…,10. For positive-frequency waves let Pᵢⱼ be the calibrated positive-positive source with unit amplitudes, t=exp(−iθ), and Q the negative-positive X−Y vertex. A stationary hard interaction with Z contributes a real fractional recurrence shift

    σᵢ = (PᵢZ† ℛ PᵢZ) / [LᵢZ (sin θ/θ)]

per unit Z intensity, or zero if that edge is absent. For amplitudes a,b,c of X,Y,Z the leading mixed time divergence at X−Y is

    a b* |c|² (σ_X−σ_Y) (P_XY⁰⁰−Q⁰⁰)/(t−t*).

The last vertex difference tends to sin²θ up to the orbital phase as X approaches Y. With only two edges σ_Y=0 and σ_X stays nonzero in the tested families. A stationary correction must satisfy i dᵢ Tⁱ⁰=−J⁰. Cauchy gives ‖Tⁱ⁰‖≥|J⁰|/|d|. Thus a bounded stationary constitutive correction of this type cannot work on that truncation at arbitrarily small transfer.

Adding Y−Z gives both endpoints a hard recoil. At u=0 their coefficients agree. Reflection in X makes their difference O(u²) here. The spatial mixed divergence is O(u) since the mixed-sign time-space vertex vanishes at coincident momenta and the common shift then cancels. For r=1, ε=1 at |d|=.001255, the two-edge time divergence was .007595, forcing a mixed time-row norm at least 6.05. The extra edge reduced it to 4.39×10⁻⁹ and reduced the total mixed norm from .009790 to 3.77×10⁻⁶. All six parameter families showed this distinction.

This limit isolates responses to the hard fields. The soft tensor's own stationary amplitude can scale as 1/L. Taking the perturbative coefficient first does not justify a finite-g limit at fixed amplitude all the way to zero transfer.

## 4. Recalculating the source after recoil

For a stationary positive-frequency preparation the hard interaction changes the scalar inverse operator. Divide out g² and the third mode intensity. To first order the shifted matter recurrence has 2cos θᵢ = 2cos θ + g² σᵢ, hence

    δθᵢ = −σᵢ/(2sin θ).

The R283 two-slice vertex was calibrated at the original frequency. Re-evaluating that interpolation at the shifted frequencies differs from recalculating the R250 current with the new inverse operator. We use this difference as a candidate action correction. It is obtained before measuring a constraint.

Specifically, for each edge i,j hold the spatial energy features fixed and vary the scalar dispersion current. The original dimensionless time current is 2sin θ. Its variation is cos θ (δθᵢ+δθⱼ). For the varying spatial component ℓ use

    δjℓ = −(σᵢ−σⱼ)/dℓ.

This is the divided difference of the change in the spatial dispersion. It cancels the change in the product of temporal transfer and temporal current. On the axis-aligned soft edge it is regular, O(u), when both hard edges are included. For a multi-axis edge we choose the largest transfer component, holding the transverse components fixed. This choice is not unique. We also differentiate the half-time offset and time-space improvement. The original interpolation is evaluated on the shifted temporal samples with its coefficients fixed. Call the difference of the two derivatives Cᵢⱼ,k, with k labeling the intensity causing the shift. dispersion.py implements these operations and checks a centered difference of the changed vertex.

For the three-transfer stationary system this difference cancels the mixed divergence within 3.49×10⁻¹⁷ on the 18 principal edges. In the soft series the maximum residual was 1.81×10⁻¹². The new current stays bounded because the divided numerator now vanishes. At the smallest transfer the mixed stress correction norm across the six families was .00497–.00828. It has a nonzero energy entry.

## 5. Evolution with the candidate action

For this test include both self and third-mode shifts. For each intensity label k set σᵢ,k=0 when i=k, and use the preceding stationary formula for all other edges. Add the reciprocal term per block

    2g³ Re Σᵢⱼ,k Uᵢⱼ† ℛ Cᵢⱼ,k xᵢ xⱼ* |xₖ|².

Varying U adds a cubic source. Varying a scalar changes its recoil at order g⁴ when U=O(g). The implemented scalar and tensor derivatives agreed with independent directional differences of this action within 3.91×10⁻¹⁸. No constraint is reset during the evolution. We adjust the order-g³ initial tensor data by the two-slice prescription of R283/constraint using the new cubic source at block zero. Removing that initial adjustment leaves homogeneous constraint waves.

Across six stationary positive-frequency triangles, 32 blocks, at g=.0015 the maximum effective source divergence divided by g² was .008863 without a correction and .013787 with just the self shifts. With the combined correction it was 3.52×10⁻⁸. The maximum constraint divided by g⁵ was .01691, .01692 and .01702 for g=.006,.003,.0015. Without the starting-slice adjustment the constraint remained about .00863 g³.

The same fixed coefficients fail outside their preparation. With mixed temporal signs and incident tensor radiation the scaled source defect at .0015 changed from .26150 to .25591. With negative frequency alone it rose from .008863 to .01284. These failures preclude a general correction claim. The candidate uses the stationary hard propagator, a selected interpolation, and edge-specific kinematics. It has not established locality in real space, correct transverse dynamics, or a gauge-invariant nonlinear action.

## 6. Why a formal cancellation does not count as a physical pass

We also tested a general algebraic construction. A right inverse A of D at nonzero d is obtained by setting the 00 entry to zero, solving i dᵢ Tⁱ⁰=q⁰ along d, and solving the symmetric spatial divergence after subtracting the temporal difference of that mixed row. Define W=ℛV, b=B† W and p=M† A† W. A quadratic action contribution in W is

    −2 Re ⟨p,b⟩ + ⟨p,L_s p⟩.

Its half-gradient is C=−A M b−B p+A M L_s p. Independent action variations agreed within 1.12×10⁻¹⁵. The divergence of B y+C vanished to 1.05×10⁻¹⁶ even for both signs and tensor radiation. But using L_s y=b gives

    B y+C = (I−A D) B(y−p).

Thus this construction implements a longitudinal projection in the effective response, verified independently within 2.23×10⁻¹⁵. It uses a spatial inverse and does not satisfy the physical acceptance criterion. The stationary dispersion recalculation in sections 4–5 is a separate test. Its success does not remove the need for a physical dynamical completion.

## Reproduction

Run `sh replay.sh` from this directory with Python 3 and LAPACK. It reads the R283/backreaction, R281/exchange, R268/scatter, and R250/stress implementations without changing them. The primary experiment is in panelcheck.py and panels.txt. soft.py compares the two- and three-transfer limits. dispersion.py and evolve.py contain the exploratory stationary correction and its failures. variational.py audits the formal action and projection identity. Floating-point output hashes are platform-specific.
