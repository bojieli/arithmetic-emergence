# Separating three input products and two dynamical routes

Use the [full diagonal evolution](../../round290/late/methods.md) with periodic tick coefficients, arbitrary real initial fields on two slices, and the full stencil. Write $k_j=2\pi j/N$ for the angular frequency of label j. To simplify notation in this section, $L(j)$ and $T(j)$ mean the spatial symbols evaluated at $k_j$.

## Counting input powers

Launch the positive-frequency inputs $Ae^{i\phi}$ at q and B at r along with their real-field conjugates. In the amplitude expansion give A weight one and B weight two. The low-order routes to the fourth harmonic when $r=2q$ all have weight four,

$$
B^2,\qquad A^2 B e^{2i\phi},\qquad A^4 e^{4i\phi}.
$$

They land at $2r,2q+r,4q$ respectively when r shifts. At the small indices tested here there is no modular alias among these target labels when detuned. All three require positive incoming factors at weight four. A negative incoming factor would reduce the label below the target at that weight. The 12-point discrete Fourier transform over $\phi$ extracts orders 0, 2 and 4. Higher terms in amplitude can also reach those same phase orders, including orders that coincide modulo 12.

At each target take the current and preceding normalized Fourier coefficients X and Y. The free predecessor ratio p selects the positive-branch coordinate $(Y-\bar p X)/(p-\bar p)$ as in [R296](../../round296/phase/methods.md). We preserve its complex phase in the laboratory convention. Predicted peak means the largest complex magnitude over all readouts. The complex error is the greatest magnitude of the difference over the same readouts, divided by the predicted peak. An observed target can have the correct magnitude and the wrong phase.

## Recurrence

Let $\mathcal L_j[F]$ denote the solution with zero initial slices of

$$
u_{t+1}=(2+.04[f_t-L(j)])u_t-u_{t-1}+.04 F_t.
$$

Let X and Y now denote the freely propagated inputs at q and r with launch amplitudes A and B. The source kernel for two distinct labels is

$$
K(i,j)=\gamma T(i)T(j)T(i+j)[L(i)+L(j)+L(i+j)].
$$

Define the intermediate solutions

$$
U=\mathcal L_{2q}[K(q,q)X^2/2],\quad
V=\mathcal L_{3q}[K(q,2q)XU],\quad
W=\mathcal L_{q+r}[K(q,r)XY].
$$

The $B^2$ coefficient propagates the source $K(r,r)Y^2/2$ at $2r$. The $A^2 B$ coefficient at $2q+r$ propagates the sum $K(q,q+r)XW+K(r,2q)YU$. These are the contributions that become $1+3$ and $2+2$ at exact label matching. The $A^4$ coefficient at $4q$ propagates

$$
K(q,3q)XV+K(2q,2q)U^2/2+J(q)X^4,
$$

with

$$
J(q)=-\frac{\gamma}{2}T(4q)T(q)^4
[4L(q)-3L(2q)/2-L(3q)+L(4q)].
$$

The final term comes from differentiating the fifth-degree part of the local potential. For a single plane wave s the directed edge density is $[L(q)-L(2q)/2]s^2$. Differentiating its coupling to $s^3$ produces three times this coefficient plus the edge term $L(q)-L(3q)+L(4q)$. The sixth-power potential first contributes force at degree five. The independent [vertex check](vertices.py) evaluates the spatial edge sums directly and compares them to these formulas.

## Interventions and relabeling

The intervention removes only the Fourier components of the nonlinear force at the selected label and its negative. The linear part is retained. In the predictor this sets the corresponding generated U, V or W to zero. Suppressing $2q$ does not erase a preexisting B at that same frequency. When r equals $2q$, suppressing $3q$ eliminates both V and W. With detuning they are distinct interventions. This is a spatially nonlocal modification of the law.

The numerical solver projects the nonlinear force before the final filter onto cosine and sine, multiplies those coefficients by the corresponding filter eigenvalue and subtracts the resulting field after filtering. In the source the variable keep stores the signed label to suppress, with zero disabling the intervention. All other modes continue to evolve. The zero-coupling controls retain the sixth-power potential.

The label permutation that exchanges $4q$ and $5q$ changes only the readout. The experiment also compares physical input changes corresponding to reflection and multiplication by three. The [arithmetic and symmetry argument](theorem.md) explains why those operations are different tests.
