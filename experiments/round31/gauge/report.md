# Can two charged clocks measure winding without following the electromagnetic field?

**Yes, for a relative integer.** Two distinguishable charged fields can reveal a relative winding from a single simultaneous pair of observations along their internal circle. No initial electromagnetic phase, loop history or absolute time reference is needed. The charge ratio determines which integers are distinguishable. Even when the mapping is exact, the weaker field can become too faint to read.

## Which integer does the detector see?

Let the circle have circumference $L=12$. Each field has one harmonic $\phi_i=f_i(R,t)e^{2\pi i r_i s/L}$, where $s$ is the internal coordinate and $R$ is ordinary radius. Charges are $q_i=en_i$, with positive coprime integers $n_i$. Under a local gauge change $\phi_i\mapsto e^{i n_i\theta}\phi_i$. Form the neutral phase
$$
B(s)=\left(\frac{\phi_1}{|\phi_1|}\right)^{n_2}
     \left(\frac{\phi_2^*}{|\phi_2|}\right)^{n_1}.
$$
This measurement requires both fields to be nonzero and a detector sensitive to their coherent product. For two simultaneous measurements at the same radius,
$$
B(0)^*B(L/12)=\exp\!\left[\frac{2\pi i}{12}(n_2r_1-n_1r_2)\right].
$$
The phases acquired by the two radial profiles can differ arbitrarily. Each cancels against its own phase at the other endpoint. In the [one-clock experiment](../../round29/feedback/report.md) estimating an electromagnetic correction required an initial branch and a sufficiently fast time record. The second clock replaces those requirements with a second physical field.

A large gauge transformation changes $(r_1,r_2)$ by $b(n_1,n_2)$ for any integer $b$. The full integer $D=n_2r_1-n_1r_2$ is invariant. Conversely two pairs with identical $D$ differ by such a shift because $n_1,n_2$ are coprime. For the winding pair this exactly characterizes the ambiguity. The two-point phase only determines $D$ modulo 12. If the reference is calibrated in the preparation convention, the target map has $12/\gcd(n_2,12)$ distinct outputs. At charge ratio $1:2$, target windings $r$ and $r+6$ produce the same phase. At $2:1$ all twelve are distinct. These statements concern this particular phase observable. Other measurements, such as amplitudes or phases at additional separations, can carry extra information. An uncalibrated reference supplies only the relative label.

## How the fields affect each other

Use spherical symmetry in ordinary space, set the radial gauge potential to zero and denote the electric potential by $\Phi$. Write the internal component as $A_s=2\pi b/(eL)+a$ and $d_i=2\pi r_i/L-q_i A_s$. With $p_i=(\partial_t-iq_i\Phi)f_i$ the equations are
$$
\begin{aligned}
(\partial_t-iq_i\Phi)p_i&=\Delta_R f_i-
  [\mu_i^2+d_i^2-\alpha_i\log |f_i|^2] f_i,\\
\ddot a&=\Delta_R a+\sum_i q_i d_i |f_i|^2
     -m^2\sin(eLa)/(eL),\\
-\Delta_R\Phi&=\sum_i q_i\operatorname{Im}(f_i^*p_i).
\end{aligned}
$$
Here $\Delta_R$ is the radial three-dimensional Laplacian. Both species source both potentials and respond to them. This is a self-consistent classical reduction of the assumed theory. Radial symmetry excludes transverse radiation. Independent logarithmic potentials and the absence of conversion between species keep each field in its prepared harmonic. Exact phase recovery follows from this restriction. The numerical question is whether the interacting fields retain measurable amplitudes.

Use $e=0.2$, $(\mu_1^2,\mu_2^2)=(1,1.35)$ and $(\alpha_1,\alpha_2)=(0.1,0.14)$. Initially $f_i=A_i\exp(-\alpha_i R^2/2+i\varphi_i)$, with amplitudes 1 and 0.6 except in controls. The initial covariant velocities are $i\omega_i f_i$ with
$$
\omega_i^2=\mu_i^2+3\alpha_i-\alpha_i\log A_i^2+
  [2\pi(r_i-n_i b)/L]^2.
$$
An absent species has zero velocity. Prepare $a=a_0\exp(-0.05R^2)$ with zero velocity, varying $a_0$ in $[-0.5,0.5]$. These initial data are transient. Hold the electric potential at zero at infinity and solve its constraint immediately.

## Blind decoding and backreaction

The main sweep has six groups of twelve trajectories each. The preparer varies the target from 0 to 11 before applying random integer gauge shifts, randomizes the reference phase and shuffles the cases. The usual reference starts at winding zero in that convention. One group varies it independently of the decoder using $(5r+1)\bmod 7-3$ for prepared target $r$. At $T=32$ the decoder receives two complex field pairs with independent random gauge conventions at the two endpoints, plus the charge ratio. It receives no trajectory, potentials or winding labels. This is a software separation between preparation and scoring.

All 72 noiseless relative labels were recovered, with angle error below $9\times10^{-16}$ radians. The calibrated equal-charge and double-target-charge groups had twelve distinct outputs. The double-reference-charge group had exactly six. The group with varying reference returned eleven distinct relative labels from twelve target preparations. Repeating one fixed physical state with branch indices −3, 0 and 4 changed the covariant target phase drift by less than $2\times10^{-12}$ radians.

The reference changes the clock it measures. With target winding 11, equal charges, reference winding zero, $m=1$ and $a_0=0$, we compared runs with and without the reference. The central phase drift is the unwrapped phase change minus $q_1\int\Phi\,dt$ and the prepared $\omega_1 T$. On the finest mesh it changed from −13.6370 to −13.3392 radians. The difference on three successively finer meshes was +0.2948, +0.2976 and +0.2978 radians. When the reference is absent the decoder abstains.

## How much reference signal is enough?

In the equal-charge group with $m=1$, the final central reference amplitude fell as low as 0.00130. We added independent isotropic Gaussian errors to the complex fields at readout. This models errors in reconstructed quadratures, assuming access to coherent measurements. It is an idealized detector model. There were 256 noise draws per prepared state per noise level, all at the same final time.

At standard deviation 0.001 in each quadrature, one central reading recovered 69.3% of relative labels. For a massless internal component the corresponding group achieved 55.7%. The groups used different initial perturbations, so that difference alone does not isolate the effect of mass. With initial reference amplitude 0.03 at mass one, accuracy fell to 38.5%.

We also tested two ways to spend twelve independent measurements at the same noise level. Averaging twelve central readings of each complex field before constructing the neutral phase gave 90.4% for the usual equal-charge group. A detector array sampling radii $j+h/2$ for $j=0,\dots,11$ gave 81.9%. It averages unit phase products with weights inversely proportional to the sum over endpoints of $n_2^2/|\phi_1|^2+n_1^2/|\phi_2|^2$ using measured amplitudes. This is motivated by first-order phase variance and loses precision near a zero. For the weak reference the array gave 55.8%, compared with 50.0% from central averaging. These exploratory percentages summarize repeated synthetic noise on twelve fixed states. They do not establish universal detector performance.

## Numerical checks and limits

Run `python3 run.py` with a C++17 compiler. The output `results.json` contains 81 trajectories including controls. The solver uses radial finite volumes, a symmetric drift, kick and electrostatic rotation, and a Coulomb exterior at radius 48. It solves Gauss's law at every rotation. The electric charge and electric field are sums over species before the field energy is formed. The scalar and electric energies are counted once, with matter energies added separately. The logarithm has a density floor of $10^{-300}$.

The main grid uses $h=0.125$ and time step 0.01. Controls include twice and half these spacings. Diagnostics every 0.2 found maximum relative energy error below $2.45\times10^{-4}$, relative error in either nonzero species charge below $6\times10^{-15}$ and shell Gauss residual below $1.1\times10^{-13}$ after division by one plus absolute electric flux at the boundary. The convergence comparison concerns a single matched case.

The test assumes an oriented and accessible internal separation, known charges and a phase-sensitive detector. For several harmonics in one species, or measurements at unequal times or radii, the radial phases generally do not cancel. The experiment shows how modular arithmetic enters a chosen physical observable. It leaves the emergence of the compact dimension, the detector interaction and dynamical stability against mode mixing unresolved.
