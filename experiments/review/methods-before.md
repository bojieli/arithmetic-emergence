---
title: Maxwell echoes and invariant counts
subtitle: Derivation, numerical checks and limits of the inverse problem
lang: en
---

# What was simulated

The starting point is the static product spacetime on page 1 of [the preprint, version 1](https://zenodo.org/records/24616012). The numerical study solves the source-free initial-value problem with prescribed compact data. It is not a simulation of the preparation apparatus, the dynamical cosmology later in that paper, or an Einstein–Maxwell solution. The localized test field need not itself be null. A requirement that all allowed disturbances remain everywhere null would define a different experiment.

Write $\tau=ct/R$, $u=\tau/\pi=t/T$, $T=\pi R/c$. Use the unit sphere of quaternions, quotiented by a finite subgroup $\Gamma$ acting on the left. Use the oriented left-invariant frame $e_j(x)=x i_j$ for the three imaginary units and the same symbols for directional derivatives. Let $C=R\,\mathrm{curl}$ and $\mathcal B=cB$ in physical units. The perturbations obey
$$
\partial_\tau E=C\mathcal B,\qquad \partial_\tau\mathcal B=-CE .
$$
The background is exactly subtracted. Choose the same base point o in local coordinates. For each of three independent runs with $j=1,2,3$, use
$$
E_j(0)=C^2(h e_j),\quad \mathcal B_j(0)=0,\qquad
h(s)=\begin{cases}\cos^{2m}(Ls/2)&0\le s<\pi/L,\\0&\text{otherwise},\end{cases}
$$
where s is distance from o divided by R, $m=6,L=80$. Double curl enforces zero divergence. The bump has eleven continuous derivatives at its edge before taking curls. Its radius is smaller than half the smallest separation between copies, $\pi/60$ being the smallest injectivity radius in this set of models. Thus the same data can be specified in one local ball without knowing how space is identified. The individual preparations use the canonical oriented frame, which can be built locally from the round geometry and a choice of handedness and triad at o.

Record $E(\tau)=\sum_j\langle e_j,E_j(\tau,o)\rangle/N$ and analogously $B'(\tau)$ from $\mathcal B_j$. The common normalization $N=12+3mL^2$ gives $E(0)=1$. This is a signed trace of three experiments. The magnetic statistic is not a magnetic energy. A return in this signal need not track the same parcel of energy. Propagation uses $E_j(\tau)=\cos(\tau C)E_j(0)$ and $\mathcal B_j(\tau)=-\sin(\tau C)E_j(0)$.

# Spectral route

For related sphere spectra see [Bär, The curl operator on odd-dimensional manifolds](https://arxiv.org/abs/1702.02044). Here is a derivation of the specific observable. On frame components let $D_{ij}=\sum_a\epsilon_{iaj}e_a$. Then $C=D-2I$, $\Delta=\sum e_a^2$, and
$$
D^2=\mathrm{grad}\,\mathrm{div}+2D-\Delta I.
$$
These follow by expanding derivatives and using $[e_i,e_j]=2\sum_k\epsilon_{ijk}e_k$. The scalar Laplacian commutes with each frame derivative. On a scalar shell with eigenvalue $1-k^2$ of $\Delta$, divergence-free components obey $(C+1)^2=k^2$. The longitudinal sector has zero curl. Hence the contributing branches have curl $k-1$ and $-k-1$. The **partial trace over the three frame indices** of C is $-6I$ and that of $C^2$ is $(2k^2+10)I$. Solving these two moment equations gives trace weights $(k-2)/k$ and $(k+2)/k$ on the respective nonzero branches. At $k=1$ ignore the zero branch. All formulas multiply its formal weight by zero. The initial trace is $(12-2\Delta)h(o)=N$.

A radial scalar eigenfunction is $\chi_k(s)=\sin(ks)/\sin s$, verified by applying $\partial_s^2+2\cot(s)\partial_s$. The sine expansion of $h(s)\sin s$ gives
$$
b_k=\frac2\pi\int_0^\pi h(s)\sin s\sin(ks)\,ds,\qquad
S_k=\sum_{\gamma\in\Gamma}\chi_k(\theta_\gamma),\quad
\theta_\gamma=\arccos\operatorname{Re}\gamma .
$$
The limiting character values are k and $(-1)^{k-1}k$ at 0 and $\pi$. Lifting a single quotient bump gives a sum over copies. The scalar shell evaluated at o is $b_k S_k$. In code $b_k=[I((k-1)/L)-I((k+1)/L)]/L$ with
$$
I(x)=\frac{\binom{2m}m}{4^m}\frac{\sin\pi x}{\pi x}
\prod_{j=1}^m\frac{j^2}{j^2-x^2}.
$$
This follows by the finite cosine expansion of the bump, or integration by parts. At nonnegative integers use $I(j)=4^{-m}\binom{2m}{m+j}$ with out-of-range values zero.

Put $a_k^\pm=(k\pm1)^2(k\pm2)$. Writing both outputs together,
$$
N(E+iB')=\sum_{k\ge1}\frac{b_k S_k}{k}
\left[a_k^- e^{-i(k-1)\tau}+a_k^+ e^{i(k+1)\tau}\right].
$$
This is the spectral solver in echo.py. At $\tau=\pi$ both factors equal the antipodal parity $(-1)^{k-1}$. This also proves a full return of the perturbation on the quotients containing the antipode and transfer to the antipode on the cover.

# Time route and the comparison spaces

A second evaluation avoids truncating a mode sum. For each angle $\theta$ set $v(s)=h(s)\sin s$, extending h evenly and periodically. Use
$$
J(\tau)=\frac{1}{2\sin\theta}\int_{\theta-\tau}^{\theta+\tau}v(s)\,ds.
$$
At 0 and $\pi$ use $v(\tau)$ and $-v(\tau+\pi)$ respectively. Integrating the sine series gives $J=\sum b_k\chi_k(\theta)\sin(k\tau)/k$. The contribution of a single copy is
$$
N(E+iB')=e^{i\tau}\left[2(5J'-J''')+2i(2J-4J'')\right].
$$
The code differentiates v analytically and integrates the finite trigonometric polynomial in its support. This compact expression is used for the CSV. It agrees with the spectral sum algebraically, so the numerical comparison checks the implementation and truncation rather than independently verifying the underlying physical premises. At $\tau=\pi/2$ the rotation puts the highest-derivative term in the magnetic channel. This is the origin of the electric blind spot.

The cover has only the identity. The projective quotient adds the antipode. The Poincaré quotient uses the binary icosahedral group. The code checks a realization by 120 unit quaternions for closure and enumerates their real parts. The equal-volume prism control uses the binary dihedral group generated by $\exp(i\pi/30)$ and j. Its cyclic subgroup contributes 60 angles folded to $[0,\pi]$, with the other 60 elements at $\pi/2$. Both order-120 quotients have volume $2\pi^2R^3/120$.

# Inverting the detector

Remove the rotation and take the real part $P=E\cos\tau+B'\sin\tau$. Its kth cosine coefficient is $2b_k(k^2+5)S_k/N$. The decoder in spectrum.py uses 24,000 equally spaced samples over one full covering period, omitting the duplicate endpoint. It divides by this known transfer coefficient. Since $S_1=|\Gamma|$, the lowest coefficient determines the order. No travel-time bins or candidate group orders enter this calculation. It assumes the round left-quotient family, pulse profile, local calibration, time scale and full record.

Why is $S_k/|\Gamma|$ an integer? In the defining complex two-dimensional representation the eigenvalues are $e^{\pm i\theta}$. On degree $k-1$ homogeneous polynomials, summing the eigenvalues of all monomials gives $\chi_k(\theta)$. Averaging the group action is an idempotent projection onto invariant polynomials. Its trace is their dimension. These counts refer to a scalar representation extracted from a vector response. They are not the full Maxwell eigenvalue multiplicities.

For the Poincaré group the generating function of the counts is
$$
H(z)=\frac1{120}\sum_{\gamma}\frac{1}{1-2z\cos\theta_\gamma+z^2}
=\frac{1+z^{30}}{(1-z^{12})(1-z^{20})}
=\frac{1-z^{60}}{(1-z^{12})(1-z^{20})(1-z^{30})}.
$$
The first equality follows by summing the characters. The second is the expression on page 6 of the preprint and follows by collecting the nine distance classes. The experiment checked finite coefficients through 240. The last expression explains the shifted subtraction in holdout.py. Counts alone do not prove a presentation of a ring. To see the dependence explicitly, pick nonzero homogeneous invariants A, B, C of the indicated degrees. The degree-60 space has dimension two, so their three powers are dependent. If $A^5$ were proportional to $B^3$, unique factorization would make A and B powers of a common degree-four polynomial. It must transform by a scalar character, which is trivial since the binary icosahedral group is perfect. This contradicts the zero count at degree four. Thus these two powers are independent and $C^2$ is in their span.

\newpage

# Precision, noise and reproducibility

Across 126 check times per space the largest absolute electric discrepancy at cutoffs 512, 1024, 2048, 4096 and 8192 was approximately $3.75\,10^{-3}$, $2.75\,10^{-7}$, $2.35\,10^{-10}$, $1.20\,10^{-13}$ and $2.13\,10^{-14}$. The magnetic discrepancy at 8192 was below $2.7\,10^{-14}$. These are sampled discrepancies, not certified uniform error bounds. For $L=80,100,120$ the Poincaré first electric peak magnitudes were 0.02808, 0.02246 and 0.01871. Its central travel time stayed fixed. Peak positions were located by a finite grid. The echo profiles and their centres should not be confused with first causal onset.

In the grid-free spectral inversion, independent equal noise of standard deviation $\sigma$ on both channels gives standard deviation $\sigma\sqrt{2/24000}$ on the first cosine coefficient. Dividing by its small transfer coefficient gives an order estimate with standard deviation about **3,239 at $\sigma=10^{-5}$**. The noise-free order estimate is numerically accurate but physically fragile. This is a limitation of this estimator and pulse.

In inverse.py we instead assume possible angles $j\pi/30$, $0\le j\le30$. This grid includes the relevant denominators by design. For each window, project the observations onto its unit-copy response w, using $\widehat n=(w\cdot y)/(w\cdot w)$ and round to the nearest integer. Windows extend 148 samples in either direction, with the launch clipped at zero. They are disjoint. Finite pulse width, the timing origin and the noise model are assumed known. For iid Gaussian errors, each projected error is independent with standard deviation $\sigma/\|w\|$. We simulated those projected errors directly with seed 573827. The probability of rounding all bins correctly is the product of $\operatorname{erf}(\|w\|/(2\sqrt2\sigma))$. At $\sigma=0.001$ this is approximately 0.01019 for electric alone and 0.999999989 for both. The numerical comparison assumes equal per-channel noise and gives the second detector additional measurements. It does not address timing drift, bandwidth limits or correlated calibration error.

## Replication

Run python3 echo.py, python3 inverse.py, python3 spectrum.py and python3 holdout.py in order with assertions enabled. They require only the Python standard library. The CSV gives normalized time, the four electric traces and the four scaled magnetic traces. Rebuild figures with python3 plots.py using rsvg-convert. The optional document build uses Pandoc, XeLaTeX and STIX Two Text. This is an internally checked numerical and mathematical study. No claim of priority or empirical confirmation is made.
