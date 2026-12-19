# R1245 | Coupling calculation

Set φ=exp(2πix/5), ψ=v(x)exp(2πiz/5), and write the ordinary and central real waves as A Re(φ exp(−iωt)) and G Re(ψ exp(−iνt)). Use the unperturbed total neutral field b=1−U. The exact onsite force moved to the left side is q M(q²)/2. Its expansion in departures from b gives b² M, the quadratic derivative bD and the cubic derivative E, where

    D(a,b) = a Mb + b Ma + M(ab)
    E(a,b,c) = a M(bc) + b M(ac) + c M(ab).

The homogeneous neutral residual does not enter the off-diagonal calculation. Denote label average by brackets. We need the coefficient of φ* at temporal frequency ω driven by φ, ψ and ψ*. Projection therefore uses 〈φ …〉. Define

    H(λ,Ω) = [−B∂²_r + λ b² − Ω²]⁻¹,  B=.95,
    I = 4ω ∫r²A² dr.

H acts on r times a radial envelope with zero inner value. For graph eigenspace projector Pλ, the cosine-minus-sine splitting is a sum of the following four terms.

1. The direct term is 〈φ E(φ,ψ,ψ*)〉 ∫r²A²G²dr / I.
2. The static term at each λ is −〈φ D(φ,Pλ D(ψ,ψ*))〉 ∫rbA² H(λ,0)[rbG²]dr / I.
3. The sum term is −〈φ D(ψ*,Pλ D(φ,ψ))〉 ∫rbAG H(λ,ω+ν)[rbAG]dr / I.
4. The difference term uses ψ and ψ* interchanged in the previous expression and frequency ω−ν.

The denominator includes the two real-wave factors 1/2 from G, conversion from squared frequency by 1/(2ω), and the factor two between off-diagonal coupling and standing-mode splitting. The spatially uniform neutral projection of the static term is excluded because its off-diagonal label factor vanishes. Symmetry under x reflection selects real standing modes. The difference term is substantial even though the difference frequency cannot emit into these graph sectors. For Gaussian, the four contributions in units of 10⁻³ are +.341, −.697, +.185, −.800. The cubic term alone gives the wrong sign.

[radial.py](radial.py) solves the second-order centered radial problem to r=224 with a cubic absorbing ramp over the outer 45% for open harmonics. Imaginary outgoing corrections in the full frozen calculation are below 3×10⁻¹⁰. Halving the step from .25 to .125 changes the splitting below 2.4×10⁻⁸. Local elimination instead takes b=1 and omits the Laplacian. The full result is sensitive to potential and detuning. Removing the mean potential from radial propagation changes ground splitting to +.000385 with an imaginary correction −.000387. This sensitivity limits predictive precision.

## Ordinary self-interaction

Write a and d for the slow forward and reverse complex amplitudes, with |a|²+|d|²=1 and initial (1,0). Omit a common phase. The follow-up model integrates

    i a′ = (Δ/2)d + (s|a|²+h|d|²)a
    i d′ = (Δ/2)a + (s|d|²+h|a|²)d.

Here Δ is the previous splitting. Put l=m₀², j=(1−cos(4π/5))/4, K=(2l+j)², J=∫r²A⁴dr, and R(λ,Ω)=∫rbA² H(λ,Ω)[rbA²]dr. Applying the same quadratic and cubic elimination to φ,φ,φ* with the identical pair symmetry factor gives

    2I s = [jJ − K R(j,2ω)]/2
    2I h = jJ − K R(j,0) − (2l)² R(0,2ω).

The static neutral contribution is a common shift. [spin.py](spin.py) uses these formulas and computes lag from −arg[(a+d)/(a−d)]. With real constants, conservation of Δ Re(a*d) + (s−h)(|a|²−|d|²)²/4 implies half conversion requires |s−h|/(2|Δ|)≤1. In the first term a* denotes conjugation. The Gaussian ratio is .630, ground 1.00011. The near equality for ground is within plausible modeling errors. It gives no reliable threshold prediction for a changing profile.

[track.py](track.py) repeats the native h=1 runs, recording the mean and both ordinary and central amplitudes at radii 1…48. Each amplitude is √[2(c²+s²+(ċ²+ṡ²)/m²)] in its respective modal projections. A centered 129-sample average is taken every 32 time units. Set the amplitudes to zero outside 48 and continue the mean departure as 1/r. Recompute the coupling coefficients with those real profiles at h=1 and interpolate in time. This procedure ignores radial phase gradients and local differences between the two ordinary standing envelopes.
