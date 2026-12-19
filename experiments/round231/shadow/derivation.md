# Deriving the next energy term

Consider the physical time step h with $h^2n^2=0.04$. The bare spatial operator L is positive. For the nonlinear potential U use [the R198 counter and area conventions](../../round198/ledger/methods.md), so the field force is $-\nabla U$. The periodic coefficients $f_t$ have a positive zero-mode solution $e_t$ with the four values $a,b,b,a$. Divide the physical field by this solution, $v_t=x_t/e_t$, and define $p_t=e_t e_{t-1}(v_t-v_{t-1})/h$. Then

$$
p_{t+1}=p_t-h\nabla W_t(v_t),\quad
v_{t+1}=v_t+h d_t p_{t+1},
$$

$$
W_t(v)=n^2[e_t^2\langle v,Lv\rangle/2+U(e_t v)],\qquad
d_t=(e_te_{t+1})^{-1}.
$$

All gradients below use the real counter inner product with angular weight one half. At a four-tick boundary transform to the midpoint coordinate $q=v_t-hd_3 p_t/2=(x_t+x_{t-1})/(2a)$. This is a canonical shear at the boundary. Let $c=1/a^2$, $d=1/(ab)$ and $l=1/b^2$. The map on $(q,p)$ has a symmetric succession of drift lengths $c/2,d,l,d,c/2$ in units of h, alternating with four kicks from $W_a,W_b,W_b,W_a$. This symmetry makes odd-order terms vanish in its formal modified Hamiltonian.

## Matching coefficients

Write $A=c+2d+l$, $s_i$ for cumulative drift before kick i and $g_i=\nabla W_i(q)$, $H_i=\nabla^2W_i(q)$ for the four potentials in order. Let $G=\sum g_i$. The position immediately before kick i is

$$
q_i=q+hs_i p-h^2\sum_{j<i}(s_i-s_j)g_j+O(h^3).
$$

Substitute in the four kicks. The resulting position has cubic term $-h^3\sum_i s_i(A-s_i)H_i p$. The momentum has cubic term

$$
h^3\left[\sum_{i>j}(s_i-s_j)H_i g_j-
\frac12\sum_i s_i^2\nabla^3 W_i[p,p]\right].
$$

Compare with the time-h flow of $H_0=A\langle p,p\rangle/2+\sum_i W_i(q)$. Its cubic position term is $-h^3 A^2\sum_i H_i p/6$. Its cubic momentum term is $h^3[A\sum_i H_iG-A^2\sum_i\nabla^3W_i[p,p]]/6$. Symmetry implies the weighted first moments of each repeated potential have mean $A/2$. The difference in the cubic terms is exactly the Hamiltonian vector field of

$$
H_2=\frac12\sum_i\left[\frac{A^2}{6}-s_i(A-s_i)\right]\langle p,H_i p\rangle+
\frac{A}{12}\langle G,G\rangle-
\frac12\sum_{i>j}(s_i-s_j)\langle g_i,g_j\rangle .
$$

For four physical ticks the formal autonomous generator is therefore $(H_0+h^2H_2)/4+O(h^4)$. When all periodic factors are one, $H_2/4$ reduces to $\|\nabla W\|^2/12-\langle p,\nabla^2W p\rangle/24$. This agrees with expansion of the linear drift-kick-drift oscillator.

## Keeping the exact free part

In the stable positive-frequency band the free four-tick map has the principal logarithm with Hamiltonian $E_F$ defined by angular frequency times positive branch action, evaluated in the original two-slice variables. The canonical transformation above preserves the symplectic area since $x_t=a q+h p/(2a)$ and $x_{t-1}=a q-h p/(2a)$. In the original pair the symplectic form uses $-dx_t\wedge dx_{t-1}/h$. Thus the principal logarithm in the centered coordinates agrees with the same free energy. The zero mode has the continuous shear limit.

Let $H_2^0$ denote the preceding expression with U set to zero. The tested sum is

$$
E_* = E_F + n^2\overline{U(e q)} + \frac{h^2}{4}(H_2-H_2^0).
$$

The overbar averages all four phases at a single midpoint coordinate. The correction subtracts the free term already included in $E_F$. It uses no measured energy discrepancy. We also evaluate $(H_0+h^2H_2)/4$ directly without restoring the exact free generator. A formal series computed at fixed spatial operator need not remain uniformly accurate on high frequencies as the grid is refined.

## Computing the gradient and Hessian differences

At a given phase e the free gradient is $n^2e^2 Lq$ and the nonlinear addition is $-n^2 e F(e q)$, where F is the original nonlinear force. For the two distinct phases write $g_a,g_b$ for the total gradients. The gradient contribution to $H_2$ is

$$
\left(\frac A3-\frac{2d+l}2\right)\|g_a\|^2+
\left(\frac A3-\frac l2\right)\|g_b\|^2+
\left(\frac{2A}3-(2d+l)\right)\langle g_a,g_b\rangle .
$$

For the Hessian contribution one needs the second directional derivative along p. Put $s=Tq_0,t=Tp_0$ for the filtered means. Let $M(q)$ be the quadratic spatial difference density evaluated on the filtered mean and angular amplitudes. Denote its polarized bilinear form by $M(q,p)$. With $b_*(s)=s/\sqrt{1+s^2}$ the nonlinear second derivative of the potential density in $W_e$ is

$$
-\gamma n^2 e^2[
e^2 b_*''(es)t^2 M(q)+4e b_*'(es)t M(q,p)+2b_*(es)M(p)]
+5e^6s^4t^2/n^2.
$$

The coefficients in this expression and in the gradient norm are evaluated independently of the trajectory. No detector value affects either kick or drift.
