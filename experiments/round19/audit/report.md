# How accurately must the bound-pair reference track the binding energy?

Both versions of the bound-pair clock amplify an independent reference error strongly. At spacing 1/128 an underestimate of the full reference magnitude by just over **1.164 × 10⁻¹⁰** of its value makes the neutral mode unstable. A single algebraic correction tied to the actual binding keeps the residual rest-frequency error below **8 × 10⁻¹⁰** over the binding perturbations tested at that spacing. These are different experiments. The first varies two parameters independently. The second imposes their relationship as a law.

## Independent computation of the reference

In the round 17 interactions and round 18 rotor models let $H$ denote the relative Hamiltonian, $U=8/h$ the attraction, $A=U/(2h^2)$ and $s=-E_0(0)>0$ the magnitude of the neutral ground energy. The squared-frequency operator is
$$
I+A(H+SI)+D_r
$$
with reference magnitude S, normally s. The extra rotor term $D_r$ is nonnegative and vanishes in the neutral sector. For the first model it is zero everywhere. All statements here use fixed hopping normalization and the strength-independent baseline one, unless otherwise specified.

The neutral zero-momentum problem has free hopping T with amplitude two on all six nearest-neighbor edges of the relative cubic lattice. Eliminating the eigenvector from $(s-T)f=Uf_0|0\rangle$ yields
$$
s=U\,S_0(s),\qquad S_0(s)=\sum_{j\ge0} M_{2j}s^{-2j},\qquad
M_{2j}=4^j {2j\choose j}\sum_{\ell=0}^j{j\choose\ell}^2{2\ell\choose\ell}.
$$
The moments count weighted closed paths. The positive and negative steps along each axis occur equally often. Counting the two multisets of j steps, interleaving them, and summing the squared binomial coefficients for two axes gives the formula. The series is decreasing and the root lies in $(U,U+12]$ for $U>12$. Since the hopping norm is 12, truncating at j = 70 bounds the neglected right side by $U(12/U)^{142}/(1-144/U^2)$. This also bounds the shift of the root. The truncation plus bisection bound is below $10^{-48}$ throughout our sweep, excluding decimal rounding. The script uses 62-digit decimal precision.

Differentiation gives $s'=S_0^2/(S_0-s S_0')$. This equals the probability of coincident sites from the eigenvalue derivative. The six neutral shifts $s-U$ and all six contact probabilities agree with the earlier independent finite-box eigensolver within $10^{-13}$ absolute. The 12 check values are embedded in run.py. The calculation needs no outside files.

## Exact offset tolerance

The bottom of the full squared-frequency spectrum occurs at the neutral rest mode. Replacing hopping amplitudes by two and each vector by its modulus can only reduce the underlying Hamiltonian expectation. For
$$
d=A(S-s)
$$
the minimum squared frequency is $1+d$. A negative value gives exponential growth. Zero leaves a marginal mode. On every differentiable branch with unperturbed positive frequency $\omega$, the new frequency is $\sqrt{\omega^2+d}$ and the velocity at unchanged momentum is multiplied by $\omega/\sqrt{\omega^2+d}$. Rest frequencies are smallest and their relative shifts largest in the neutral sector. The velocity multiplier reaches its limiting worst value as neutral momentum approaches zero.

Keeping every rest frequency and every nonzero group speed at fixed momentum within 1 percent of its original value therefore requires and suffices that
$$
\max(0.99^2-1,1/1.01^2-1)\le d\le\min(1.01^2-1,1/0.99^2-1).
$$
At $h=1/128$ this means $(S-s)/s$ between $-2.294\times10^{-12}$ and $+2.340\times10^{-12}$, or an absolute energy mismatch of about $2.35\times10^{-9}$ on the negative side. The fractional tolerance on the full positive reference shrinks as $h^4$ because $As\sim32/h^4$. These bounds compare with the same model's calibrated predictions. A constant squared-mass shift alone can leave a relativistic dispersion relation intact after recalibrating the rest frequency.

## Perturbing the actual attraction

For actual binding $U'$ with the nominal S and A held fixed, the minimum squared frequency is exactly $1+A(s(U)-s(U'))$. The inverse $U'=s'/S_0(s')$ here uses $s'$ as a target energy magnitude. At spacing 1/128 increasing U by one part in $10^8$ gives minimum squared frequency −84.8974. Decreasing U by that fraction gives 86.8974. The instability threshold is a fractional increase of $1.16418\times10^{-10}$. Across all sectors the operator change has norm $d_U=A|U'-U|$. Thus $d_U\le0.0197$ suffices for rest-frequency errors below 1 percent.

A binding change also modifies the eigenvector. For the isolated bound branch the eigenvalue gap is at least $\min(U,U')-12$. The norm of each directional derivative of H with respect to a dimensionless axial momentum is at most 2. The contact projector acting on the normalized bound state has orthogonal component of norm at most 1/2. Standard differentiation of the eigenvector equation on its orthogonal complement therefore bounds the change of each momentum derivative of energy by $2|U'-U|/(\min(U,U')-12)$. For $d_U<1$, each velocity component obeys
$$
|v_i'-v_i|\le |v_i|[(1-d_U)^{-1/2}-1]
+\frac{h\,d_U}{(\min(U,U')-12)\sqrt{1-d_U}} .
$$
This is an absolute bound. It avoids treating the ratio of two nearly vanishing velocities as an observable.

If instead S follows the actual binding, neutral rest frequency remains one. To isolate propagation we expanded the neutral squared dispersion in physical momentum. The coefficient of $k^2$ is
$$
c_{\mathrm{eff}}^2=\frac{U_{\mathrm{norm}}}{48}\left[s(U')-U'\frac{ds}{dU'}\right].
$$
Each axial hopping carries $\cos(hk_i/2)$. By cubic symmetry each contributes a third of the total hopping expectation $s-U' ds/dU'$, proving this curvature formula. At nominal spacing 1/128 a 1 percent stronger binding and unchanged time normalization give $c_{\mathrm{eff}}=0.995048$. Updating the normalization too gives 1.000011. This is a low-momentum dispersion parameter of the massive branch, not its group speed at zero momentum.

## Two ways to make the cancellation explicit

The moment equation gives
$$
s=U+24/U+288/U^3+8448/U^5+O(U^{-7}).
$$
At h = 1/128 the first two terms give minimum squared frequency −1.250063. Including the third gives 0.999937056. Including all four gives 0.99999999853. This last rule, applied to actual U with the corresponding normalization, keeps the rest and group-speed errors from the offset below $8\times10^{-10}$ relative to the exactly recalibrated model at every tested perturbation including ±1 percent. This is one shared algebraic rule. The underlying binding perturbation can still change sector splittings and the dispersion. As a storage control, rounding only the full reference to 24 binary significant bits gives −1.250063 at this spacing. Rounding only $s-U$ gives 0.999937056. This tests one rounding operation with other arithmetic held precise.

A second formulation keeps the energy manifestly positive. On an undirected bond $ij$ write the hopping as $-2\cos\theta_{ij}$ and let f be the strictly positive neutral ground vector. Then
$$
\langle g,(H+sI)g\rangle=
\sum_{\langle ij\rangle}\sum_{\sigma=\pm1}
\left|\sqrt{f_j/f_i}\,g_i-e^{i\sigma\theta_{ij}}\sqrt{f_i/f_j}\,g_j\right|^2.
$$
Indeed the diagonal coefficient at i is $2\sum_{j\sim i} f_j/f_i=s-U\delta_{i0}$ by the neutral equation. The cross terms reproduce the hopping. We checked 21 complex configurations on open relative cubes of side seven, using three attractions and seven harmonics with seeded random momenta and test vectors. The maximum relative energy difference was $3.2\times10^{-15}$ or less. A positive approximate profile used consistently on both ends of each bond preserves a neutral null vector of this spatial form, but changes its diagonal potential. This construction moves the required matching into the supplied profile. It supplies no microscopic mechanism for selecting the weights.

Run python3 run.py to regenerate results.json. All tests are deterministic.
