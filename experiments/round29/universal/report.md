# Can the clock itself produce a universal attraction?

**The tested logarithmic clock has no static linear response that gives all resting clocks a universal attractive $1/r$ potential.** The localized clock has discrete internal excitations. A uniform rotating field has a long-range phase response, but two localized probes respecting the phase symmetry cannot use it to exchange a static monopole force. Its amplitude response is unstable at long wavelengths.

We use no gravitational field equation in this test. The diagnostic is a nonzero $1/q^2$ exchange term at small external spatial momentum $q$, with residue proportional to the product of the two masses and the sign required for attraction. This is the Fourier form of a $1/r$ potential in three dimensions. A large response at one frequency or to one particular probe is insufficient.

## A single localized clock

Consider the field equation
$$
\phi_{tt}=\Delta_{\mathbf x}\phi+\partial_s^2\phi-(1-\alpha\log|\phi|^2)\phi,
\qquad \alpha=0.1,\quad s\sim s+12.
$$
With $k_j=\pi j/6$, an exact localized solution is $\phi=e^{i(\Omega t+k_js)}g$, $g=e^{-\alpha r^2/2}$, $\Omega^2=1+k_j^2+3\alpha$. Write the perturbed profile as $g+A+iB$. At fixed rotation frequency and the same internal harmonic, the static operators on $A$ and $B$ are
$$
L_+=L_--2\alpha,\qquad L_-=-\Delta_{\mathbf x}+\alpha^2 r^2-3\alpha .
$$
This follows by differentiating the logarithm and using $\log g^2=-\alpha r^2$. The oscillator levels of $L_-$ are $2\alpha N$ for total nonnegative excitation $N$. The phase zero mode is $g$ itself. The amplitude zero modes are translations $\partial_i g$ at $N=1$. Static inversion requires fixing the phase and center and removing source components along these directions. The negative amplitude eigenvalue at $N=0$ is for fixed frequency. A stability test at fixed charge requires time-dependent analysis.

For a relative internal harmonic $\ell$, the derivative along the circle mixes $A$ and $B$ with off-diagonal terms $\pm2i k_j k_\ell$. The two static eigenvalues are
$$
2\alpha N+k_\ell^2-\alpha\ \pm\sqrt{\alpha^2+4k_j^2k_\ell^2}.
$$
Scanning $j=0,1,2,3$ and $1\le|\ell|\le48$, minimizing over oscillator levels, the smallest magnitude was 0.001099 at $j=2,|\ell|=2,N=6$. A nearly zero discrete eigenvalue can amplify a localized deformation. These oscillator states have Gaussian tails, and the oscillator spectrum supplies no spatial continuum of long-wavelength exchange states.

### A direct spatial inversion

Use transverse oscillator ground states and normalized axial Gaussian $g_d(z)=(\alpha/\pi)^{1/4}e^{-\alpha(z-d)^2/2}$. Define the normalized sources
$$
S_d=\frac{a^\dagger g_d}{\sqrt{1+x}},\qquad
a^\dagger=\frac{-\partial_z+\alpha z}{\sqrt{2\alpha}},\qquad x=\alpha d^2/2.
$$
Each is orthogonal to $g_0$, as required for a static phase source. Equivalently $g_0 S_d$ is proportional to $-\partial_z(g_0g_d)$, so the source can be written as a localized coupling to the gradient of the phase $B/g_0$. These are specified test functions. This experiment does not simulate two interacting self-consistent clocks.

Expanding the translated ground states in oscillator levels gives
$$
\langle S_d,L_-^{-1} S_{-d}\rangle
=\frac{e^{-x}}{1+x}\sum_{n=0}^{\infty}
\frac{(-x)^n(n+1)}{n!\,2\alpha(n+1)}
=\frac{e^{-2x}}{2\alpha(1+x)}.
$$
At offsets $d=2,4,8$, the responses are 2.7930, 0.56082 and 0.001978. A centered spatial difference solve on $[-32,32]$ with zero boundaries and an orthogonality constraint gave maximum absolute error over five offsets decreasing from 0.00313 at spacing 0.2 to 0.0000489 at 0.025. Enlarging the half-box to 40 at $d=8$ left the result unchanged at displayed precision. For a neutral background and internal tags 1, 2, 3, add $k_\ell^2$ to the denominator inside the sum. At $d=2$ the responses fell to 1.078, 0.366 and 0.173.

## What if a uniform rotating field fills space?

Take background $\phi=e^{it}$ instead. At zero frequency in the rotating frame, amplitude and phase response functions are
$$
G_A(q)=\frac1{q^2-2\alpha},\qquad G_B(q)=\frac1{q^2}.
$$
Both denominators acquire $k_\ell^2$ for a nonzero internal tag. The uniformly rotating state is a formal control. In the time-dependent equations the determinant at frequency $\nu$ is $(q^2-\nu^2-2\alpha)(q^2-\nu^2)-4\nu^2$. For $0<q^2<2\alpha$ one squared frequency is negative. Thus there is no stable infinite-volume static equilibrium with that background.

The following probe comparisons omit local contact terms, which have no massless pole.

- The scalar intensity $|\phi|^2/2$ varies by $A$. The phase charge density $\mathrm{Im}(\bar\phi\dot\phi)$ varies by $2A+\dot B$. At strictly zero frequency both couple to the amplitude. At $q=10^{-4}$ their respective exchange kernels multiplied by $q^2$ were approximately $-5\times10^{-8}$ and $-2\times10^{-7}$.
- A direct phase source would give $q^2G_B=1$. However $B$ shifts by a constant under the global phase symmetry. A separately invariant localized source with finite first moment must integrate to zero, so its Fourier vertex vanishes at least linearly in $q$. Two such vertices cancel the monopole pole. A prescribed phase reference, a charge reservoir or a nonlocal link between probes would change these assumptions.
- The spatial current $\mathrm{Im}(\bar\phi\nabla\phi)$ varies by $\nabla B$. The exchange kernel is $q_iq_j/q^2$. A divergence-free stationary current gives zero. For more general vector probes the real-space kernel away from contact is $(\delta_{ij}-3\hat r_i\hat r_j)/(4\pi r^3)$. Two unit-width Gaussian probes at separation 12 gave axial and transverse coefficients $-2.00000002$ and $0.99999998$ by differencing their smoothed monopole kernel $\mathrm{erf}(r/2)/(4\pi r)$. The sign depends on orientation.

For the density channel the formal real principal-value inverse is $\cos(\sqrt{2\alpha}r)/(4\pi r)$. Integrating the radial equation for $4\pi rG_A$ with initial value one and zero slope gave 0.902, −0.617 and 0.911 at radii 1, 5 and 15 with step 0.005. The spatial sign oscillates. Other choices of homogeneous solution do not remove the finite-wavevector pole or background instability. Reversing the sign of $\alpha$ in this uniform control gives exponential screening. This change would also invalidate the localized Gaussian used above.

## Would the natural clock charges scale with mass?

For a resting Gaussian, per unit internal length, direct radial integration gives
$$
I=\int g^2d^3x=(\pi/\alpha)^{3/2},\quad Q=\Omega I,\quad
J_s=k_j I,\quad M=(\Omega^2+\alpha/2)I.
$$
Quadrature at spacing 0.02 out to radius 32 matched the mass formula to relative error below $10^{-13}$. For $j=0$ and 3, $I/M$ changes from 0.741 to 0.262 and $Q/M$ changes from 0.845 to 0.508 for positive rotation. Reversing the rotation flips the charge while preserving mass. Reversing the winding flips the internal current. These candidate couplings would fail universality even if given a separate massless mediator.

The result is limited to static linear response in the two backgrounds and local, separately phase-invariant probes. Nonlinear collective phases, time-dependent sources, or additional fields require different experiments. Reproduce with `python3 run.py` using the Python standard library.
