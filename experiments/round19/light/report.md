# Can light and massive phase clocks occupy the same relative-coordinate lattice?

A real Maxwell edge field gives two photon polarizations, an extra massless scalar and a series of massive vector modes. All share a limiting base speed of one with the weights chosen here. The scalar survives the gauge constraint. We tested a reflection restriction that removes it at the cost of breaking general translations around the relative cycle.

This is a classical free-field realization of a known compactification mechanism. For the continuum distinction between a periodic circle and reflection projection see [S. Pokorski, Physics of Extra Dimensions as IR Limit of Four-Dimensional Theories, p. 3](https://arxiv.org/pdf/hep-th/0107052#page=3). Our tests concern the anisotropic lattice spacing and the constraints in this model.

## What is supplied?

Keep the paired base with three commuting translations and relative label $s=z_1-z_2$ modulo $p=12/h^2$. Independent access to a relative step is assumed, just as in the rotor experiment. Common moves preserve s and cannot supply the step by themselves. The field here lives on the quotient with coordinates $(x,y,w,s)$. We assign one real gauge variable to each oriented positive edge. Time is continuous. The spacings $a_i$ are h on the three base axes and $h^2$ around the internal cycle in our chosen units. A fixed length converts the area coordinate into a length as in round 18. We do not derive this field from the nonlinear scalar, prove binding, or couple it to matter.

Write $D_i=(T_i-1)/a_i$ for forward differences and $D^\dagger$ for the counting adjoint of the gradient. The link field A and a vertex variable $\phi$ give $E=\dot A-D\phi$ and $B_{ij}=D_i A_j-D_j A_i$. Take the action, up to a common cell-volume factor,

$$
S=\frac12\int dt\left(\|E\|^2-\sum_{i<j}\|B_{ij}\|^2\right).
$$

Periodic $\chi$ acts by $A\mapsto A+D\chi$ and $\phi\mapsto\phi+\dot\chi$. All differences commute, so E and B are invariant. Variation of $\phi$ requires $D^\dagger E=0$. In temporal gauge $\phi=0$ the evolution is $\ddot A=-C^\dagger C A$ with $CA=B$. Since $CD=0$, Gauss's constraint is preserved. The positive energy has a plus sign between the same two terms. A bad longitudinal electric initialization continues violating Gauss's law and must be excluded.

## Counting the modes

At nonzero total lattice momentum, the difference column d has entries $(e^{i\theta_i}-1)/a_i$. Direct multiplication gives

$$
C^\dagger C=(d^\dagger d)I-dd^\dagger .
$$

There is one pure gauge direction. Gauss's law removes the corresponding velocity. The three remaining oscillators have

$$
\omega^2=Q^2+M_j^2,\qquad Q^2=\sum_{i=1}^3 \frac{4\sin^2(k_i h/2)}{h^2},
\qquad M_j=\frac{2|\sin(\pi j/p)|}{h^2}.
$$

This is the round 15 constrained scalar rotor spectrum. It equals the positive rotor stiffness in round 18 without that model's additive one in squared frequency. Adding a local $\|A\|^2$ term would break this gauge symmetry. At fixed j the mass parameter tends to $2\pi|j|/12$. We use mass here to mean a rest frequency. Reality pairs opposite Fourier labels. At the fully uniform four-momentum the curl vanishes and there are global zero-frequency degrees of freedom. The propagating count excludes this exceptional point.

For $j=0$ and nonzero base momentum two oscillators are transverse in the base and have the usual photon kinematics. The third is the internal component $A_s$, a scalar under base rotations in the continuum limit. The cycle integral $h^2\sum_s A_s$ is unchanged by periodic gauge transformations because all differences telescope. The scalar wave can propagate even though a detector measuring only purely base E and B cannot see it.

For $j\ne0$, remove the half-edge phases from the Fourier amplitudes. Let $\mathbf Q$ have entries $2\sin(k_i h/2)/h$ and use the signed internal momentum M. The third polarization at $Q>0$ is proportional to $(M\mathbf Q/Q,-Q)/\omega$. The base part is longitudinal. Its divergence is canceled by the internal component. Deleting that component alone would leave a constraint residual $|M|Q/\omega$ for the normalized polarization. At zero base momentum the three physical polarizations are all in the base. A detector that averages over s instead projects out every nonzero j.

## Two controls

Vary the weight on $|B_{is}|^2$ from one to η, leaving the electric term fixed. Gauge invariance remains exact. For positive η the two base-transverse frequencies squared become $Q^2+\eta M^2$, while the third is $\eta(Q^2+M^2)$. The speeds no longer agree unless η is one. At η zero the third mode has no restoring force. Gauge invariance does not choose the common speed.

For a different control identify s with −s, keep gauge functions and base edges even, and require $A_s(s)=-A_s(-s-1)$ on oriented internal edges. Even vertices differentiate to odd edges. At even p there are $1+p/2$ independent vertex values and $p/2$ independent internal edges per base site. Only the uniform vertex mode has zero internal derivative. Hence at nonzero base momentum the physical count is $2+3p/2$ instead of $3p$. The zero scalar is gone, and each positive internal standing wave gives one massive vector. This extra assumption changes the observable arithmetic because general shifts around the cycle no longer preserve the restricted space.

## Checks and scope

Run python3 run.py. The standard library code constructs the curl at all 7,776 Fourier points of three finite tori, with periods 12, 48 and 192. Numerical ranks agree at every point. The largest absolute matrix discrepancy was $4.55\times10^{-13}$ or less. Independent real-space leapfrog runs on two tori start with random link fields and coexact electric fields. The maximum Gauss residual was below $5.8\times10^{-14}$. The curl and cycle integral changed by less than $5\times10^{-15}$ under a random gauge transformation. The relative drift of the exactly conserved discrete quantity $\langle E_{n-1/2},E_{n+1/2}\rangle+\|CA_n\|^2$ stayed below $3\times10^{-16}$. A deliberately longitudinal velocity gave residuals above 11. Direct rank tests of the two parity constraints and all standing-wave gradients check the projection.

For harmonics 1, 2, 3, 6 and three axial directions plus (1,2,2), choose continuum momenta for target speeds 0.6 and 0.8. Compute group velocity $v_i=\sin(k_i h)/(h\omega)$ and the moving phase ratio $R=(\omega-\mathbf k\cdot\mathbf v)/M_j$ along the packet center. These are narrowband calculations. At target 0.8 the largest $|R-\sqrt{1-|\mathbf v|^2}|$ fell from 0.02134 at spacing 1/4 to 0.00004757 at 1/128. At the finest spacing the largest speed error was 0.000120. Three unit-spacing cases exceed the base Brillouin zone and are flagged as aliased. Their unwrapped phase comparison is not physical. The quoted range excludes them. A phase clock requires a detector with internal resolution. No localization or interaction of the clock follows from this plane-wave experiment.
