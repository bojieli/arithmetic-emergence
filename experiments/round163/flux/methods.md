# Testing the normalization of a low-frequency source

## Experimental system

This test uses the [R133 update](../../round133/packet/methods.md) and the [free two-packet readout](../../round133/packet/free/methods.md). There are two active spatial coordinates with periodic extent 160 and an internal counter with period five. A hidden third spatial direction has invariant visible fields but contributes to the angular shifts. Each history evolves a real ordinary mode and two complex angular modes. The potential includes a sixth-power restoring term and a scalar interaction with strength 0.001. Both the force and all readouts retain their original signs. We include no prescribed ordinary field. Compare the one/four interaction with the full density at identical launch data. Each individual run uses just one interaction.

Write $h=0.2/n$, $k=K/n^2$, $H=1+K-k$, with $K=0.20890894205034952$. At a fixed angular index $r$ let $D_j$ be the positive sum of forward and backward edge differences at distance $j$. Along the invariant coordinate the contribution is multiplication by $2[1-\cos(2\pi r jx/5)]$ with integer site index $x$. The bare spatial operator is $L=kD_1+HD_5$. The full interaction uses $D=L$. The one/four interaction uses $D=k(0.8D_1+0.2D_4)$. In each case $J_D=\langle z,Dz\rangle$ is the integrated spatial difference strength of the initial angular field $z$. A factor of one half converts a complex angular norm to a mean real square over the five counters. Constant convention factors cancel in normalization within each assignment.

Each independent and joint history advances at time step $h$ for 51.2 units. The unforced temporal transfer depends periodically on the tick. The bare linear equation of a spatial mode of eigenvalue $\lambda$ is

$$
u_{t+1}=[2+0.04(f_t-\lambda)]u_t-u_{t-1}.
$$

The four constants $f_t$ and their derivation are unchanged from R133. The coarse, primary and fine resolutions have $n=2,4,8$. The launch center of the probe is at $(0,0)$ and its harmonic is 1, except when harmonics are exchanged. The source is at $(36,\Delta W)$ with $\Delta W=0,\pm14$. Both X envelopes are tapered Gaussians with width 5.5 and disjoint initial supports. Both W envelopes have width 10 except for the width controls, which alter the source only. At launch the two visible angular waves have disjoint counter harmonics. They interact through the ordinary mode.

## Spatial counterpropagation

The real transverse envelope includes the positive lowest cell eigenvector. The axial factor is

$$
W(v)=e^{-v^2/(2s^2)}
\left[\sqrt{(1+j)/2}\,e^{iqv}+i\sqrt{(1-j)/2}\,e^{-iqv}\right],
$$

where $v$ is periodic displacement from the source and $q$ is a **physical** wave number, giving phase increment $qh$ per lattice site. The previous slice is the entire current slice times the temporal eigenvector ratio at the carrier. No velocity shift is inserted into the envelope. The two spatial components belong predominantly to the same positive temporal branch.

For an even real self-adjoint operator, the cross term between waves of opposite q has zero real part because the amplitudes are in phase quadrature and the envelope is even. Thus the norm, both spatial quadratics and the free energy are unchanged as $j$ varies. The periodic seam is checked numerically because a wrapped Gaussian is not exactly zero there. The skew axial derivative over five microscopic sites changes sign under reflection. Its two-slice momentum must scale as $j$. We measure the actual discrete momentum. A zero value does not imply that the two constituents remain at rest.

## Free branch energy

As in [R153](../../round153/branchenergy/report.md), diagonalize the four-step transfer at every free spatial eigenvalue. With transfer entries $a,b,c,d$ in row order, define $\theta=\arccos[(a+d)/2]$ and $\zeta=(e^{-i\theta}-a)/b$. Each spectral coefficient pair $u,p$ on the two launch slices has temporal amplitudes

$$
u_+=(p-\bar\zeta u)/(\zeta-\bar\zeta),\qquad
u_-=u-u_+ .
$$

We use

$$
E=\sum_\lambda \frac{\theta}{4h}\frac{\mathrm{Im}\,\zeta}{h}
(|u_+|^2+|u_-|^2),\qquad
A=\sum_\lambda \frac{\mathrm{Im}\,\zeta}{h}
(|u_+|^2-|u_-|^2).
$$

The normalization uses unweighted complex site sums. The physical area factor and real-component factor are common to all trials at fixed n. Ensemble comparisons use the reference at that same resolution. E is an invariant of the selected free stroboscopic evolution. Its conservation under the nonlinear interaction was not assumed.

The C++ solver separates W and X transforms. For X it diagonalizes a five by five Hermitian matrix at each cell momentum. The W transform uses the even Gaussian of the positive traveling case. W modes of squared amplitude at most $10^{-23}$ are omitted. The energy is then shared across j by the reflection argument above. Full norm, bare spatial energy and action are compared with direct grid sums for each j. The CUDA observer also measures both spatial strengths, norm, action and momentum on the actual launch. This validates the grid preparation and normalization without independently measuring E in the GPU run.

At each q the energy-matched amplitude is $0.03\sqrt{E_{00}/E_q}$ with both quantities calculated for unit-amplitude packets. The bond-matched ensemble replaces E by the one/four strength $J_{14}$. In each assignment the reference is centered, width 10, q zero. These amplitudes are shared across force laws. The full-law trial in the second ensemble is matched by the **one/four** weight, even though its own emission uses the full weight.

## Predicting a single encounter

At every tick save an integrated forecast using an isolated source and an isolated probe under the selected law. The ordinary field of the isolated source enters the [first variation of phase and impulse](../../round133/packet/free/methods.md). This is the microscopic model. The probe is measured by comparing its isolated evolution with the probe in the independent joint history. The isolated forecast reads no joint data.

For the normalization test add one auxiliary real wave with both launch slices zero. Give it the ordinary linear equation with extra forcing $\gamma T_f |z_t|^2/2$ in microscopic acceleration units, where $z_t$ is the isolated angular source and $T_f=1-L_0/[12(1+K)]$ with neutral operator $L_0$. This wave experiences neither self-interaction nor backreaction. Apply the neutral filter again at reception. Use the same probe first variation with the linearized filtered wave. Call the resulting impulse or phase B, and write $N=\sum|z_0|^2$. This procedure includes the actual evolution of the intensity and its retardation. It does not compute the full spatial edge pattern of the emission.

With reference values marked by a subscript 0, the prediction for measured response Y is

$$
\widehat Y_Q=Y_0\frac{B/N}{B_0/N_0}\frac{Q}{Q_0}.
$$

The three choices of Q are E, $J_D$ and A. A fourth prediction uses $Y_0 E/E_0$ without propagation correction. Each normalization uses the centered rest gain at the same n, harmonic assignment, interaction and observable. The estimated spatial shape is identical for the three normalization choices within a trial. Failure of a prediction tests the combined normalization, shape approximation and calibration. A good calibrated fit is weaker evidence than a successful prediction requiring no gain.

Finally compare the ratio of two measured impulses at the same launch to the product of the two initial spatial quotients $J_{14}/J_{\mathrm{full}}$ as in [R133](../../round133/packet/free/matrix/methods.md). This separate diagnostic concerns two different force laws.

## Current interpolation

Let $Y_+,Y_-$ denote the signed response at opposite incident currents and $Y_b$ the balanced response. The incoherent estimate is

$$
Y_{\mathrm{mix}}(j)=[(1+j)Y_++(1-j)Y_-]/2.
$$

Any quadratic response in the source wave, for this fixed relative phase, gives

$$
Y_{\mathrm{coherent}}(j)=Y_{\mathrm{mix}}(j)
+\sqrt{1-j^2}\,[Y_b-Y_{\mathrm{mix}}(0)] .
$$

The second formula uses a third measurement to determine the interference term. The values $j=0.6,-0.4$ were held out. This interpolation tests the quadratic dependence at a fixed q and offset and cannot by itself discriminate different source weightings.
