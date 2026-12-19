# An arithmetic phase bends a moving logarithmic Klein–Gordon packet

**Result.** On the bridge graph a single central Fourier character obeys a closed nonlinear magnetic equation. The sign of that character reverses the measured transverse displacement. A rectangle reads the same character through its signed product phase. The extra coordinate is internal. The construction specifies the logarithmic force and prepares a pure character. It supplies neither a dynamical electromagnetic field nor a general stability proof for particles.

## Exact graph reduction

Use integer base indices $(i,j,l)$ and $z\bmod p$. X increments i, Y increments j and adds i to z, and W increments l. The graph Laplacian is the sum of the six neighbor differences divided by $h^2$. Let $F(u)=(1-\log|u|^2)u$ with $F(0)=0$. For the complex field equation $φ_{tt}=Δ_h φ-F(φ)$ set

$$
φ(i,j,l,z,t)=e^{i_0 θ z}ψ(i,j,l,t),\quad θ=2π k/p,
$$

where $i_0=\sqrt{-1}$ distinguishes the imaginary unit from the index i. The same ansatz is imposed on initial velocity. The on-site law commutes with multiplication by a unit phase. X and W leave the phase unchanged, and the two Y neighbors acquire factors $U_i=e^{i_0 θ i}$ and its conjugate. Substitution gives the exact reduced equation with y second difference

$$
h^{-2}\big[U_iψ_{i,j+1,l}+\overline U_iψ_{i,j-1,l}-2ψ_{i,j,l}\big].
$$

Every reduced solution lifts, and every explicit leapfrog update preserves this sector. Integer translations in X and Y fail to commute by the phase $e^{i_0 θ}$. The directed rectangle X to power a, Y to power b, then their inverse paths in the same order, multiplies the central mode by $e^{i_0 θab}$. It resolves products only modulo $p/\gcd(p,k)$. This is an algebraic action on a field, distinct from letting the packet propagate in time.

The code checked 1,078 randomly populated local stencils including every character for p = 3, 5, 8 and found maximum acceleration discrepancy below $3\times10^{-14}$. Rectangle phases agreed within $9\times10^{-16}$. Mixed sectors need a separate treatment. At p = 11 the field $1+0.4e^{2πi_0 z/11}$ contains only characters 0,1, while F applied pointwise produces character 2 of magnitude 0.0800. Real scalar fields generally pair conjugate characters and need not satisfy the reduction.

## Physical scaling and an independent solution

Use physical position $(x,y,w)=h(i,j,l)$ and fix $B=θ/h^2$. The Y phase is then $e^{i_0 Bxh}$, so Taylor expansion gives the continuum operator

$$
Δ_B=\partial_x^2+(\partial_y+i_0 Bx)^2+\partial_w^2.
$$

All units are dimensionless in the chosen Klein–Gordon scaling. The principal value of θ fixes the weak-flux branch. At fixed nonzero k/p and decreasing h the physical field would diverge. Here $h=1/n$, $p=16n^2$ and k = 0, ±1 give B = 0, ±π/8. This changes the graph while keeping the continuum field fixed.

An exact standing solution on infinite continuum space provides a check independent of the moving-packet fit. In the gauge above take

$$
ψ=e^{i_0(ωt-Bxy/2)}
\exp[-(a(x^2+y^2)+w^2)/2],\quad
a=(1+\sqrt{1+B^2})/2,\quad ω^2=2a+2 .
$$

The phase changes the effective vector potential to $(-By/2,Bx/2,0)$. Its angular derivative annihilates the radial envelope. The planar quadratic coefficient cancels when $a^2-a=B^2/4$, and the constant term fixes ω. At B = π/8 the predicted frequency is 2.01850. Maximum discrete equation residual over the same 729 physical points fell from 0.18881 at h = 1/2 to 0.00019234 at h = 1/64, decreasing by factors 3.6 to 4.1 at each halving. The localized standing solution and the moving initial condition below are distinct.

## Moving initial data and a transverse moment law

Prepare the same boosted zero-field packet for every character, $γ=(1-v^2)^{-1/2}$,

$$
ψ_0=e^{-(γ^2x^2+y^2+w^2)/2}e^{-2i_0γvx},\qquad
\dot ψ_0=(γ^2vx+2i_0γ)ψ_0 .
$$

At B = 0 its exact continuum intensity center moves to x = vt. For nonzero B we can predict the initial sign without a particle approximation. Write $ρ=|ψ|^2$, $q=\operatorname{Im}(\bar ψ\dot ψ)$ and $D=(\partial_x,\partial_y+i_0 Bx,\partial_w)$. Let E be the integral of $e=|\dot ψ|^2+|Dψ|^2+(2-\log ρ)ρ$ and $Y_E=\int ye/E$. For regular localized continuum solutions direct differentiation gives $\partial_t e=2\nabla\cdot\operatorname{Re}(\dot{\bar ψ}Dψ)$. Translation symmetry in y conserves $P_y=\int\operatorname{Re}(\dot{\bar ψ}\partial_yψ)$, zero initially by parity. Consequently

$$
E\dot Y_E=-2P_y-2B\int xq.
$$

The charge continuity equation gives $\partial_t q=\nabla\cdot\operatorname{Im}(\bar ψ Dψ)$. Initially $\int xq=0$ and its derivative equals v times total charge Q. Thus $\ddot Y_E(0)=-2BvQ/E$. The sign depends on the chosen positive time phase and oriented rectangle. The formula compares a charge moment with an energy moment, neither of which is the intensity center. It is a continuum identity, not an exact lattice identity.

## Measured propagation

At v = 0.4, t = 6 and time step h/5, intensity centroids and the independent energy-moment check were as follows. The predicted energy moment integrates the simulated charge dipole by trapezoids with the continuum law. This checks a dynamical constraint, not a parameter-free forecast of the entire trajectory.

|h|p|neutral X|X for k = 1|Y for k = 1|Y for k = −1|energy Y for k = 1|moment prediction|
|---|---:|---:|---:|---:|---:|---:|---:|
|1/2|64|2.1451|1.8402|−0.9451|0.9451|−0.8966|−0.9673|
|1/3|144|2.2932|1.9395|−1.0307|1.0307|−0.9814|−1.0135|
|1/4|256|2.3411|1.9696|−1.0599|1.0599|−1.0101|−1.0282|

Neutral transverse motion was below $10^{-12}$. At h = 1/3, reversing v at fixed k reversed Y, and suppressing v gave zero transverse displacement. At that resolution the respective displacements at B = π/16, π/8 and π/4 were −0.556, −1.031 and −1.542. Reflection in y relates opposite sectors for these initial data, so they are symmetry checks rather than independent evidence. The dimensionless RMS intensity radius at h = 1/4 was 1.184 for k = 1 and 1.166 for k = 0. The energy-moment residual decreases from 0.07075 through 0.03201 to 0.01811. The neutral displacement still differs from 2.4 by 0.059 at the finest resolution. The sign is much more secure than the last digits.

## Numerical protocol

Run python3 run.py with a C++17 compiler. It compiles in a temporary directory. Each experiment evolves a full three-dimensional reduced field, with no imposed Gaussian profile after initialization. A centered leapfrog recurrence starts with the second-order Taylor value for the previous time slice. The cube covers [−8,8] on all three axes with zero exterior values. Enlarging the half-width to 10 at h = 1/3 changed Y by less than $10^{-9}$. Halving the time step at h = 1/4 changed Y by 0.00257. The logarithm uses a density floor of $10^{-300}$. Edge energies are split equally between endpoints and assigned wholly to the interior at exterior links. Energies and charges are per central copy. Across all 16 runs the maximum relative sampled energy drift was 0.000159. Charge was unchanged to the 13 significant figures saved. These diagnostics support finite-time propagation, with no claim of asymptotic orbital stability, backreaction, or experimental confirmation.

In results.json, n is inverse spacing, sub is the number of steps per h, L the box half-width, M the integrated intensity, X and Y its centroids, Xq the charge centroid, Ye the energy centroid, Ypred the integrated moment prediction and sigma the three-dimensional RMS radius about the intensity centroid. The run order and all input parameters appear in run.py.
