# R781 · A three-dimensional audit of R780

**The long-wave bound holds for every direction of a connected periodic 3D material with positive, fixed, label-dependent bonds.** It survives anisotropy, correlations and noncommuting tensor responses. All three corrected N=64 maps in [R739](../../round739/aligned/report.md) give a cap below .04552 at any spacing and .00598 at the actual spacing and unit vacuum amplitude. Finite wave number can violate the long-wave cap substantially. I found no counterexample within [R780](../../round780/bound/report.md)'s hypotheses.

## Independent proof without diagonalizing the graph

Let e denote an imposed macroscopic spatial gradient and u a periodic scalar corrector per label. Average over all sites and labels. For nearest spatial bonds use the three forward differences D, positive diagonal bond tensor b and gradient lift Ee repeating e over labels and sites. The same argument applies to a connected finite periodic network with other edge offsets via their affine extension E. Assume its winding directions span space, each label's bond graph is connected, inertia is uniform, the fixed internal Laplacian M is connected, and the background amplitude ρ>0 multiplies M by ρ². We take the long-wave limit at fixed h and ρ. Define t=(hρ)².

    eᵀK(t)e = min_u ⟨ (Ee+Du)ᵀ b(Ee+Du) + t uᵀMu ⟩.

Set each label's spatial mean to zero. This leaves the gradient term unchanged and removes a nonnegative graph penalty without cross terms. Let u₀,uₜ,u∞ minimize at zero, at t, and with the constraint Mu∞=0 respectively. A=K(0) averages independently homogenized label tensors. B=K(∞) homogenizes the label-averaged bonds. In 3D the one-dimensional harmonic formula generally fails. A is an endpoint of the acoustic branch as t→0 after k→0. At exactly t=0 the labels have separate zero modes.

Fix e and use a=eᵀAe, k=eᵀKe, b∞=eᵀBe. Equip correctors with the inner product H=DᵀbD. Put y=u∞−u₀ and z=uₜ−u₀. Completion of squares gives ‖y‖²_H=b∞−a and k−a=‖z‖²_H+t⟨uₜ,Muₜ⟩. Testing stationarity against y−z gives

    (z,y)_H = k−a,     t k′ = k−a−‖z‖²_H.

Cauchy–Schwarz gives t k′ ≤ (k−a)(b∞−k)/(b∞−a). When the endpoints coincide the derivative vanishes. Maximizing after division by k gives α=t k′/k ≤ (√b∞−√a)/(√b∞+√a). The logarithmic sensitivity of the phase speed is α. Equality in the first bound requires collinearity of z and y. Equality in the global cap also requires k=√(a b∞).

There is a simultaneous tensor bound. Write Y,Z for the maps taking e to y,z. Stationarity for uₜ(e) tested against u∞(f)−uₜ(f) for arbitrary f gives ZᵀHY=K−A. Project Z onto the H-span of Y. The resulting nonnegative Gram remainder yields

    0 ⪯ tK′ ⪯ (K−A) − (K−A)(B−A)†(K−A).

The dagger handles directions with zero response. No common eigenbasis is needed. In particular tK′⪯mK with m=(√r−1)/(√r+1) and r the largest generalized eigenvalue of (B,A). For a fixed path tangent w the acoustic travel-time density is √(wᵀK⁻¹w). Its negative logarithmic derivative is the phase-speed α at e=K⁻¹w, also bounded by m. This controls a local first-order travel-time coefficient in slowly varying backgrounds. It does not bound every deflection angle in an arbitrary lens geometry, every group speed or every signal front.

## Attempts to break the result

[stress.py](stress.py) checks the matrix inequality in 100 random periodic 2×2×3 media with four labels, fully varying lognormal bonds and unequal graph edges at 21 t values each. No violations. The largest normalized endpoint commutator is .0671. The largest observed α is .2766, and the largest α relative to the individual cap is .875. The narrower numerical cap .15509 applies to the specified R780 bond lists.

For a saturating example take two labels, two axial layers with opposite bond orders (a,b) and (b,a), and a unit internal odd eigenvalue. The common and odd correctors separate. Only one odd degree contributes. For A=2ab/(a+b), B=(a+b)/2 the result is K=A+(B−A)t/(4B+t). At a=.45², b=1.45² and t=4√(AB)=2.61 the measured logarithmic derivative .277008310253 matches the cap .277008310249. Uniform transverse bonds extend this example to a connected three-dimensional material. Letting the contrast diverge makes the cap approach one.

For a counterexample **outside the long-wave limit**, keep those label stiffnesses spatially constant with no exchange of their positions. Now A=B=(a+b)/2 and the acoustic cap is zero. At dimensionless k put d=4 sin²(k/2). The lower squared frequency in lattice units is

    λ₋ = B d + [t−√(t²+(a−b)² d²)]/2.

At t=1 the fractional speed sensitivity t∂ₜλ₋/λ₋ is .39509 at k=.8, .007884 at .1 and .0000783 at .01. Mode mixing at finite wavelength evades the zero cap. A separate limitation is the assumed background-independent stiffness. Even a uniform b proportional to ρ⁴ has speed sensitivity two and lies outside the fixed-bond proof.

## Corrected 3D maps

On every R739 bond the labels see a permutation of the same 125-entry list. Thus B=.9495 I exactly. A constant divergence-free flux per direction in the dual cell gives A⪰I/mean(1/b)=.5080384924 I, independent of sample, size or spatial correlations. The resulting analytic bound .155084 applies to all nine maps, including N=128 and 192. This bound is rounded outward.

For tighter bounds [maps.py](maps.py) reads the archived R733 maps with the R739 axis reversal, checks primitive neighbors away from seams and verifies both R739 stiffness tables. All three N=64 samples use all 125 labels and all three imposed coordinate gradients. The spatial seams are periodic exactly as for the original solver. For each label separately, twelve projected gradient steps give trial periodic potentials P and gradients e+DP. Project the trial flux b(e+DP) onto divergence-free fields by subtracting its Fourier gradient part, obtaining q. For any e, the primal and dual bounds averaged over the label and site are

    eᵀLe = 2⟨e·q⟩ − ⟨qᵀb⁻¹q⟩ ≤ eᵀAe ≤ ⟨(e+DP)ᵀb(e+DP)⟩ = eᵀUe.

Both trials depend linearly on e. The bounds include off-diagonal entries through the Gram matrices. Maximum absolute flux divergence is below 9×10⁻¹⁶. Since M=L_graph/8⪯I for this four-edge graph, the same trial gives K(t)−A⪯U−L+t⟨PᵀP⟩. Let δ be the largest eigenvalue of this upper bound. The inequality tK′⪯K−A then yields α≤δ/(λ_min(L)+δ).

| Seed | Enclosing speed interval at t→0 | Any-spacing cap | Unit ρ, h=20/64 cap |
|---|---:|---:|---:|
|7330|.889601–.889651|.045505|.005979|
|7331|.889595–.889682|.045508|.005964|
|7332|.889576–.889674|.045519|.005952|

Values are rounded outward from double precision. Variational inequalities hold for exact arithmetic, and no interval arithmetic certification was performed. The right column is an upper bound rather than an estimated response. The N=64 bounds do not extrapolate to larger maps. R739 measured two massive modes at finite wave number in a box of side 20. Its dispersion measurements cannot directly demonstrate this neutral acoustic result. Here the cell is repeated periodically and the wavelength tends to infinity relative to the cell.

See [protocol](protocol.md), stress tests (`stress.txt`) and actual map matrices (`actual.txt`). Replay with `sh replay.sh` in this directory. CPU only.
