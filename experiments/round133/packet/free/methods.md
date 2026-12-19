# Freely generated field and exchange of momentum

## Equation and preparation

Start with the same [five-counter affine model](../methods.md) and the same [CUDA acceleration](../packet.cu) as the held-field study. Set the prescribed drive and source-only reference used for subtraction there to zero. Both the ordinary field and its previous slice start at zero. The two angular sectors have no direct term linear in the other wave. They interact through the ordinary field that they generate. All three sectors respond throughout the run.

For each geometry there are three evolutions. One contains the probe alone. One contains the source alone. The joint history starts with the sum of their initial fields. Each history advances without knowing the other two. The solver reads isolated fields to make predictions. No prediction enters the dynamical force. The terms **source** and **probe** describe which packet we monitor as a clock. Both packets generate ordinary waves, both move and both can change in response to the other.

The visible domain is periodic with X and W periods 160 and 160 except in the enlarged control. The state is constant along visible y, including all counter changes induced by steps along that direction. Launch angular harmonic 1 with amplitude 0.01 at $(0,0)$ and harmonic 2 with amplitude 0.03 at $(36,vT/2)$. Here $v$ is the probe speed in W and $T=51.2$. For X separation $X'$ from the center and $r=|X'|/5.5$, multiply the transverse Gaussian by a factor one for $r\le2$, $\cos^2[\pi(r-2)/2]$ for $2<r<3$, and zero otherwise. The W width is 10. Use periodic distances. At both initial times the X supports have radii 16.5 and therefore a gap of three. There is no initial contact. The Gaussian factor along W has small periodic tails.

The lowest angular cell vectors and previous temporal eigenvectors are computed from the free dispersion. A Fourier transform in W and five-site Bloch transform in X predict the isolated packet's action center. Solve for the initial W wave number with the target slope on the full observation interval. The finite-width correction differs from the held-field calibration. We use 32 offsets on either side of the central index and a separate 44-offset estimate. Velocities are independently remeasured on each isolated nonlinear history. The controls and chronology are in the [protocol](protocol.md).

## What one packet does to another

Write $z$ for the isolated complex probe and $y$ for its counterpart in the joint history. The ordinary mean of the isolated source is $m_s$. With $T_f=1-L/C$, let $S_s=T_fm_s$. At each time let $a_i=\mathrm{Im}(\bar z_{i,t}z_{i,t-1})/\Delta t$, $A=\sum_i a_{i,0}$, and let $B$ be the centered derivative over five sites. Measure

$$
 I=\frac{\Delta t}{A}\sum_{t,i} a_{i,t}S_{s,i,t},\qquad
 G=\frac{\Delta t}{A}\sum_{t,i}a_{i,t}(BS_s)_{i,t}.
$$

These time sums include every tick preceding the final observation. The ordinary signal comes solely from a separate unforced source history. Neither a static Green function nor an assumption of a point source enters the prediction. For carrier frequency $\Omega$ and R129 uniform sensitivity $R$, test $-R\Omega I$ for phase and $R\Omega G$ for impulse per action. Finite bandwidth and a time-dependent, nonuniform source limit these approximations.

A broad detector sums a harmonic against its transverse cell and launch envelope translated along the prescribed unforced path, with the carrier demodulated. The probe lag relative to the isolated history is measured by minus the argument of the joint-to-isolated signal ratio. The isolated negative phase slope gives $\nu$. A separate global comparison uses

$$
 \mathcal C_t(z,y)=
 \frac{\langle z_t,y_{t-1}\rangle-\langle z_{t-1},y_t\rangle}{2i\Delta t},
 \qquad \delta\theta_t=-\arg\mathcal C_t.
$$

The product is conjugate-linear in its first argument. For $y=z$ this expression before taking the phase equals the real action $A$. The global comparison requires the full reference wave and is distinct from the broad detector. The action center follows the argument of its first circular moment. The bend compares final and initial quarter slopes. The signed momentum of the angular component is $P(z)=\mathrm{Re}\langle Bz_t,z_{t-1}\rangle/\Delta t$.

## A prediction using only the isolated waves

For a frozen ordinary configuration the angular part of the one/four or full force is a real self-adjoint operator in the angular mode. The additional macroscopic acceleration caused by the isolated source is approximated by

$$
 V_s z = \gamma n^2 B_D(b(S_s),z),\qquad b(S)=S/\sqrt{1+S^2}.
$$

The operator $B_D$ sums the appropriate angular differences times the edge weight and the sum of both endpoint values of $b$. It is independent of the translation derivative $B$. To leading order in the interaction, subtract the two angular equations and project on the isolated wave. Self-adjointness of the common part cancels it in the difference of consecutive overlaps. The corresponding first variations are

$$
 \delta\theta=-\frac{\Delta t}{2A}\sum_t\mathrm{Re}\langle z_t,V_{s,t} z_t\rangle,\qquad
 \delta p=-\frac{\Delta t}{A}\sum_t\mathrm{Re}\langle Bz_t,V_{s,t} z_t\rangle.
$$

The impulse formula uses the fact that the bare angular operator commutes with a five-site translation and the derivative is skew-adjoint. These expressions omit changes of the ordinary field induced by joint propagation, the response of the probe to its altered self-field, nonlinear mixing through $b$, and higher orders in the angular perturbation. In a weak response these terms can be small. The identities use sums over an extended independent probe and allow the source to change during the encounter.

The leading ordinary source is quadratic in the source amplitude and linear in $\gamma$. The resulting response of the probe per unit action is then quadratic in both $\gamma$ and the source amplitude. This motivates halving either amplitude separately. The source amplitude should enter quadratically while the normalized response should be nearly insensitive to the probe amplitude.

## Transverse momentum accounting

At each readout subtract the transverse momentum of the isolated probe from the corresponding angular momentum in the joint history, and repeat for the source. For the ordinary mean use

$$
 \Delta P_0=2[P(m_{\mathrm{joint}})-P(m_{\mathrm{probe}})-P(m_{\mathrm{source}})].
$$

Averaging the real-counter product over the five residues gives one ordinary product and half each complex angular product. Multiplying through by two gives the stated factor. It is fixed by this normalization, without fitting. This ordinary contribution includes interference of the two ordinary waves. It can be nonzero even when the ordinary field in the joint history is nearly the sum of the two isolated fields.

The reported residual divides the largest absolute sum of the three contributions by the largest probe change over the same sampled times. It is not a comparison of terminal values alone. Omitting the ordinary term gives a second diagnostic. Only discrete translations are exact symmetries of the local graph. A skew finite-difference generator need not obey a product rule, so this particular momentum sum is not assumed to be exactly conserved. The [measurement follow-up](translation/protocol.md) changes the derivative and leaves all evolution unchanged.

The finite grid has a strict dependency range of at most 15 microscopic sites per tick for this update. One filter, one edge sum and an outer filter suffice. This bound is much faster than the low-frequency neutral signal speed. Finite propagation of the stencil does not rule out all periodic influences over the observation time. The enlarged periodic box is an empirical check. A y-invariant encounter has cylindrical propagation and does not test an asymptotic three-dimensional inverse-square law.
