# Transverse perturbations of the double resonance

**The Gaussian rotor has no exponentially growing linear normal mode at the selected lengths.** Restoring both transverse dimensions does introduce two zero frequencies with secular drift of the center. Along the nonlinear trajectory a near-resonant transverse seed transferred a measurable amplitude to another transverse mode. Its maximum sampled field norm grew by 4.6% over 1280 time units. These conclusions have different scopes. The spectral calculation concerns the unexcited rotor. The finite-time test covers selected seeds on the nonlinear trajectory.

## Exact transverse blocks

Let $\alpha=0.1$, $G(y)=\exp(-\alpha |y|^2/2)$ for $y\in\mathbb R^2$, and $\Delta_\parallel=\partial_z^2+\partial_x^2$ on the two circles with Fourier wavenumbers $h=0.6295882304218697$ and $q=0.8651534144943511$. The original equation is

$$
\phi_{tt}=(\Delta_y+\Delta_\parallel)\phi-(1-\alpha\log|\phi|^2)\phi.
$$

Writing $\phi=GU$ gives
$$
U_{tt}=\Delta_\parallel U+(\Delta_y-2\alpha y\cdot\nabla_y)U
-(1.2-\alpha\log|U|^2)U .
$$
The cancellation of the quadratic potential follows from $\Delta G/G=-2\alpha+\alpha^2|y|^2$. The subspace $U=u(t,z,x)$ is invariant at any amplitude. Products of normalized Hermite polynomials $H_{m_1}(\sqrt\alpha y_1)H_{m_2}(\sqrt\alpha y_2)$ diagonalize the transverse operator in weight $G^2$. Multiplication by G maps them to the ordinary two-dimensional oscillator basis in physical field norm. Their eigenvalues are $-2\alpha N$ for $N=m_1+m_2$, of multiplicity $N+1$.

About a nonvanishing reduced solution u, the first variation in any one such real polynomial has complex coefficient w satisfying

$$
w_{tt}=\Delta_\parallel w-(1.2+2\alpha N-\alpha\log|u|^2)w
+2\alpha u\,\mathrm{Re}(\bar u w)/|u|^2 .
$$

This is an exact block equation at first order for each transverse shape, including when u depends on time. There is no direct forcing from the reduced trajectory into an initially empty transverse block. The differentiation uses the pointwise logarithmic derivative for nonzero u. These are variational equations on smooth oscillator perturbations, without a claim of uniform differentiability in a full energy neighborhood of Gaussian tails.

## Carrier spectrum and zero modes

For $u=e^{i\Omega t}$, $\Omega=\sqrt{1.2}$, set $w=e^{i\Omega t}(a+ib)$ and use axial and internal indices $(r,j)$ with spatial phase $rhz+jqx$. Put $D=(rh)^2+(jq)^2+0.2N$. The co-rotating real system is
$$
\ddot a-2\Omega\dot b+(D-0.2)a=0,\qquad
\ddot b+2\Omega\dot a+Db=0 .
$$
The squared frequencies are
$$
\nu_\pm^2=D+2.3\pm\sqrt{5.29+4.8D}.
$$
Their product is $D(D-0.2)$. No permitted D lies strictly between 0 and 0.2. At $D=0$ the phase zero mode has a generalized partner from varying carrier amplitude. At $D=0.2$ the two transverse translations have zero frequency, with the other frequency $\sqrt5$. The smallest strictly positive transverse lower frequency is 0.12188389 at $N=2,r=j=0$.

For **any** smooth reduced trajectory u, the $N=1$ block admits $w=u$ and $w=u_t-\alpha t u$ by substitution. Multiplying by $G y_i$ gives translation and boost tangents. The linear growth corresponds to a small transverse velocity shifting the center over time. A uniform bound without fixing center and velocity is therefore false. A stability statement modulo these symmetries would require additional estimates.

## Which transverse pairs could draw energy?

At first order in a single pump on the ground transverse profile the two daughter functions must carry identical Hermite multi-indices by orthogonality. Their parallel labels must sum to the pump label. We tested a positive-frequency parent splitting into two positive-frequency daughters on either branch. Frequencies at $D>25$ already exceed every pump because $\nu_-(25)>3.60621$ and the lower branch increases for $D\ge0.2$. Thus $N\le125$, $|r|\le8$, $|j|\le6$ with each daughter restricted to $D\le25$ covers every possible equality. The script removes exchanged duplicates. The two translation directions are represented by the same block. Zero-frequency daughters are recorded separately because the oscillatory projection is singular. Their partners on the lower branch already exceed the pump frequency by strict monotonicity.

|Pump|Closest oscillatory daughter labels|N|Pump minus sum|Estimated pump threshold|
|---|---|---:|---:|---:|
|A (1,1)|(0,1), (1,0)|1|−0.135210|1.62703|
|B (3,−1)|(1,0), (2,−1)|3|−0.031249|0.49634|
|C (2,3)|(0,1), (2,2)|4|−0.006499|0.12622|
|I (4,0)|(2,−1), (2,1)|1|+0.012068|0.22061|
|F (6,3)|(2,1), (4,2)|9|+0.011843|0.32770|

All listed daughters lie on the lower branch. These gaps are numerical at the quoted torus parameters. The calculation does not certify floating-point enclosures. For each row the nearest pair also gave the smallest estimated threshold inside the scan.

For the threshold estimate, a positive mode at phase $\theta=rhz+jqx+\nu t$ has co-rotating perturbation $e^{i\theta}+v e^{-i\theta}$ with $v=(D-\nu^2-2\Omega\nu-\alpha)/\alpha$. The dispersion matrix derivative projected onto $(1,v)$ has magnitude $B=2[\nu+\Omega+(\nu-\Omega)v^2]$. For a pump perturbation $\eta$, the term linear in both pump and transverse perturbation $\xi$ in the co-rotating equation is $\alpha[(\eta+\bar\eta)\xi+(\eta-\bar\eta)\bar\xi]$. Projecting the difference phase of pump and one daughter onto the other gives

$$
g=\alpha \frac{|(1+v_p)(v_1+v_2)+(1-v_p)(1-v_1v_2)|}{\sqrt{B_1B_2}} .
$$

In an isolated undepleted pump approximation, keeping only this pair in slow amplitudes and removing half the detuning from each gives squared growth rate $g^2|\epsilon_p|^2-\delta^2/4$. Thresholds are $|\delta|/(2g)$ in that approximation. The initial C amplitude 0.03 lies below the nearest threshold. Large predicted thresholds exceed the range of a small-amplitude expansion and serve only as diagnostics. This test omits difference-frequency scattering, simultaneous pumps, higher orders, frequency shifts and depletion.

## Tangent test on the nonlinear trajectory

Run Python 3 on run.py with a C++17 compiler. The embedded solver evolves u with the round 27 continuum Fourier symbol and fourth-order symmetric drift-kick composition. It evolves w by differentiating each kick with the additional transverse eigenvalue. Both use periodic Fourier collocation without de-aliasing. The seed for u consists of the carrier plus A, B, C lower modes with equal amplitudes ε. The tangent seed is a unit lower mode with its partner and the corresponding initial time derivative. Unit normalization sets a scale for an infinitesimal perturbation. It does not put a finite-amplitude transverse field into the nonlinear background.

|Grid|Step|ε|N and seed|Peak field norm ratio|Peak partner Fourier amplitude|
|---:|---:|---:|---|---:|---:|
|16²|1/32|0|4 (0,1)|1.00000023|0|
|16²|1/32|0.03|4 (0,1)|1.04594808|0.19145357|
|32²|1/32|0.03|4 (0,1)|1.04594808|0.19145358|
|16²|1/64|0.03|4 (0,1)|1.04607724|0.19172924|
|16²|1/32|0.03|1 (2,−1)|1.00144137|0.03731409|

Samples are 20 time units apart through 1280. The field norm is the spatial root mean square of w divided by its initial value. It excludes velocity. The partner is (2,2) for the first four runs and (2,1) for the last. Its amplitude is a Fourier coefficient, not an energy fraction. Minimum sampled background modulus exceeded 0.907 for ε=0.03. The 32² final ground-profile output was 0.003978751, reproducing the reference trajectory. Halving the step on 16² changed the peak N=4 transfer by 0.000276. Spatial doubling at fixed step changed it by less than $1.2\times10^{-8}$.

The JSON configuration lists grid width, steps per unit time, h, q, ε, N, incoming and partner index pairs, and duration. Trace columns give time, ground-profile output amplitude, tangent field norm before normalization, partner amplitude and minimum grid modulus. The tangent runs estimate neither the maximum singular value over arbitrary perturbations nor a long-time growth exponent. A full nonlinear test with finite transverse errors would also have to track feedback into the ground profile.
