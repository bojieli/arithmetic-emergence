# A sign that depends on the reference signal

Let M=cos(Qw) cos(cQt), φ=γη(β/α) M and Ω(p)=√(αμ+c²p²). Here η is the infinitesimal amplitude of the neutral standing wave, γ is the coupling and μ is the charged cell eigenvalue. For the two continuum descriptions the probe Hamiltonians to first order are

    full      H=Ω(1−φ)
    blended   H=Ω[1−(1−v²/c²)φ],    v=∂p Ω .

Hamilton's equations differentiate the explicit field-dependent group velocity as well as the momentum. In one dimension the first-order accelerations are

    full      a=(c²−2v²)∂wφ−v∂tφ
    blended   a=(1−v²/c²)(c²∂wφ+v∂tφ).

For a carrier starting at w₀=L/4, write s=v/c and X=cQT. Define G=mean cos(sy) cos(y) and J=mean sin(sy) sin(y) on 0≤y≤X. Normalize the measured velocity change by −γηβW QT. Integration along w₀+vt gives

    A_full=(1−2s²)G+sJ,    A_blend=(1−s²)(G−sJ).

The full local scalar reference frequency is shifted by −φ relative to its vacuum value, while the blended shift vanishes in the continuum. Thus the full ratio measurement adds s sin(sX) cos(X)/X to the normalized response. Using sin(sX)cos(X)/X=sG−J gives A_full,calibrated=(1−s²)G. The blended limit remains unchanged. The coordinate sign reversal therefore does not survive this specified change of reference.

## Discrete current derivation

The spatial field is represented by the real part of the charged complex carrier times its counter phase. Let aₜ be the normalized free temporal coefficient of that carrier. Let bₜ be the real neutral mode, D its neutral filter, λ(p) the free spatial eigenvalue and E(p) its interaction counterpart. Both share the same transverse eigenvector because the carrier momentum is along the commuting w direction and ±4 permutes the ±1 cell neighbors. At linear order in γη the axial modulation is Uₜ(θ)=u₊ exp(iθ)+u₋ exp(−iθ), θ=Qw. For either sideband the recurrence is

    u±,ₜ₊₁=[2+.04(f′ₜ−λ(p±Q))]u±,ₜ−u±,ₜ₋₁
           +.02 D bₜ aₜ [E(p)+E(p±Q)−E_axial(Q)].

Both earlier slices vanish. The bond expression comes from adding transported values of the neutral harmonic and differencing the charged wave. For Z=a+γηU the local action is Im(conj(Zₜ)Zₜ₋₁)/.2. Evaluate the signed current with both orientations of lengths 1,4,5,

    .1 Σⱼ j [wⱼ−γη eⱼ D bₜ(cos θ+cos(θ+Qjh))]
                  Im[exp(ipjh) conj(Zₜ(θ)) Zₜ(θ+Qjh)] .

Here h=.2/n and wⱼ and eⱼ are the free and interaction weights. Expand the quotient before taking the time average. The incident current may vary across fast phases even though it is spatially uniform. Use the free current at the same phase in the subtraction and in the reference quotient. At the initial plane cos θ=0, the contributions from opposite neighbors cancel in the incident change.

For the separate frequency calibration, a weak uniform orbit has fast coefficients e=(1,1+.04 f′₀,1+.04 f′₀,1). Linearization of a small neutral test signal of wavenumber 1 changes the four transfer entries by +.08 δ eₜ E_axial(1)D(λ(1))² for bias δ. Estimate the negative fractional derivative of the four-tick angle by opposite biases. In the standing wave the calibrated velocity change per unit γη adds the measured slope times the instantaneous free velocity times bₜ cos θ/eₜ. The pulse is thus expressed in units calibrated by a different mode without adjusting the grating experiment.
