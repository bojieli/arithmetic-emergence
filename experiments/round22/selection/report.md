# When do different rotor harmonics share a propagation speed?

For a scalar positive hopping law with ordinary inertia, **separate reflection symmetry and vanishing physical base range suffice** at any bounded rest gap. Mixed hops are allowed. The upper bound below is sharp, even with the same acoustic calibration in every model. With bounded internal step counts, reflection is unnecessary for the continuum result.

## Assumptions and claim

The effective pair has three base coordinates of spacing h and a relative label of period $p=12/h^2$. The marked arithmetic commutator supplies one label step. Access to that step and the effective rotor are assumed as in round 18. Use continuous time, identity inertia and one positive scalar graph energy. A hop s travels by $u_s=h d_s$ with integer base vector $d_s$ and shifts the label by $m_s$. Its nonnegative physical rate is $a_s$ per inverse pair. Rates can vary with h. Write
$$
F_r(k)=\omega_r^2(k)=1+\sum_s 2a_s[1-\cos(x_s+y_s)],\quad
x_s=k\cdot u_s,\quad y_s=2\pi r m_s/p.
$$
Calibrate the neutral acoustic matrix $\sum_s a_s u_s u_s^T=I$. A fixed positive definite matrix can be reduced to this convention by coordinates. Put $\delta=\max_s|u_s|$, $G_r=F_r(0)-1$, $N(k)=F_0(k)-1$. The quantity G is a squared-frequency difference. Equal limiting speeds mean the same coefficient of $|k|^2$ in squared frequency. Massive packets at a given momentum still have different group velocities.

## A sharp estimate

For separable hops, each step has either $u_s=0$ or $m_s=0$, so $F_r=1+G_r+N$ exactly. For general hops define $E_r(k)=[F_r(k)+F_r(-k)]/2$. The cosine identity gives
$$
0\le 1+G_r+N-E_r
=\sum_s 2a_s(1-\cos x_s)(1-\cos y_s)
\le \tfrac12\delta^2 |k|^2 G_r.
$$
Also $0\le |k|^2-N\le\delta^2 |k|^4/12$ by the fourth-order cosine remainder. Separate reflection of the label, or separate inversion of the base, gives $F_r=E_r$. Reversing both simultaneously already follows from inverse pairing and does not suffice.

Thus if $\delta\to0$ and $G_r$ stays bounded, the dispersion tends uniformly on bounded momenta to $1+G_r+|k|^2$ in the sense that the difference vanishes. This estimate needs no internal range bound. When the first gap is bounded every fixed harmonic qualifies since $G_r\le r^2G_1$ by the elementary multiple-angle sine inequality. No convergence of the gaps themselves follows from this assumption.

The gradient of the mixed correction is bounded by $\delta^2|k|G_r$. For any unit vector e, the neutral derivative error against $2e\cdot k$ is at most $\delta^2|k|^3/3$ by $|\sin x-x|\le |x|^3/6$ and Cauchy-Schwarz with the acoustic matrix. Consequently group velocities converge as well. At every mesh $|\nabla_k\omega_r|\le1$, even without separate reflections. Indeed the directional derivative is $\sum a_s(e\cdot u_s)\sin(x_s+y_s)/\omega_r$, and $\sin^2 z\le 2(1-\cos z)$ gives the bound.

## Which assumption removes the odd term?

The omitted part is $O_r(k)=\sum_s 2a_s\sin x_s\sin y_s$. For $|m_s|\le R$, set $B=2\pi r/12$. On a base of dimension D the nonzero base steps have length at least h. Therefore
$$
|O_r(k)|\le2 |B|h^2 R |k|\sum_{u_s\ne0} a_s |u_s|
\le 2D |B| hR |k|.
$$
The same bound without $|k|$ controls its gradient. Thus $hR\to0$ is sufficient even without reflection, in particular for fixed word length. Zero-displacement hops need no such restriction. For bounded G and shrinking $\delta$, a sharper criterion is that $\sum a_s u_s\sin y_s\to0$. This is necessary and sufficient for the odd part to vanish at all fixed k, since the linear approximation has absolute error at most $\delta^2|k|^3\sqrt{G_r}/3$ by the sine remainder and Cauchy-Schwarz.

To also select the masses, impose $\sum a_s(h^2m_s)^2=1$ and $\eta=\max |h^2m_s|\to0$ for chosen integer lifts. Then $0\le B^2-G_r\le B^4\eta^2/12$. The period and rectangle law alone do not calibrate this second moment.

## Sharpness and failures

Use one axis, adding ordinary independent hops on other axes if desired. Let $n=1/h$ and use rate $A=n^2-n^{-2}$ on the mixed step $(1,m)$ in lattice units. Add rate $n^{-2}$ on $(1,0)$ and $n^4-Am^2$ on $(0,1)$. Both second moments equal one. Split the mixed rate equally between $(1,\pm m)$ for an even control.

* For $m=1$ the odd signal without reflection has order h. The even correction has order $h^4$.
* For $m=n$ the internal displacement is only h in physical label units. Without reflection, $F_r(k)\to1+(k+B)^2$. This is a positive local limit with a degenerate joint quadratic form. Mixing any fixed positive fraction of the separable model restores strict ellipticity while keeping a nonzero cross term. With reflection, $F_r(k)\to1+k^2+B^2$. The ratio of the even correction to its displayed upper bound tends to one for fixed nonzero k and B. This example has unbounded label step count, so it falls outside fixed word length.
* A base hop $(n,0)$ of unit rate and ordinary central hopping retain acoustic calibration but keep physical range one. The neutral increment is $2-2\cos k$ at every resolution. This control shows why the shrinking range is needed for the quadratic law at fixed momentum.

At $h=1/128$, $k=r=1$, the odd signal $[F_1(1)-F_1(-1)]/4$ is 0.004091 for the short mixed step and 0.523592 for the growing one, with limits zero and $\pi/6$. The reflected growing step reaches 99.99949% of the even bound. All six controls pass the speed bound. Positive quadratic energies with signed stencil coefficients or mixed inertia, as in round 21, lie outside the nonnegative scalar hopping hypothesis.

Run python3 run.py. The direct cosine-symbol tests use the equivalent squared-sine expression and check 26,754 combinations of six laws, seven spacings, thirteen signed harmonics and 49 axial momenta. The proof covers arbitrary base dimension and unsampled modes. This is a conditional selection result for an effective linear rotor.
