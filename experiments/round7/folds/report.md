# A finite-width probe distinguishes folds with identical point transit

**Result.** The common point-particle transit is 56.8265. At width one, the same local kink preparation crosses the three static backgrounds in approximately 57.000, 57.508 and 59.424 time units. Changing the preparation can even reverse the sign of the shift. This is an example of distinguishing a specified family of backgrounds with a calibrated probe. One transit does not reconstruct an arbitrary geometry.

## Exact point null and source support

On the whole numerical interval, including the exterior of the measured path, use

$$
ds^2=-N_k^2dt^2+dx^2,\quad N_k=e^{-g},\quad
g=0.14-0.055\cos\theta+0.008\sin^3\theta,\qquad
\theta=2\pi k(x+12)/24,\quad k=1,2,4 .
$$

These periodic profiles are supported by positive static sources under the stipulated equation $\rho=0.45^2g-0.35^2g''$, $I=\rho/N_k$. Indeed $|\sin^3\theta|\le2(1-\cos\theta)$ gives $g\ge0.085$. The angular second derivative of the last term is $0.024(2\sin\theta-3\sin^3\theta)$, bounded in magnitude by 0.024. Thus $|g''|\le0.079(\pi/3)^2$ and $\rho>0.0065$. This verifies support within the chosen source model. The metric is held fixed while the kink crosses it.

Launch at $x=-12$ with local velocity $v=0.4$ and observe arrival at $+12$. Set $\gamma=(1-v^2)^{-1/2}$ and $e=e^{-0.085}\gamma$. Each point transit is the integral of $1/(N_k\sqrt{1-(N_k/e)^2})$. A change of variable to $\theta$ gives the same period average for every integer fold. This holds for any positive launch velocity below one, since the maximum lapse is at the endpoints. The numerical check uses 16,384 midpoint samples.

## Extended probe and resolution

Use the normalized minimally coupled sine-Gordon equation and conserved energy

$$
u_{tt}=N_k\partial_x(N_k u_x)-N_k^2\ell^{-2}\sin u,
\quad E=\ell\int\left[\frac{u_t^2}{2N_k}+\frac{N_k u_x^2}{2}
+\frac{N_k}{\ell^2}(1-\cos u)\right]dx .
$$

Prepare $u=4\arctan\exp[A(x+12)/\ell]$, $A=\gamma$, and $u_t=-vN_k(x)u_x$. This holds the local velocity and field profile fixed across backgrounds. The launch energy can differ because the lapse varies over the kink.

Run `python3 run.py` with a C++17 compiler. The embedded solver writes `results.json` via the Python driver. It uses centered spatial fluxes with midpoint lapse, a Taylor start, leapfrog step $h/2$ and fixed vacuum endpoints at $\pm48$. The geometry continues periodically while the field has vacuum boundary values. The $u=\pi$ crossing and its arrival time are linearly interpolated. The reference calculation uses $h=\ell/m$, $m=8,16,32,64$.

| Width | Folds | Transit | Shift from point | Initial energy |
|---:|---:|---:|---:|---:|
| 1 | 1 | 56.9999 | +0.1734 | 8.0072 |
| 1 | 2 | 57.5085 | +0.6820 | 7.9786 |
| 1 | 4 | 59.4244 | +2.5979 | 7.8890 |
| 0.5 | 1 | 56.8700 | +0.0435 | 8.0148 |
| 0.5 | 2 | 56.9997 | +0.1732 | 8.0072 |
| 0.5 | 4 | 57.5080 | +0.6815 | 7.9786 |

The table uses $(4T_{64}-T_{32})/3$ and the same extrapolation for energy. The last three meshes give orders between 2.0015 and 2.0020. Replacing the two finest meshes by the preceding pair changes times by less than 0.000004, an empirical sensitivity estimate. The maximum sampled relative energy drift at $m=64$ was below $1.5\times10^{-7}$, sampling every $\ell$ time units and at arrival. Enlarging the domain to $\pm80$ for width one at $m=32$ produced no difference to the recorded precision. The smallest same-width pairwise split, 0.130, is well resolved.

The changes of variables $\xi=k(x+12)$ and $\tau=kt$ transform the field equation to the one-fold profile with effective width $k\ell$ over $k$ periods. The near agreement at matching $k\ell$ is consistent with similar mean travel times per rescaled period. Exact agreement would require the kink to repeat its internal state each period.

## Preparation controls

Holding *coordinate* velocity fixed across the pulse instead of local velocity, with the same center launch, shortened the width-one transits by about 0.041, 0.161 and 0.624 at $m=32$. The ordering persisted.

For a separate width-one control, retain local velocity 0.4 and adjust $A$ to equalize the continuum launch energy to the point value $8e=8.01743$. The code bisects the following expression, using midpoint integration in $s$ from $-20$ to $20$,

$$
E_0(A)=2[(1+v^2)A+1/A]\int N_k(-12+\ell s/A)\operatorname{sech}^2s\,ds.
$$

For $k=1,2,4$ the respective slopes were 1.0995, 1.1206 and 1.1743. At $m=32,64$ the extrapolated energies agreed with the target within $10^{-7}$. The corresponding extrapolated shifts became **−0.069, −0.179 and +0.078**. This control changes the shape and may excite radiation. Its results demonstrate sensitivity to launch conditions. Neither the sign nor ordering of a single delay is an intrinsic label of a fold.
