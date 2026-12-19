# What would make clocks, rulers and light agree?

The graph permits universal acceleration of initially resting gapped waves and the full first-order Schwarzschild deflection of a neutral wave. **Joint agreement requires a chosen ratio of two independent responses.** If every mode must have the same soft charge per unit energy at every momentum, light bends by half the required amount. Removing the arithmetic twist leaves this distinction intact.

These results use Hamiltonian dispersion and a slow static exterior. No Lorentz transformation or geodesic trajectory is imposed. The effective metric is inferred from clock rates and wave motion. A material ruler, a self-consistent compact source and an evolving metric remain untested.

## A positive local Hamiltonian

On the cubic graph with five labels the Y step increments the label by x modulo five. In each direction let U be the step, V=U⁵ and f(V) the seven-point Lagrange interpolation at 1/5 using powers −3 through 3. Write z=2−V−V†. The two operators are

$$
L_m=\sum_U(2-U f(V)^\dagger-f(V)U^\dagger),\qquad L_g=\sum_U z/25 .
$$

They commute since the fifth shifts are central. The mass operator gives some branches nonzero frequency at zero reduced momentum. It leaves the constant mode free.

The mass energy is a sum of local squares. Use row operators U−f(V) and √cⱼ(1−V)ʲ for j=4,5,6. The gradient row is (1−V)/5. Indeed matching the Laurent coefficients in rational arithmetic gives

$$
1-|f(V)|^2=\frac{924}{1953125}z^4+
\frac{14784}{244140625}z^5+
\frac{60984}{6103515625}z^6 .
$$

Adding |U−f(V)|² gives the desired mass operator. Let mᵢ and gᵢ be sums of squared row outputs at vertex i. For functions A,B,C of tᵢ=tanh qᵢ, vanishing at zero, take

$$
H=\tfrac12\sum_i [e^{2A_i}p_i^2+e^{2B_i}m_i(q)+e^{2C_i}g_i(q)].
$$

Unless indicated take A=at, B=bt, C=ct. Nonnegative energy, graph covariance and constant vacua hold for all these choices. The placement of the local energy is a modeling choice that can affect higher derivatives in a varying background.

On a periodic 10×3×3 spatial graph with five labels, both twists on and off, the square identity held within 4.45×10⁻¹⁶. Finite variations of the local energy at three uniform backgrounds matched the predicted curvature within 5.39×10⁻¹⁰.

## Clock, speed and spatial scale

At a uniform background s every row output vanishes. Thus for simultaneous eigenvalues M(k),G(k) the exact linearized frequency satisfies

$$
E_s(k)^2=N(s)^2 M(k)+v(s)^2G(k),\qquad N=e^{A+B},\quad v=e^{A+C}.
$$

This frequency is energy at unit wave action. The interpolant removes momentum dependence of M through sixth order. Near each folded rest point M=m²+O(|k|⁷) and G=|k|²+O(|k|⁴). All gapped rest clocks read N times their original frequency. The acoustic speed is v.

A candidate length scale S=N/v=e^{B−C} makes the leading dispersion equal to N times the vacuum dispersion at momentum k/S. A neutral wave travels a coordinate distance proportional to 1/S over a fixed number of rest-clock cycles. This provides a wave-and-clock test of lengths. It does not establish the response of a bound object.

Put α=a+b and β=a+c. The fractional frequency derivative at s=0, or soft charge per unit energy, is

$$
Q(k)=\alpha+(\beta-\alpha)\frac{G(k)}{M(k)+G(k)} .
$$

For an initially resting packet Hamilton's equations give k̇=−m∇N and acceleration −v²∇log N independent of the band. This assumes slow variation across the wave packet and neglects mode changes.

The leading static neutral energy is e^{2C}|∇s|²/2. The higher-order mass rows acting on a smooth background begin at fourth or higher derivatives. In this approximation χ=∫₀ˢ exp(C(tanh u))du is harmonic outside the source. Assume an attractive monopole and α≠0. Normalize the weak potential by rest acceleration, Φ=αχ=−μ/r. The value of μ is a source assumption here.

Let d=β/α. To first order N=1+Φ, S=1−(d−1)Φ and v=1+dΦ. The corresponding isotropic line element would be −N²dt²+S²dx². Its spatial Ricci tensor at linear order is (d−1)(∂ᵢ∂ⱼΦ+δᵢⱼ∇²Φ), allowing nonzero tidal curvature even with a harmonic potential. The neutral Hamiltonian v|k| gives a first-order transverse impulse along a straight incident path. Integrating at impact parameter b₀ gives inward angle 2dμ/b₀.

* Equal charge per unit energy at every momentum forces β=α. There is no first-order change of S. The angle is 2μ/b₀.
* Common low-momentum clock and ruler behavior permits β=2α. Then S=1−Φ and the angle is 4μ/b₀. The charge in Newtonian units tends to 1+|k|²/(m²+|k|²). The momentum term is the spatial stress contribution. It gives light one additional unit.

## Exact finite-momentum rescaling fails

A universal clock and length rescaling would require Eₛ(k)=N(s)E₀(k/S(s)). The fractional derivative discrepancy is

$$
(\beta-\alpha)\frac{G-\tfrac12 k\cdot\nabla_k(M+G)}{M+G}.
$$

For β≠α it cannot vanish throughout any open interval on a neutral axis. The identity 2G=k(M′+G′) would extend by analyticity. Subtracting the same identity shifted by the common period 2π forces M′+G′=0, hence G=0. Changing a finite-range stencil can delay the disagreement.

At α=1, β=2 the axial acoustic discrepancy at k=.16 was .04270 and at .01 it was .00020834. The acoustic error is second order in k and the gapped error fourth order. Replacing G by Σ(z+z²/12+z³/90)/25 gave sixth and eighth order on the tested central branches. The latter order drops to seven on the worst folded branches because nonzero aliases can retain an odd seventh-order interpolation term. All 625 folded branches were tested along (1,2,3). Removing the twist changed one zero mode into five and left the leading error orders intact. Central analytic derivatives agreed with independent frequency differences within 1.16×10⁻¹². Error orders near roundoff use direct analytic expressions.

A separate integration used the exact neutral dispersion in Hamilton's equations. For axial incidence the transverse curvature ∂²E/∂kᵧ²=1/E and vacuum group speed vₓ yield angle coefficient 2Q(k)/vₓ² at α=1. Integrating from −2000 to +2000 impact distances and extrapolating in signed μ/b₀ agreed within 5.77×10⁻⁷. At β=2 the original stencil yielded 4.6130 at k=.16 and 4.0025 at .01. The improved stencil yielded 3.9337 and 3.9999995. This is geometrical optics in a prescribed exterior, with the wavelength taken short compared with the impact distance.

## Beyond first order

At α=1 take A=(d−c)t+h t², B=(1−d+c)t−h t² and C=ct. Then Φ=χ=s+c s²/2+O(s³). With d=2,

$$
N=1+\Phi+(1-c)\Phi^2/2+\cdots,\qquad
S=1-\Phi+[(1+c)/2-h]\Phi^2+\cdots .
$$

The isotropic Schwarzschild comparison uses N=(1+Φ/2)/(1−Φ/2), S=(1−Φ/2)². Its quadratic coefficients are 1/2 and 1/4. For linear functions of t, h=0, matching the lapse requires c=0 while matching the spatial scale requires c=−1/2.

The optical index is n=1/v. With x=μ/b₀ and u=b₀/r, conservation of energy and angular momentum gives

$$
\Delta=2\int_0^{u_*}\frac{du}{\sqrt{n(u)^2-u^2}}-\pi,\qquad u_*=n(u_*).
$$

The substitution u/n=sin θ removes the turning-point singularity. Expanding gives

$$
\Delta=2d x+\pi(d^2+dc/2-h)x^2+O(x^3).
$$

Quadrature at x=2⁻⁶ through 2⁻¹³ recovered both coefficients within .00021. Equal charge with c=0 gave 2 and π. Full first-order bending with c=h=0 gave 4 and 4π. Setting c=−1/4 and h=0 fits 15π/4 but gives lapse and spatial coefficients .625 and .375. Fitting deflection alone misses two failures. With c=0 and h=1/4 all three second-order targets are met by design.

## Which assumptions select a law?

The homogeneous quadratic scalar action in the original fluctuation amplitude has kinetic, gradient and mass coefficients exp(−2A), exp(2C), exp(2B). Relative to minimal coupling in the candidate metric these are Z times S³/N, NS and NS³, where

$$
Z=\exp(-A-2B+3C).
$$

If this particular amplitude normalization must remain minimal to first order, Z′=0 requires 2c=2α−β. Full weak bending then gives c=0 and selects a=2α, b=−α. The normalization changes under a field redefinition. Uniform spectral tests alone cannot impose it.

One can even prescribe the entire static Schwarzschild comparison locally. Take α=1 and impose Z=1. Then e^C=√(NS), hence dΦ/ds=√(1−Φ²/4) and Φ=2sin(s/2). Evaluate the desired N,S at that Φ and choose

$$
A=(\log N-3\log S)/2,\qquad B=(\log N+3\log S)/2,\qquad
C=(\log N+\log S)/2 .
$$

These are smooth functions of tanh s in the weak neighborhood via s=arctanh(t). They can be extended outside it by smoothly cutting off the logarithms before any singularity. The constructed optical angles matched an independent Schwarzschild integral within 9.72×10⁻¹⁷. This agreement checks implementation of an inserted target. Derivatives of the background in the full fluctuation equations, finite-lattice corrections, moving sources and dynamical gravity are outside the matching argument.

The arithmetic graph supplies commuting fifth shifts and a gapped spectrum. Interpolation supplies common momentum curvature. The independent functions A,B,C determine the changes in clocks and lengths. Neither full bending nor a spatial metric follows from arithmetic alone.

## Replay

Use the remote.sh wrapper with Bash to stage source files and run numerical work on a single cloudml CPU thread with Python and NumPy. The primary design is protocol.md, with follow-ups in match.md, rays.md and aliases.md. The output files include numerical records and source and result digests.
