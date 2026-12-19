# Energy and transport in the periodic slab

## Measured systems

The [field reduction](../../round133/packet/methods.md) uses a scalar mean plus angular harmonics 1 and 2 of a real five-counter field. The corresponding real inner product at each site gives unit weight to the real mean and half weight to each complex mode. The spatial sum below uses area element $h^2$ for $h=0.2/n$. All reported energies refer to the scaled fields in a y-invariant slab. They are neither three-dimensional totals nor measured astrophysical energies.

The bare operator is $L=kL_1+HL_5$, with $k=K/n^2$, $H=1+K-k$ and $K=0.20890894205034952$. On the visible X,W grid a spatial link contributes center minus neighbor. The hidden y links at distance j give a diagonal $2[1-\cos(2\pi rjx/5)]$ for angular harmonic r and vanish on the mean. The full interaction uses L, the one/four interaction uses $D=k(0.8L_1+0.2L_4)$. The potential U and its force use the neutral filter, saturating function and sixth-power term specified in the linked field reduction. In scaled variables the nonlinear potential per site is $-\gamma b(S) M(v)+S^6/(6n^4)$, averaged over the real counters. The gradient uses the weighted real inner product.

With F the negative gradient of U, the change of the field x at discrete step t is

$$
x_{t+1}-2x_t+x_{t-1}=0.04[f_t x_t-Lx_t+F_t] .
$$

There is no ordinary field at launch. The emitted field can carry energy. At the same time, $f_t$ varies periodically, so a genuine source of temporal work is present in these variables. Total conservation cannot be imposed to define an unobserved term.

## The positive free spectral energy

At each measurement compute the free four-tick transfer T at the instantaneous spatial mode. Its matrix entries $a,b,c,d$ are in row order. Write $\theta=\arccos[(a+d)/2]$. Use the positive quadratic from [the closed cell](exact.md). In a numerically stable form, for current and previous coefficients x,p,

$$
Q=\frac{(-b)\theta}{8h^2\sin\theta}
\left[\left|p-\frac{d-a}{2b}x\right|^2+
\frac{\sin^2\theta}{b^2}|x|^2\right].
$$

At zero spatial eigenvalue take $Q=(-b)|p-x|^2/(8h^2)$. The spatially uniform mean has no restoring force at this band edge. It can carry kinetic energy without any gradient or outbound wave. We keep this one mode separate throughout.

To evaluate Q, transform W and the X cell index using a double-complex FFT and retain the five X residues. At each cell momentum diagonalize the Hermitian five by five matrix for the remaining X and hidden y contribution, then add the W eigenvalue. The complex Jacobi solver checks the eigen-equation and orthogonality. The FFT is unnormalized, so sums of squared coefficients are divided by the product of transform lengths. Multiply by the counter weights and spatial area element. This calculation samples every spatial frequency in the simulated box. It does not use a fitted mass, assumed carrier, center velocity or envelope during evolution.

We check launch energy independently using the CPU transform in branch.cpp, based on [R165](../../round165/quadrature/methods.md). The CPU transforms the separable envelope and retains W spectral weights greater than $10^{-23}$. For a paired launch, the X centers are integer multiples of five sites and translations preserve these energy sums. Launch action is also checked separately. The matched energy formula need not be invariant when the nonlinear coupling is enabled.

## Interaction corrections

Let $e_t$ be the positive periodic zero-mode solution with sequence $e_0,e_1,e_1,e_0$ and mean one, as in [the closed cell](exact.md). Use these three candidate totals in the main comparison,

$$
E_F,\qquad E_F+n^2 U(x_t),\qquad E_F+n^2 \bar U(v_*),
$$

where $E_F$ sums Q, $v_*=(x_t+x_{t-1})/(2e_0)$ at each strobe and $\bar U(v_*)=\frac14\sum_{j=0}^3 U(e_j v_*)$. A separate averaged candidate uses this same centered nonlinear energy with a leading averaged free part, $A\|p_t\|^2/2+B n^2\langle v_*,Lv_*\rangle/2$, with A, B and p defined below. Neither the instantaneous nor the centered U is assumed to be a conserved quantity by itself.

We record the largest absolute departure of each total from its launch value. The two transfer scales are the largest measured nonuniform mean energy and the largest absolute change in total angular energy. Comparing excursions on both scales avoids calling a small fraction of a large initial energy a successful account of a much smaller transfer.

## Local work identity at every tick

A distinct local measurement resolves flux. Write $v_t=x_t/e_t$, $p_t=e_t e_{t-1}(v_t-v_{t-1})/h$. Define the averages $A=\overline{1/(e_t e_{t-1})}$ and $B=\overline{e_t^2}$ over one period. Cancellation of the homogeneous recurrence gives

$$
p_{t+1}-p_t=h n^2[-e_t^2 Lv_t+e_t F_t] .
$$

For a mask w on the ordinary field, let $K_{ij}$ be the symmetric nonnegative bare spatial edge weights. The local quadratic is

$$
E_t(w)=\sum_i h^2 w_i\left[
\frac A2 p_{i,t}^2+
\frac{B n^2}{4}\sum_j K_{ij}(v_{i,t}-v_{j,t})(v_{i,t-1}-v_{j,t-1})
\right].
$$

Write $p^+=p_{t+1}+p_t$ and $\delta v=v_{t+1}-v_{t-1}$. Subtracting two consecutive values and symmetrizing the gradient over edges yields three contributions,

$$
W_t(w)=\frac{A h n^2 e_t}{2}\sum_i h^2 w_i p_i^+F_{i,t},
$$

$$
D_t(w)=\frac{n^2}{2}\sum_i h^2w_i
B\,\delta v_i-A h e_t^2 p_i^+ (`Lv_t`)_i,
$$

$$
J_t(w)=\frac{B n^2}{4}\sum_{i,j} h^2(w_j-w_i)K_{ij}
(v_{i,t}-v_{j,t})\,\delta v_i .
$$

The exact update balance is $E_{t+1}(w)-E_t(w)=W_t(w)+D_t(w)+J_t(w)$. W is local work by the nonlinear force. D records the explicit difference between instantaneous periodic evolution and the constant averaged coefficients of the diagnostic. It vanishes for a constant homogeneous solution. J measures signed transport into the mask through crossing bonds. With w equal to one on every site the flux vanishes. For the angular modes we use only that global identity with their real inner products. The four-term identity is independent of the sampled Floquet-energy candidates.

For the nonuniform ordinary field subtract the spatial average from v, p and F before applying this calculation. The projection commutes with L, which kills the constant vector. The removed uniform mode has energy $A\sum_i h^2\bar p_t^2/2$ and work from the mean force. At strobes that energy can be checked independently against the zero spatial mode of Q. The exterior mask is one where the periodic radius is at least 24 and zero elsewhere. Its flux is positive for net outward transfer. Subtracting the mean changes the force term even at sites far from the source, so exterior energy alone need not measure outward transport.

The cross-time gradient product fixes a local convention. It need not be nonnegative site by site and does not exactly equal the nonlocal spectral quadratic. We do not add the measured flux to a spectral total that already counts the whole periodic domain. A positive net flux over a finite circle is evidence of finite-time transport. Return waves, bound fields and the periodic boundary limit any interpretation as escaping radiation.
