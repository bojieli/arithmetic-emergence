# Estimating the phase change due to the spatial mean

The fields and detector are defined in [R290](../../round290/late/report.md). Let $j$ index ticks, $P$ count periods of four ticks, and $h=.2/n$ be the tick duration. The free scalar recurrence for the homogeneous mode has a periodic solution $e=(a,2-a,2-a,a)$ with $a=2/(2+.04 f_0)$. Write the spatial average of the field as $e_j v_j$, and define

$$
p_j=e_j e_{j-1}(v_j-v_{j-1})/h,\qquad d_j=1/(e_j e_{j-1}).
$$

Subtracting the equation for $e$ from the equation for the average field gives two exact identities in the presence of nonlinear acceleration $F$,

$$
p_{j+1}=p_j+h n^2 e_j\overline F_j,
\qquad v_{j+1}=v_j+h d_{j+1}p_{j+1}.
$$

The initial three waves have complex amplitudes $A_i$, momenta $k_i$ and free four-tick profiles $X_{i,j}$ of unit initial value, each supplemented by its real-field conjugate. Only conjugate pairs survive the spatial average at second order. Using the quadratic acceleration kernel from [R272](../../round272/bare/methods.md), the leading period-averaged source becomes

$$
G=\frac{1}{4}\sum_{j=0}^3 e_j\sum_i 2\gamma L(k_i)T(k_i)^2|A_i X_{i,j}|^2.
$$

Here the full stencil is used. Replace the source and $d_j$ by their period averages $G$ and $\bar d$. Ignoring the launch offset and terms subleading in P then gives

$$
p_{4P}\simeq4h n^2 G P,\qquad v_{4P}\simeq .32\bar d G P^2,
\qquad Q_0\simeq \tfrac12\bar d p_{4P}^2.
$$

The coefficient .32 in the displacement is $8h^2 n^2$ and happens to equal the chosen coupling.

## How the displacement modifies phases

Hold $v$ fixed within one period. The quadratic force coupling the uniform displacement to wave $k$ changes the upper-left entry of the tick matrix by $.08\gamma e_j L(k)T(k)^2 v$. Differentiate the ordered four-tick product $M(k;v)$ at zero. Since $\operatorname{tr} M=2\cos\theta$, the shift per unit displacement is

$$
s(k)=-\frac{\operatorname{tr}M'(k;0)}{2\sin\theta(k;0)}.
$$

For the four incoming waves $k_i=(q,q,k,-2q-k)$ the accumulated change in their summed phase is approximately

$$
D=\frac{.32\bar d G P^3}{3}\sum_{i=1}^4 s(k_i).
$$

The transient with a pair replaced by a free mode of momentum $k_i+k_j$ on branch $\tau$ uses $\tau s(k_i+k_j)$ in place of $s(k_i)+s(k_j)$. This accounts for both the four-wave phase and the beat phase. In [R284](../../round284/asymptotic/theorem.md) the fixed-background response is a sum of geometric series. For a term with mismatch $\alpha$, add the approximation

$$
P\int_0^1 e^{-i\alpha P u}(e^{-iD u^3}-1)\,du
$$

to its geometric sum. Use 4096 midpoint samples, correcting the principal term and transients with $|\alpha|<10^{-4}$. Retain the original overlaps and all other fixed-background terms. The use of a slow displacement, omitted higher orders, approximate integrals and unchanged overlaps make this an exploratory approximation. It has no certified error bound.
