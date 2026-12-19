# Derivation and accounting convention

Use the neutral diagonal invariant ring of [R290](../../round290/late/methods.md). Sites have index i modulo N. At tick j, write X for current and Y for predecessor. Define

$$
K=.20890894205034952/n^2,\quad H=1+.20890894205034952-K,\qquad
L(k)=12(K\sin^2(k/2)+H\sin^2(5k/2)),\quad T=1-L/[12(K+H)].
$$

Use s=TX and weights $w_{\pm1}=3K, w_{\pm5}=3H$. Per-site interaction potential is the spatial average

$$
U=\left\langle -\gamma \frac{s_i}{\sqrt{1+s_i^2}}\,M_i+\frac{s_i^6}{6n^4} \right\rangle,\quad M_i=\tfrac12\sum_j w_j(s_i-s_{i+j})^2.
$$

The step maps $X,Y$ to $2X-Y+.04(fX-LX-\nabla U),X$ with the gradient in the spatial-average inner product. The four values of f repeat a,b,b,a with $a=.2\log(84.79318771573914)-.8$ and $b=-a/(1+.04a)$. The recurrence is driven. There is no presumption of a continuous time symmetry.

## Band work

At spatial k let the free four-step matrix be

$$
P=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
\cos\theta=(a+d)/2,\quad p=(e^{-i\theta}-a)/b.
$$

Here a,b denote matrix entries. The Fourier convention uses the spatial average against $e^{-iki}$. The free quadratic invariant per spatial coefficient for $h=.2/n$ is

$$
Q=-\frac{b\theta}{8h^2\sin\theta}\left(
|Y-(d-a)X/(2b)|^2+\frac{\sin^2\theta}{b^2}|X|^2\right).
$$

For the zero mode take $Q=-b|Y-X|^2/(8h^2)$. The estimator sums both spatial signs. For one input at positive k, the temporal eigenvectors $(1,p),(1,\bar p)$ are orthogonal in this form. The sum for both spatial signs is $-\theta\sin\theta/(2h^2 b)$ times the sum of the two squared temporal amplitudes. This also checks the independent direct projections at q.

For a full nonlinear step of four ticks, write $u'=P u+g$. Here g is the exact contribution of the four realized accelerations including all nonlinear feedback. By $P^*QP=Q$ the signed nonlinear work on the free quadratic over this step is exactly

$$
2\operatorname{Re}[(Pu)^*Qg]+g^*Qg=Q(u')-Q(u).
$$

Summing over periods telescopes. Thus band changes measure signed nonlinear work on that chosen metric. This identity provides no second independent measurement of a current between specific bands. Testing closure with the ordinary interaction potential adds $n^2\Delta U$ since $.04/h^2=n^2$. It is a natural candidate with no assumption of exact conservation under the driven discrete rule. A closure residual need not represent exchange with a reservoir. Both the choice of metric and the sampled phase matter.

## Independent phase forecast

For each positive input k use the four current-slice values $V_{k,j}$ obtained by starting the free recurrence at $(1,p)$. A pair at k and $u=k+q$ with amplitudes A and B gives a force at q from the upper and conjugated lower tone. At quadratic order this force at period m, tick j equals

$$
\gamma B\bar A T_uT_kT_q(L_u+L_k+L_q)
V_{u,j}\bar V_{k,j} e^{-im(\theta_u-\theta_k)}.
$$

The M term contributes $L_u+L_k-L_q$ and variation of the difference factors contributes $2L_q$. Compute the one-period response to this force at m=0 from zero and project into the two temporal eigenvectors with resulting coefficients $C_\pm$. After D periods these become

$$
C_\pm e^{\mp i(D-1)\theta_q}\sum_{m=0}^{D-1} e^{-im(\theta_u-\theta_k\mp\theta_q)} .
$$

Add the complex coefficients across pairs before squaring. Independent random phases cancel the cross terms in expectation. The coherence gain is bounded by sixteen for the ensemble expectation by Cauchy–Schwarz. A finite sample ratio need not obey this bound. The complex error uses the norm of both branch errors divided by the predicted aligned norm at the primary endpoint. The estimator excludes higher-order feedback and includes both signs of the generated temporal frequency. The forecast and measurements use no fitted phase or strength.

## Controls and interpretation

The lower input labels have the form $k_j=k_0+24j+(7j\bmod 5)$ for j from zero through fifteen. Each upper label is $k_j+4$. The closest two lower labels differ by at least 21 bins. Any difference across pairs has magnitude at least 17 bins. Consequently the only quadratic feed into nonzero labels 1 through 8 is into ±4. The uniform mode can still be driven by every input with its own conjugate. The two ensembles use $k_0=128$ and $k_0=1920$. These waves are short relative to the output wavelength. They occupy a small fraction of the available spatial bandwidth.

In each batch draw lower phases uniformly on the circle. The upper phases are either the same as these lower phases, a common quarter turn ahead, or individually offset by independent uniform angles. The lower phases need not match one another in the aligned condition. Alignment concerns the phase difference within each pair. The random ensemble is prepared once. Each trajectory is fully deterministic after initialization. Input powers and the initial total free energy agree within a matched set, while the instantaneous interaction potential can change with phase.

Let $c_j$ be the two-component complex vector predicted from pair j at a given time, before any relative phase. The squared norm is the energy up to the common Q factor. For independent uniform pair phases the expected squared norm of their sum is $\sum_j\|c_j\|^2$. Its variance is $\sum_{j\ne k}|c_j^* c_k|^2$, obtained by integrating all four-phase products and keeping the crossed contractions. The fixed-power phase experiment measures deterministic interference. It does not estimate the incidence of aligned phases in nature.
