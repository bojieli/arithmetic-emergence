# Full nonlinear test of a resonant sum

The full field reproduces the early perturbative prediction of round 25. On a deliberately short ring the sum reaches amplitude 0.08215 from two inputs of 0.1. Transfer then reverses. Doubling the ring permits long wavelength instability and competing modes dominate in a seeded run, despite the same initial resonance.

## Model and preparation

Integrate the complex equation
$$
\ddot u=\Delta_x u+\Delta_z u-(1.2-0.1\log|u|^2)u
$$
on a periodic axial and internal grid, using second differences. These are the two active coordinates of the untwisted Gaussian reduction. The other two spatial coordinates keep their transverse Gaussian profiles. The simulation updates every site, including the pump and all internal harmonics, without filtering or external forcing. The internal spacing is $1/n^2$ and the period is $p=12n^2$. Axial spacing h is adjusted independently to achieve exact phase matching on N sites.

Write $\Omega=\sqrt{1.2}$ and let a mode of internal label r and axial index m have
$$
D=4h^{-2}\sin^2(\pi m/N)+4n^4\sin^2(\pi r/p),\qquad
\nu^2=D+2.3-\sqrt{2.3^2+4.8D},\qquad
v=\frac{0.1}{D-\nu^2+2\Omega\nu-0.1}.
$$
The positive low-branch frequency ν and its conjugate sideband v are from linearizing about $e^{-i\Omega t}$. Initialize the field and velocity from the value and time derivative at zero of
$$
e^{-i\Omega t}\left[1+\epsilon\sum_{(r,j)=(1,m),(2,-m)}
(X_{rj}+v_{rj}\bar X_{rj})\right],\qquad
X_{rj}=\exp[i(2\pi r z/p+2\pi j x/N-\nu_{rj}t)] ,
$$
where x,z are integer site indices. The desired output is the initially absent Fourier coefficient $(3,0)$, normalized by the number of sites. Seeded trials add independent random phases of fixed small magnitude to the initial displacement only.

Solving $\nu_{1,m}+\nu_{2,-m}=\nu_{3,0}$ with $m=1$ gives h = 0.51411680 for $(p,N)=(48,18)$ and 0.24873315 for $(192,37)$. This change from the nominal spacings 0.5 and 0.25 is intentional. The model has no shear coupling. These externally tuned input momenta and sidebands require knowledge of the chosen input labels.

## Weak response and subsequent depletion

On the finer matched grid the output amplitude at time 200 divided by $\epsilon^2$ is 5.82289 for $\epsilon=0.01$ and 5.83112 for 0.002. The quadratic forced calculation predicted 5.83147 because the matched axial Laplacian eigenvalue is identical. At 0.01 with both inputs axially uniform the normalized amplitude is 0.03060. Keeping h at 0.25 and m at one gives 5.73148. Near resonance a small mesh mismatch still produces a substantial finite-time signal.

For $\epsilon=0.1$ use the coarse grid through time 1000. Peak means the largest amplitude seen at five-unit sampling intervals.

|Preparation|Frequency mismatch|Peak time|Peak amplitude|Amplitude at 1000|
|---|---:|---:|---:|---:|
|Matched|0|605|0.082154|0.053107|
|h increased 1%|−0.00615|340|0.059892|0.059831|
|h increased 8%|−0.04490|630|0.013338|0.005754|
|Zero axial indices|−0.33897|680|0.002328|0.001863|

The finer matched grid reaches 0.082159 at time 615 over a 700-unit run. At $\epsilon=0.2$ on the coarse grid the peak is 0.15582 at time 260 and the amplitude falls to 0.03612 at time 500. The linear growth law cannot be extrapolated indefinitely. This is reversible transfer, with no demonstrated retention of a digital output.

## Energy and competing modes

With site averages denoted by brackets, set $P=|u|^2$ and K equal to the positive spatial Laplacian. The conserved quantities are
$$
E=\langle|\dot u|^2+\bar u K u+(1.3-0.1\log P)P\rangle,\qquad
Q=-2\operatorname{Im}\langle\bar u\dot u\rangle.
$$
At the clean coarse peak for $\epsilon=0.1$, the positive target carries **0.6600 percent of total displacement intensity**. The remaining intensity outside the pump and three conjugate pairs is $8.53\times10^{-7}$ per site, computed by Parseval subtraction. The inputs and their conjugates together retain 0.002732. A large signal relative to the small inputs can still be small relative to the pump.

A complementary diagnostic is the exact rotating-frame excess
$$
H=E-\Omega Q-0.1
=\langle|\dot u+i\Omega u|^2+\bar u K u+0.1(P-P\log P-1)\rangle .
$$
Expand the last term to second order about unit modulus at the instantaneous spatial mean phase $\theta$. For a Fourier pair $z_+,z_-$ with common D, the quadratic contribution is
$$
\sum_{\pm}(|\dot z_\pm+i\Omega z_\pm|^2+D|z_\pm|^2)
-0.1|z_++e^{2i\theta}\bar z_-|^2.
$$
At the same peak, H = 0.02405025, the output pair contributes 0.01990988 or 82.78% on this quadratic convention, and all three pairs account for 99.981% of H. These are approximate shares of a background-subtracted quantity. Nonlinear potential energy is not uniquely assignable to modes. In particular this percentage is not the fraction of total physical energy converted.

## Finite-size stability matters

With sitewise seed magnitude $10^{-4}$ the coarse matched peak changes by less than $10^{-7}$. Two $10^{-3}$ seeds change it by less than 0.000017. Both short matched grids exclude nonzero modes with $0<D<0.2$, the unstable interval of the pump. On doubling N from 18 to 36 and using $m=2$, the initial input wavenumbers and matching stay fixed but a neutral long wave enters this interval. With seed $10^{-4}$ the target peaks at 0.064997 at time 295, while the intensity outside the seven tracked modes is 0.06538 against 0.004225 in the positive target. This result is consistent with the linear instability. A few seeds do not establish statistical robustness or a sharp threshold.

## Reproduction

Run python3 run.py with a C++17 compiler. The script builds sim.cpp in a temporary directory. It uses a fourth-order symmetric composition of drift-kick-drift steps and a logarithm argument floor of $10^{-300}$. The default time steps are 0.05 on the coarse grid and 0.02 on the finer grid. Halving the coarse step changes the long matched peak by 0.0000171 and its time-1000 amplitude by 0.000160 or less. Across 18 runs the maximum sampled relative energy drift is below $1.23\times10^{-7}$ and charge drift below $3\times10^{-14}$. The saved argument arrays list n, N, m, h, input amplitude, seed magnitude, time step, duration and random seed. Q12 and Q3 denote the quadratic diagnostics above. The complete time series is sampled every five units.
