# A long-distance expansion with an endpoint control

Let a=k·v, j=k·u, b²=B²+c²|k|², Q=c²|k|²−a², and B=L√(αν)>0. Use the periodic wave vectors k and velocities |u|, |v|<c. The detector center is r(t)=d eₓ+60v+(t−60)u. For prescribed unit-integral translating profiles Pₛ and Pₚ, let C(r) denote their periodic convolution. Both profiles are radial in their support, so convolution here also gives the correlation. Put Aₖ=P̂ₛ(k)P̂ₚ(−k)/V for transforms with no volume factor, with V the volume of the domain. The exact time-integrated X gradient observed at the detector is

    U_B = Σ i kₓ Aₖ ∫ e^{i k·r(t)} [ e^{−iat} − cos(bt) + i(a/b) sin(bt) ] / (B²+Q) dt ,

over t=56 to 64. This follows by substitution in the forced oscillator equation with zero initial displacement and velocity. Define J by retaining just the exponential source term and replacing its denominator by 1. Equivalently J=∫∂ₓC(r(t)−tv)dt. Define J_Q in the same way with a multiplier Q. Fix 0<η<1. The direct part of B²U_B equals J−J_Q/B²+O(B^(−2−η)), since Q≥0 and the multiplier remainder (Q/B²)²/(1+Q/B²) is bounded by (Q/B²)^(1+η/2).

The homogeneous part has an exact time primitive, prior to dividing by B²+Q,

    e^{i k·r(t)} [ −(b+ja/b) sin(bt) − i(j+a) cos(bt) ] / (b²−j²) .

Differentiation gives the two homogeneous terms. After including the remaining denominator and factoring out B⁻³, write z=1/B and t fixed. The remaining two coefficients of sine and cosine are smooth functions of zk with bounded derivatives up to order three. This follows from strict subcharacteristic speeds, which keep both rescaled quadratic denominators bounded below by 1 plus a positive multiple of |zk|². Expand those coefficients at zero through degree one with the exact leading factors sin(Bt), cos(Bt). The sine coefficient begins with −1 and has no linear term. The cosine coefficient begins with −i(j+a)z. In the phase,

    bt = Bt + t c²|k|² z / 2 + O(t |k|⁴ z³).

For the normalized expression B²U_B, each endpoint therefore contributes terms

    Σ i kₓ Aₖ e^{i k·r(t)} [−z sin(Bt) − z² (t c²|k|²/2 + i(j+a)) cos(Bt) ]

plus a remainder. To bound it uniformly after removing one factor of z, put H=z(1+|k|²). For H≤1 Taylor bounds give an error at most a constant times H². For H>1 the exact remaining trigonometric product is bounded and the first-order terms are O(H), so the error is O(H). Both bounds imply an error at most a constant times H^(1+η). The retained terms are derivatives of C of order at most three at the separation from the initial source.

The inner cosine taper join is C¹ with a jump of the second derivative. For nonzero k, the radial Fourier transform in three dimensions is 4π/|k| times the sine transform of rP(r). Integrating by parts on the smooth pieces gives a sine transform O(|k|⁻³) since rP(r) vanishes at zero, the function and first derivative match at joins, and the second derivative has bounded variation. Thus Aₖ=O((1+|k|)⁻⁸), with the zero mode included by a larger constant. The series Σ(1+|k|^(3+2η))|Aₖ| converges for η<1. This controls the extra kₓ and both the endpoint and direct remainders.

For moving cases the distance from the initial source exceeds the sum of support radii at each endpoint. In the axial runs the W displacement there is at least 56, whereas the largest combined radius is 51. All retained endpoint derivatives vanish. Thus

    B²U_B = J − J_Q/B² + O(B^(−2−η)).

For the far cases d is larger than the combined radii at every time, and the nearest periodic X separation also exceeds that sum. Both J and J_Q vanish, giving B²U_B=O(B^(−2−η)). In the stationary close control the leading transient survives instead,

    B²U_B = J − [sin(64B)−sin(56B)] ∂ₓC(d eₓ)/B + O(B⁻²),

where ∂ₓC(d eₓ)=J/8. Constants in these bounds need not be small at finite B. This result is for prescribed smooth profiles. Finite-width packet dynamics and finite-step initial data need separate analysis.

## Correction before numerical evaluation

The initial draft initial.md treated the outer taper regularity as valid at the inner join too. At the inner join the second derivative jumps. The corrected proof above weakens the remainder but preserves the explicit leading and first correction terms. This correction was made before the spectral experiment. The O(B⁻⁴) remainder proposed in protocol.md is unproved for these profiles. All numerical thresholds remain unchanged.
