# Differentiating packet collisions about a prescribed initial background

The field is the two-dimensional ordinary component of the [four-phase rule](../../round247/resonance/theorem.md). The initial data for each wave use the [finite Fourier prescription](../../round257/pulses/methods.md). The background is initialized on the two preceding slices with equal displacements. From then on the field evolves with no extra source. In particular the background can disperse, do work on the packets and respond to them. Its subsequent history is an output of the simulation.

## A coefficient method

Denote the packet shapes at unit amplitude by A and B, and initial background by G. Evaluate the complete numerical update at the formal initial data $G+XA+YB$, retaining six coefficients,

$$
U=U_{00}+U_{10}X+U_{01}Y+U_{20}X^2+U_{11}XY+U_{21}X^2Y .
$$

The computation takes place in the real polynomial ring modulo $X^3$ and $Y^2$. No discarded power can contribute to the desired coefficient under addition and multiplication. For coupled fields U and V, for example,

$$
(UV)_{21}=U_{00}V_{21}+U_{10}V_{11}+U_{01}V_{20}
+U_{20}V_{01}+U_{11}V_{10}+U_{21}V_{00}.
$$

For the saturating force, the nonpolynomial operation is the inverse square root of a positive field $D=1+S^2$. Write $D=d(1+t)$ with $d=D_{00}$ and $t_{00}=0$. Since $t^4=0$ in this ring,

$$
D^{-1/2}=d^{-1/2}\left(1-\tfrac12t+\tfrac38 t^2-\tfrac5{16}t^3\right)
$$

as a polynomial of the retained variables. Thus the operations retain every order in the initial background amplitude. The implementation uses six double-precision values per spatial point for each real field. In particular it does not assume that the background is small, rigid or time independent.

The free spectral energy Q and the [centered and corrected energies](../../round231/shadow/derivation.md) are also evaluated in this polynomial ring. Each of the six spatial coefficients of the two initial time slices is transformed independently using cuFFT. For Q the real and imaginary parts are separate polynomials, so the product of a mode with its conjugate is the sum of their squares. The potential, gradient norms and directional Hessian forming the other two totals are computed by local products and the same inverse square root. The coefficient of interest in each detector is its change from launch.

The polynomial method is exact for this Taylor coefficient in exact arithmetic. It is a full spatial simulation, with greater storage than one finite-amplitude run. It is a test of a predictive expansion in probe size. It does not infer the response from a compressed description of the background.

## Independent finite-amplitude detector

Write $D(a,b)$ for the measured energy change with coefficients $X=a\epsilon$ and $Y=b\epsilon$. Sum

$$
R=\frac14\sum_{a=-1,0,1}\sum_{b=-1,1}
(3a^2-2)b D(a,b).
$$

This cancels all terms independent of A, odd in A, or even in B. The leading contribution is $\epsilon^3[D]_{21}$. The next allowed total power is five, so the error after division by $\epsilon^3$ is $O(\epsilon^2)$ at fixed times in exact arithmetic. Using small probes also intensifies cancellation of raw double-precision values. Probe-amplitude variation tests these effects. The direct solver advances six real initial states without any Taylor coefficients. Decimal summation in the scorer reduces additional rounding after the measurements have already been recorded.

At zero background the [separate predictor](../../round257/pulses/methods.md) sums the contributing cubic interactions in Fourier space. It provides an independent scale for the size of each packet signal and a numerical check of the polynomial solution. Both predictors use identical initial packet definitions.

## Symmetry test

For periodic coordinates centered on the grid origin and signed displacement d, launch

$$
G_d(x,w)=g\exp[-(\operatorname{dist}(x,d)^2+\operatorname{dist}(w,d)^2)/(2\sigma^2)].
$$

Here the distance is the nearest periodic coordinate distance. Under $(x,w)\mapsto(-x,-w)$, the field $G_d$ becomes $G_{-d}$. The ordinary equation, initial background predecessor and energy integrals are equivariant under this inversion. The isolated histories at the origin coincide exactly, as do their isolated total energies. The same known pair of packets is added to either background with a nominal central collision at drive period 64. In an auxiliary control the entire launch is reflected, including packet wave vectors and displacements.

If a predictor sees the isolated scalar histories at the origin and the isolated global energies, and knows the common packet settings, it must give one prediction for the two choices of sign. For response vectors separated by peak norm D, at least one prediction error in that norm must be at least D/2 by the triangle inequality. This bound does not apply to a predictor given the full spatial profile, the signed local gradient, the combined-field history or an independent measurement of the background displacement.
