# A long-distance expansion with an endpoint control

Let a=k·v, j=k·u, b²=B²+c²|k|², Q=c²|k|²−a², and B=L√(αν)>0. Use the periodic wave vectors k and velocities |u|, |v|<c. The detector center is r(t)=d eₓ+60v+(t−60)u. For prescribed unit-integral translating profiles Pₛ and Pₚ, let C(r) denote their periodic convolution. Both profiles are radial in their support, so convolution here also gives the correlation. Put Aₖ=P̂ₛ(k)P̂ₚ(−k)/V for transforms with no volume factor, with V the volume of the domain. The exact time-integrated X gradient observed at the detector is

    U_B = Σ i kₓ Aₖ ∫ e^{i k·r(t)} [ e^{−iat} − cos(bt) + i(a/b) sin(bt) ] / (B²+Q) dt ,

over t=56 to 64. This follows by substitution in the forced oscillator equation with zero initial displacement and velocity. Define J by retaining just the exponential source term and replacing its denominator by 1. Equivalently J=∫∂ₓC(r(t)−tv)dt. Define J_Q in the same way with a multiplier Q. The direct term equals J/B²−J_Q/B⁴+O(B⁻⁶), since Q≥0 and the remainder multiplier is bounded by Q²/B⁶.

The homogeneous part has an exact time primitive, prior to dividing by B²+Q,

    e^{i k·r(t)} [ −(b+ja/b) sin(bt) − i(j+a) cos(bt) ] / (b²−j²) .

Differentiation gives the two homogeneous terms. After including the remaining denominator and factoring out B⁻³, write z=1/B and t fixed. The remaining two coefficients of sine and cosine are smooth functions of zk with bounded derivatives up to order three. This follows from strict subcharacteristic speeds, which keep both rescaled quadratic denominators bounded below by 1 plus a positive multiple of |zk|². Expand those coefficients at zero through total degree two. The sine coefficient begins with −1 and has no linear term. The cosine coefficient begins with −i(j+a)z. For the phase use

    bt = Bt + t c²|k|² z / 2 + O(t |k|⁴ z³).

Taylor's formula for the square root gives this bound for every k. Expand each trigonometric function through degree two in the phase increment while retaining the exact sin(Bt) and cos(Bt). The overall remainder after factoring out B⁻³ is bounded by a constant times z³(1+|k|⁶) for B≥1. One way to obtain this bound without multiplying large remainders is to expand the bounded coefficient first, then expand its trigonometric factor only to the remaining degree. The same bound follows by differentiating the smooth phase correction (b−B)t=t c²|k|² z/(1+√(1+c²|k|²z²)) three times with respect to z.

Every retained coefficient in the endpoint sum is a polynomial in k of degree at most four, multiplying Aₖ e^{i k·r(t)} i kₓ. Hence each is a finite linear combination of derivatives of C at the endpoint separation from the initial source. The squared tapered profiles are piecewise smooth, C³ across the taper joins, with bounded weak fourth derivatives on the torus. Therefore Σ (1+|k|⁸)|Aₖ| is finite by Cauchy–Schwarz and Parseval. This justifies all summations, including the remainder bound with the extra kₓ.

For moving cases the distance from the initial source exceeds the sum of support radii at each endpoint. In the axial runs the W displacement there is at least 56, whereas the largest combined radius is 51. All retained endpoint derivatives vanish. Thus

    B²U_B = J − J_Q/B² + O(B⁻⁴).

For the far cases d is larger than the combined radii at every time, and the nearest periodic X separation also exceeds that sum. Both J and J_Q vanish, giving B²U_B=O(B⁻⁴). In the stationary close control the leading transient survives instead,

    B²U_B = J − [sin(64B)−sin(56B)] ∂ₓC(d eₓ)/B + O(B⁻²),

where ∂ₓC(d eₓ)=J/8. Constants in these bounds need not be small at finite B. This result is for prescribed smooth profiles. Finite-width packet dynamics and finite-step initial data need separate analysis.
