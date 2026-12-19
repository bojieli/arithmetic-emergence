# A beat controls the fourth-order coefficient without prepared waves

## Statement

Use the ordinary diagonal sector and the exact continuous-momentum four-wave resonances certified in [R267](../../round267/quartic/theorem.md) for $n=32,\ldots,62$. Two equal soft labels have microscopic wave number $q=.2/(n\sqrt3)$ along each axis. The other two have components $\pi-\beta$ and $\pi+\beta-2q$. All have the same temporal sign. We treat both the full and one/four interaction, both drive conventions and any nonzero coupling. The result concerns a Taylor coefficient at the zero field.

Write $C$ for the complex fourth-order coefficient of the free wave energy change in one period on the specially prepared waves. The [earlier proof](../../round267/quartic/theorem.md) establishes $C\ne0$. Let $B_P$ denote the same coefficient for waves launched **without** any initial second-order corrections and observed after P periods. Use the same convention for identifying the two soft labels in both coefficients. Then

$$
\left|\frac{B_P}{P C}-1\right|\le\frac{7,606,577}{P}.
$$

A much sharper estimate for the response projected onto the prepared phase holds uniformly for every integer $P\ge1$. With $\delta=\theta(2q)-2\theta(q)$,

$$
\boxed{\left|\operatorname{Re}\frac{B_P}{P C}-
\left(1-\frac{\sin(P\delta)}{P\delta}\right)\right|<0.00003853.}
$$

For a real launch, this projection corresponds to choosing the product of the four input amplitudes to cancel the argument of C. The two-sided sign combination isolates this monomial and its conjugate at degree four. The absolute error is relative to the prepared coefficient over P periods. It can exceed the small early response. The envelope is even in the beat frequency.

The time-asymptotic claim is about Taylor expansion first and long time second. It gives neither a radius of validity uniform in P nor an assertion that energy of a finite field grows indefinitely. The n=63 opposite-momentum geometry has a zero-momentum pair with a possibly non-diagonalizable free period map, and is excluded from this proof.

## Eliminating the prepared state

Denote the four independent formal labels by 1 through 4, their momenta by $p_i$, their free multipliers by $\rho_i=e^{-i\theta_i}$ and their within-period shapes by $X_i$. The free quadratic is Q. At a fixed phase of the four-tick map F the one-period defect

$$
D(v)=Q(Fv)-Q(v)
$$

starts at degree three since the linear period map preserves Q. Its cubic coefficient on three distinct labels is given by [the three-wave formula](../../round247/resonance/theorem.md). Both the prepared and bare trajectories have exactly the same degree-one fields. Thus their degree-four changes at one period can differ only in the cubic term of D with one factor supplied by the difference of their second-order fields. The intrinsic fourth-degree term of D cancels. No higher-degree state response is needed for this difference.

For a pair $s=\{l,h\}$ let $Y_s$ be its prepared second-order two-vector at period zero, as defined by the forced recurrence in R267. Write $P_s$ for the free period map at $p_l+p_h$, and $\omega_s$ for its phase. The two solutions have identical quadratic forcing, so at the start of period j the prepared-minus-bare difference is exactly $P_s^j Y_s$. All intermediate pair momenta in the chosen cases are elliptic and nonzero. Decompose

$$
Y_s=d_{s,+}(1,\zeta_s)+d_{s,-}(1,\bar\zeta_s),\qquad
d_{s,+}=\frac{Y_{s,-1}-\bar\zeta_s Y_{s,0}}{\zeta_s-\bar\zeta_s}.
$$

The remaining coefficient is $d_{s,-}=Y_{s,0}-d_{s,+}$. Write $X_{s,+}$ and $X_{s,-}$ for the free pair-mode shape and its conjugate. For the complementary labels $i,j$ define

$$
\eta_{s,\tau}=\theta_i+\theta_j+\tau\omega_s,\qquad
r_{s,\tau}=e^{-i\eta_{s,\tau}}.
$$

The positive-temporal branch acts with frequency $\omega_s/(4h)$ and its conjugate with the negative frequency. Inserting the homogeneous difference into the cubic term of D therefore gives

$$
H_{s,\tau}=-\frac{i_{\mathrm{imag}}n^2}{8}\,
\eta_{s,\tau} K(p_i,p_j)d_{s,\tau}
\sum_{t=0}^3 X_{i,t} X_{j,t} X_{s,\tau,t},
$$

where $i_{\mathrm{imag}}=\sqrt{-1}$ and $K(u,v)=\gamma T(u)T(v)T(u+v)[D(u)+D(v)+D(u+v)]$ uses the interaction stencil symbol D. The factor one half compared with three distinct inputs comes from the repeated soft label of the fourth-degree coefficient. The **unwrapped** phase sum belongs in the prefactor. Reducing it modulo one turn there would remove the resonant contribution incorrectly.

Exact four-wave matching makes each prepared fourth-order period change equal to C. Summing the prepared-minus-bare difference gives the identity

$$
B_P=P C-\sum_{s,\tau} H_{s,\tau}G_P(r_{s,\tau}),
\qquad G_P(r)=\sum_{j=0}^{P-1}r^j.
$$

There are six unordered pairs and two temporal signs. At exact matching, $r_{s,\tau}=1$ would make the forced pair multiplier $\rho_l\rho_h$ equal to a free eigenvalue of $P_s$, contrary to the certified pair determinant. Thus each transient geometric sum is bounded by $1/|\sin(\eta_{s,\tau}/2)|$. The first estimate follows on summing $|H_{s,\tau}/C|$ times these bounds.

## Why one slow beat dominates

Write $h_{s,\tau}=H_{s,\tau}/C$. Two terms have the phases $+\delta$ and $-\delta$ modulo a full turn. They are the soft pair on the positive branch and the high pair on the negative branch. Call their weights $h_+$ and $h_-$. In the real projection the second weight enters conjugated. The other ten terms can each be bounded using $|G_P|\le P$. Finally,

$$
\left|\frac1P\sum_{j=0}^{P-1}\cos(j\delta)
-\frac{\sin(P\delta)}{P\delta}\right|\le |\delta|/2.
$$

Indeed this compares a left-endpoint sum to the integral over the P unit intervals. The absolute derivative of the cosine is at most $|\delta|$. Combining the estimates gives the uniform envelope error bound

$$
|h_++\bar h_--1|+|\delta|/2+\sum_{\mathrm{other}} |h_{s,\tau}|.
$$

The interval verifier bounds this expression directly. No fitted coefficient or time scale enters it.

## Time scale

Across the certified cases $0.0626614 < n^3|\delta| < 0.0626640$. For ideal tuning its dependence follows from the soft dispersion. If $\theta^2=A\lambda+B\lambda^2+O(\lambda^3)$ and $\mu=1+K_0$, expanding the spatial symbol at harmonic j of q gives

$$
\lambda_j=\frac{\mu j^2}{n^2}
+\frac{-.96K_0j^2-\mu j^4/36}{n^4}+O(n^{-6}).
$$

The term proportional to $j^2$ in the next order cancels in the frequency difference, leaving

$$
\delta=3\sqrt{A\mu}\left(-\frac1{36}+\frac{B\mu}{A}\right)n^{-3}+O(n^{-5}).
$$

This last expansion refers to the low branch under ideal tuning. It does not extend the existence of the four-wave resonance beyond the specified refinements.

## Interval certificate

The program verify.py refines each resonance bracket to a radius of $10^{-24}$ by a floating interval midpoint secant proposal and checks the two endpoint signs using directed arithmetic. The [R267 construction](../../round267/quartic/theorem.md) supplies free multipliers, phase signs, forced pair shapes and nonzero determinants. All checks are repeated on the finer bracket. A prepared predecessor is the last within-period value divided by the prepared multiplier. The free predecessors are recovered in the same way.

Every sine in the phase calculation is positive and below .15. To enclose $\arcsin x$, the first eighteen terms of its power series suffice, with remainder at most $x^{37}/(1-x^2)$ because the coefficients are positive and bounded by one. The sign of the cosine selects the correct phase in $(0,\pi)$. An interval for $\pi$ comes from $16\arctan(1/5)-4\arctan(1/239)$ and 48 alternating terms for each arctangent. The geometric denominators are enclosed directly by $|r-1|/2$. The positive real part of C is checked before division. The factor $n^2/8$ and common imaginary multiplier cancel in the weight ratios. All coefficients scale as the square of the nonzero coupling. The interval results (`verified.json`) contain the 124 cases, including both drive conventions and stencils.
