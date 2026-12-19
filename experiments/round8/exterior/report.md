# Does a spatial response recover the next order of light bending?

A separate exterior test uses a point mass, a ray from infinity to infinity and a fixed asymptotic impact parameter b. Write $m=GM/(bc^2)$ and $q=GM/(rc^2)$ in isotropic radius. Compare optical indices $e^q$, $e^{2q}$ and the exact Schwarzschild $(1+q/2)^3/(1-q/2)$. The latter follows by substituting areal radius $r(1+q/2)^2$ in the Schwarzschild metric. The mass normalization is the leading orbital coefficient in each case. This tests specified metrics, with no solution for source dynamics.

At closest approach $q_0=m n(q_0)$. Conservation of angular momentum for the ray gives
$$
\alpha+\pi=2\int_0^1\frac{du}{\sqrt{[n(q_0 u)/n(q_0)]^2-u^2}}.
$$
We use $u=1-t^2$ to remove the endpoint singularity and Simpson quadrature with 4096 and 8192 intervals. Absolute changes are below $2\times10^{-13}$ radians. This refinement check is not a rigorous error bound.

An independent expansion follows from optical radius $R=rn$ and $x=b/R$. For $\log n=a q+d q^2+O(q^3)$ one has $q=mx+a m^2 x^2+O(m^3)$. The ray integral becomes twice the integral from zero to one of $(d\log r/d\log R)/\sqrt{1-x^2}$. The derivative is $1+a m x+(2a^2+2d)m^2x^2+O(m^3)$. Therefore
$$
\alpha=2a m+\pi(a^2+d)m^2+O(m^3).
$$
The three pairs $(a,d)$ are $(1,0),(2,0),(2,-1/4)$. At $m=0.00005$, subtracting the leading term and dividing by $m^2$ gives 3.14189, 12.56877 and 11.78311. The predicted limits are π, 4π and 15π/4. The last two differ by 6.67% of the Schwarzschild second-order coefficient. This percentage refers only to the correction. At $m=0.001$ the difference in the full angle is about 0.0206%. The result rejects this exponential completion as an exact Schwarzschild exterior. Other second-order choices can match this one test.
