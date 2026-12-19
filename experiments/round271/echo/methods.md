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

\newpage

# From invariant polynomials to actual Maxwell modes

This extension uses the same metric, a different family of initial data and a cyclic relabeling of the imaginary quaternion axes. It does not identify the electric detector trace with a single polarized wave. In particular the detector calculation uses both curl branches.

Write a unit quaternion as $x=z+jw$ with complex z and w. Use the oriented frame $X_1=xj,\ X_2=xk,\ X_3=xi$. Its action on the pair $(z,w)$ is
$$
X_1=(-\overline w,\overline z),\quad
X_2=(i\overline w,-i\overline z),\quad
X_3=(iz,iw).
$$
Left multiplication acts complex linearly on this pair. Let P be an invariant homogeneous polynomial of degree d in z,w without conjugates. By the chain rule $(X_1-iX_2)P=0$ and $X_3P=idP$. Put $U=X_1-iX_2$. In dimensionless units the frame gives $CU=-2U$, $\mathrm{div}(U)=0$ and $X_3\times U=iU$. Thus
$$
\mathrm{div}(PU)=0,\qquad C(PU)=-2PU+\nabla P\times U=-(d+2)PU .
$$
The invariant coefficients and equivariant frame descend to the quotient. Consequently
$$
E+i cB=e^{i(d+2)\tau}P U
$$
satisfies both source-free constraints and the evolution equation $\partial_\tau(E+i cB)=-iC(E+i cB)$. The field is null where nonzero, since $U\cdot U=0$ under the bilinear dot product. It can have zeros. The dimension count is for this polarized family only. We neither impose the preprint's everywhere-nonzero condition on these probes nor infer a full degeneracy of Maxwell's spectrum. A real field is obtained by taking the electric and scaled magnetic parts as real and imaginary components.

## The three powers at degree 60

In coordinates adapted to Klein's binary icosahedral group use the classical forms given by [Doyle and McMullen, Solving the quintic by iteration](https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf). In the following normalization they are
$$
A=zw(z^{10}+11z^5w^5-w^{10}),
$$
$$
H=-(z^{20}+w^{20})+228(z^{15}w^5-z^5w^{15})-494z^{10}w^{10},
$$
$$
K=z^{30}+w^{30}+522(z^{25}w^5-z^5w^{25})-10005(z^{20}w^{10}+z^{10}w^{20}).
$$
They satisfy $K^2+H^3=1728A^5$. Coordinates can differ from those in the quaternion enumeration by a global rotation. The scalar multiplicities and echo trace are independent of this choice. Invariance of the forms uses the cited result. The integer polynomial identity is checked separately by convolution in modes_test.py, including all 61 coefficients. A nonzero two-by-two minor checks that $A^5,H^3$ are independent. The coefficient 1728 depends on normalization. It was not inferred from the echoes.

\newpage

# A test for an operation on waves

For each envelope P write $s_P(\tau)=P e^{i(d+2)\tau}$ for its complex coefficient in U. Dimensions of angular frequency below are in units $c/R$. The degree-zero reference has coefficient $s_1=e^{2i\tau}$. For envelopes P,Q,
$$
s_Ps_Q\overline{s_1}=s_{PQ}.
$$
This is a product of scalar mode coefficients with a phase reference. The candidate operation requires selecting this polarization, multiplying the amplitudes and restoring a wave with the desired profile. An algebraic identity by itself implements none of those steps. A frequency line alone would also be insufficient evidence, since other profiles can share its frequency.

The script modes_test.py checks seven profiles at 128 fixed-seed points on the unit three-sphere using centered differences along the three frame flows. It tests the divergence and curl residuals relative to $(d+2)\max|P|$ over the sample. The maximum at step $10^{-6}$ is below $6\times10^{-10}$. A separate 256-point discrete Fourier test uses unit temporal factors over $0\le\tau<2\pi$, with the endpoints treated periodically. It recovers 14 and 22 for superposition, 36 for the externally calculated product and 34 after multiplying by the conjugate reference. This tests the time factors, not an implemented nonlinear optical interaction. Run python3 modes_test.py to regenerate modes_test.json.

## What a physical implementation would have to demonstrate

For the chosen code a fixed processor should accept independently prepared inputs and supply a field with the target degree, polarization and spatial profile, up to an explicitly specified normalization and phase. A discriminating control is to measure the output field for inputs $(P,Q),(P,0),(0,Q),(0,0)$ and form the mixed difference
$$
Y(P,Q)-Y(P,0)-Y(0,Q)+Y(0,0).
$$
It vanishes identically for every affine field response and equals the desired bilinear output for an ideal product rule with fixed reference. This comparison requires a phase-sensitive **linear field** readout, since an intensity detector introduces its own cross term. A nonzero residual could also be caused by apparatus nonlinearity. Vary amplitudes and phases independently, verify the spatial profile, block the reference, test unused pairs, then feed the output directly into a second stage. No such physical experiment was performed here.

The product rule above adds degrees. Iterating a fixed number of times gives a fixed multiple. Multiplication of two variable integers would require another interface. One possible mathematical interface uses the degree of a circle map, where multiplication of values adds degrees and composition multiplies them. The required resources include access to whole transformations. This circle is a separate example, since a globally defined phase on the homology sphere has zero winding along any spatial loop.

\newpage

# Scope of the arithmetic claims

**From copies to harmonics.** A useful check suggested in the review is to set degree $d=2$ in the character sum. The character is $1+2\cos(2\theta)$. The fifth-period classes contribute $24\varphi-24/\varphi=24$ for $\varphi=(1+\sqrt5)/2$. The identity and antipode add six, the half-period class subtracts thirty, and the remaining classes contribute zero. The count vanishes. This weighting is a mathematical operation on the recovered copy counts. It is not a claim that the raw electric signals at distinct times physically annihilate one another.

For comparison, the space of complex scalar harmonics at degree d on the covering sphere consists of matrix coefficients of the dimension $d+1$ representation of $SU(2)$. One can see this by taking the $d+1$ holomorphic monomials, applying the right group action and using orthogonality of matrix coefficients. They span $(d+1)^2$ dimensions, the scalar harmonic dimension from subtracting the number of degree $d-2$ polynomials in four variables from that of degree d. The left quotient restricts only one matrix index, so the full invariant scalar multiplicity is $(d+1)S_{d+1}/|\Gamma|$. At degree 12 this gives 13. The direct detector inversion extracts the smaller polynomial count. The lowest demodulated component is not simply a surviving steady background. That background was subtracted.

**Pulse width.** Running python3 controls.py repeats the analytic success calculation at noise standard deviation 0.001 per channel per sample. The columns give probabilities of exactly rounding all 31 bins, with the same sampling and template windows. The support radius in units of R is $\pi/L$.

|L|Electric only|Electric and magnetic|
|---:|---:|---:|
|80|0.010189|0.999999989|
|100|0.001361|0.999888|
|120|0.000167|0.991920|

A shorter pulse is not automatically easier to recognize at fixed peak normalization and sample rate. At $\theta=\tau=\pi/2$, the electric term proportional to $5J'-J'''$ vanishes because its prefactor is $\cos\tau$. Lower derivatives still contribute. The exact electric response need not vanish.

**Fixed mixing limit.** Suppose the complex input time factors are $e^{i(a+2)\tau},e^{i(b+2)\tau}$, the processor uses additions, products, conjugations, fixed finite-frequency references and time-invariant linear filters in a finite feed-forward graph, and output degree d must have frequency $d+2$. Every frequency in the output is of the form $p(a+2)+q(b+2)+r$ for a fixed finite set of triples. Products add frequencies, conjugation reverses their signs, and a time-invariant filter acting on stationary tones cannot create new ones. At $a=b=12j$ their magnitudes are bounded by a linear function of j, whereas the target $144j^2+2$ is quadratic. All these target degrees occur, since powers of A exist. No member of this class implements multiplication on the entire code. This argument excludes neither a bounded table nor variable-depth, time-dependent or differently encoded computation. No general impossibility of optical computation is implied.

**Review history.** Claude Fable 5.2 reviewed the earlier article text only. Its recommendations prompted the count correction, the degree-two example, the noise sensitivity calculation and a sharper distinction between measurement and operations. The mode construction and frequency checks were added after review. The reviewer did not validate the revised manuscript. Its suggested unreferenced sum-frequency experiment requires the frequency correction derived above for this polarization. The article's measured optical analogues concern different media and modes.
