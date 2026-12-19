# Moving launch and readout

## The microscopic rule

The R368 solver evolves a real coordinate q and a conjugate momentum P at each site $(x,y,w,z)$. Each of x,y,w has period N and z has period 5. A unit step in y also increments z by x modulo five. Write $S_{j,a}$ for the sum of forward and backward shifts by j along axis a. In lattice units define

$$
L_0=\frac{6-\sum_{a,j}b_j S_{j,a}}8,
\quad (j)=(1,4,6,9,11,14,16),\quad
(b_j)=\frac{(73920,13860,-9240,-2464,2016,264,-231)}{78125}.
$$

Write $D_a q_i=q_{i+5a}-q_i$ and $B_a q_i=2q_i-q_{i+5a}-q_{i-5a}$. Shifts by five preserve z. In the bulk the energy is

$$
H=\frac12\sum_i\left[P_i^2+q_i(L_0q)_i+V(q_i)\sum_a\left(\frac{(D_a q_i)^2}{25}+\frac{(B_a q_i)^2}{300}\right)\right].
$$

With $t=\tanh q$, the coefficients are $C(q)=\exp(t+t^2/2)$ and $V(q)=\exp[\tfrac12\tanh(4t)]$, corresponding to h=.5 and d=2. The canonical coordinate is $Q(q)=\int_0^q C(v)^{-1}\,dv$. Thus $\dot q=C(q)P$ and $\dot P=-C(q)\,\partial H/\partial q$. A free control sets C and V identically to one. The reported energy is divided by five when summed over internal labels. It includes the scalar and all harmonics. The solver uses centered momenta for diagnostics and a staggered momentum step. Coordinate drift at fixed momentum is integrated by four stages. The r=1 carrier is a diagnostic and launch choice, with every label retained during evolution.

The primary simulations freeze the field beyond radius N/2−16 and damp the momentum over the preceding 1.25R. The friction coefficient rises quadratically from zero to .5. Reported loss sums friction times squared centered momentum over the evolved sites and time. The relative balance error uses the largest absolute deviation of energy plus accumulated loss from launch energy. The sponge can change a trajectory. A small balance error does not exclude that effect.

## Initial data

The radial source profiles and five-component eigenvector v come from [the original preparation](source.md). The lowest r=1 band has $m=0.35943567068$. The initial angle is $\chi=2\pi z/5+k(w-N/2)$. With radial matter profile ψ and initial scalar s, set

$$
q=s+\sqrt{10/m}\,\psi v_{x\bmod5}\cos\chi,
\qquad P=m\sqrt{10/m}\,\psi v_{x\bmod5}\sin\chi .
$$

This changes phase across W without preparing a contracted profile or supplying the target velocity. The scalar-unseeded case omits s. The alternate momentum quadrature replaces m in the prefactor of P with $\sqrt{m^2+L_W(k)}$ while retaining the q normalization. Here

$$
L_W(k)=\tfrac14\sum_j b_j(1-\cos jk)+u/25+u^2/300,\qquad u=2-2\cos5k.
$$

Since $\sum b_j j^2=0$, the coefficient of $k^2$ is one. The comparison speed of long scalar waves in vacuum is therefore one. The free linear plane-wave dispersion at step δ is $2\arcsin(\delta\sqrt{m^2+L_W}/2)/\delta$. Its derivative is a reference group speed, not the measured speed of a finite nonlinear packet.

## Position, size and phase

At each three-dimensional site, define $Q_1,P_1$ by averaging the canonical fields against $e^{-2\pi i z/5}$. Evaluate the canonical integral by the same five-point quadrature as R368. Define $\bar q$ as the internal average, $\Omega=m C(\bar q)$ and

$$
A=\Omega |Q_1|^2+|P_1|^2/\Omega,\qquad Z=m Q_1+iP_1 .
$$

The free control uses Ω=m. A is a positive approximate action. It need not be conserved under the nonlinear law. First moments of A give the three-dimensional center. The full RMS radius is the square root of the central second moment of A. We additionally compute the energy centroid, a local action centroid and a weighted centroid including the second harmonic. The aperture center translates along W with the first moment of A. Transverse coordinates are fixed at launch. No wrapping correction is needed for the reported short runs because the center and its core remain within the box.

A second reduction projects Z onto v with a Gaussian weight of standard deviation R/3 about that moving center. The sum is truncated to a cube extending at least 2R per side from its center. We unwrap the negative argument of this complex sum. The clock rate is its fitted slope on the second half of the run. Two other readouts use a point interpolated between adjacent W sites and a Gaussian projection with the initial spatial phase gradient removed relative to the moving center. We separately fit position and phase against model time. No measured phase enters the position estimate.

All clock comparisons divide by the corresponding slope of the rest run with identical preparation, box and numerical settings. The diagnostic error is the rate ratio divided by $\sqrt{1-v^2}$ minus one. The ratio test at 1% is absolute in the rate scale. When the expected slowdown is small a passing ratio can still represent a large error in the slowdown itself. A moving coherent phase does not establish a universal clock.
