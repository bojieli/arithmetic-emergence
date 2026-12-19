# The obstruction also applies to a local energy positive only in the low-frequency band

The [triad argument](theorem.md) can be strengthened if the quadratic part is analytic in spatial momentum and nonnegative. This supplement followed the primary design. It changes none of the frozen nonlinear predictions.

## Statement

Use either stencil at any fixed nonzero coupling and any positive integer refinement, with the ideal or printed drive. Work in the neutral sector on periodic boxes with every active side tending to infinity at fixed n in two or three dimensions. Consider a family of exact stroboscopic invariants with three continuous derivatives at the vacuum. Restrict each invariant to neutral fields, spatially average its translations and divide by volume. Suppose that

1. the resulting quadratic forms are positive semidefinite on every neutral mode,
2. their Fourier symbols, normalized per site using unit plane-wave amplitudes, converge uniformly on the allowed momenta to a single real-analytic matrix symbol on the momentum torus,
3. the mixed cubic coefficients on any three bounded-amplitude plane waves (equivalently the polarized cubic form on these triples) in this sector stay bounded uniformly in volume.

Then the limiting quadratic symbol vanishes identically. This excludes a single smooth fixed-range density carrying positive quadratic energy on any neutral low-frequency interval, even if its high-frequency quadratic weights are allowed to vanish. A single density with exponentially summable second derivatives has an analytic quadratic symbol too. Absolute summability of its third derivatives suffices for condition 3. A volume-varying family with fixed range and uniformly bounded derivatives has convergent subsequences of quadratic coefficients. The conclusion applies along all such subsequences.

These assumptions matter. This result does not exclude a merely smooth momentum symbol supported outside the obstructed band, a sign-indefinite energy, energy stored in extra dynamical variables, or a quantity with vanishing neutral quadratic part.

## Why the linear part vanishes

The restricted evolution preserves the neutral sector and commutes with translations in it. The spatial average of an invariant is still invariant. Its linear term can only act on the homogeneous mode. For the printed-decimal logarithmic coefficients, the half trace minus one at zero momentum is strictly negative, approximately $-7.274\times10^{-17}$ by interval evaluation. There is no linear fixed covector.

For exact tuning let $e_j$ be the positive periodic homogeneous solution of the linear equation and use $v_j=m_j/e_j$, $p_j=e_j e_{j-1}(v_j-v_{j-1})/h$. For a spatially uniform field all edge differences vanish. The update becomes

$$
p_{j+1}=p_j-h e_j^6 v_j^5/n^2,\qquad
v_{j+1}=v_j+h p_{j+1}/(e_je_{j+1}).
$$

The linear period map is a nontrivial shear along v. Its only fixed linear covectors are multiples of p. Starting at $(v_0,p_0)=(z,0)$ the period displacement has order $O(z^5)$ and

$$
p_4-p_0=-h z^5\sum_{j=0}^3 e_j^6/n^2+O(z^9).
$$

A continuously differentiable invariant with linear part $c p$ thus changes by $c(p_4-p_0)+o(z^5)$. Invariance forces $c=0$. This step needs the sixth-power term on the homogeneous mode.

## An open set of resonances

For arbitrary neutral momenta in d active dimensions replace the diagonal spatial symbol by $L_j(k)=2\sum_{a=1}^d(1-\cos(j k_a))$. The same Fourier derivation gives a product of three modal amplitudes with spatial coefficient proportional to

$$
-\gamma T(k_1)T(k_2)T(k_3)[D(k_1)+D(k_2)+D(k_3)].
$$

For three distinct modes the ordered permutations give the displayed coefficient. At two equal modes there is a factor of one half. The temporal factor is the sum of the four products of free mode values as in the main proof.

Write $k_3=-k_1-k_2$ and $F=\theta(k_1)+\theta(k_2)+\theta(k_3)-2\pi$. At the diagonal solution $k_1=k_2=q_*\mathbf 1$ let $x=\cos q_*$ and let $c(x)$ be the diagonal half trace. The certified residual is $R(x)=c(2x^2-1)-2c(x)^2+1$. At the root,

$$
R'(x)=-\sin\theta(k_3)\,\frac{d}{dx}F(q\mathbf 1,q\mathbf 1).
$$

The executable [interval calculation](extension.py) encloses the derivative directly as $4x c'(2x^2-1)-4c(x)c'(x)$, using the differentiated four-step product and $T_5'(x)=80x^4-60x^2+5$ for the Chebyshev polynomial. The sign checks and slope bounds cover 1,028 intervals including the two tail ranges and both drive conventions. The least certified lower bound on the absolute slope exceeds 4.69. A second slab resonance at $q\approx2.1829197726$ supplies n=1. The certificate (`extension.json`) includes this case and the trace bound.

By symmetry the derivative with respect to displacement of the second vector along the diagonal is half the total derivative along the equal-vector family, hence nonzero. The implicit function theorem now lets the first vector vary in a whole open neighborhood while adjusting the diagonal displacement of the second vector. The third vector is set by spatial closure. The vertex, temporal factor and all three symplectic signs stay nonzero by continuity. Generic nearby triads consist of distinct vectors. Their reflected triads are equally resonant.

## Why an analytic quadratic vanishes

Approximate any one of these triples by discrete box momenta, choosing the first two independently and imposing exact spatial closure for the third. Their temporal mismatch tends to zero. In the cubic homological equation, bounded cubic coefficients then require the limiting quadratic defect to vanish. The multiplier of the nonzero vertex in that defect is a sum of the three positive branch frequencies times their respective nonnegative energy weights. Each term must vanish individually.

In particular the limiting quadratic form annihilates the positive temporal branch at each first momentum in the open neighborhood. The reflected resonance supplies the opposite temporal branch by reality of the field. The branches span the two-slice complex coordinate space at that momentum. Positivity, or equivalently the diagonal modal decomposition here, gives the zero matrix there. Continuity covers the coincident-mode points as well. Each real or imaginary matrix entry is a real-analytic function vanishing on a nonempty open subset of a connected torus, hence is identically zero.

This is an obstruction at fixed microscopic spacing followed by the growing-volume limit. It leaves room for highly accurate effective conservation at fixed macroscopic wave numbers under refinement.
