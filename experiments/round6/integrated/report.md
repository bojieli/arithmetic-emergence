# A common travel-time prediction from a dynamical field

We combined two ingredients from the preceding studies in a single simulation. The two transverse polarizations are the neutral modes of the closed-path test for propagation along X. A separate dynamical scalar g couples to a source field, and a local clock advances at rate $N=\exp(-g)$. This is a one-dimensional reduction with prescribed transverse symmetry. The neutral sector is insensitive to the commutator period. Neither full three-dimensional dynamics nor the necessity of arithmetic for this response follows.

## Model

Write h for the mesh spacing and D for forward difference divided by h. Let $\bar N_i=(N_i+N_{i+1})/2$. The Hamiltonian for the source field s and its conjugate momentum p, coupled to g and its momentum v, is
$$
\mathcal H=\frac h2\sum_i\left[v_i^2+0.35^2(Dg)_i^2+0.45^2 g_i^2+N_i p_i^2+\bar N_i(Ds)_i^2\right].
$$
The canonical form uses the same factor h. Consequently the matter energy drives g and N acts on both the source momentum and source gradient terms. The neighboring rate average gives a symmetric treatment of the two endpoints. The sign, couplings, mass of g, and clock law are specified inputs.

We evolve two infinitesimal test fields on that background, each with the same Hamiltonian as the source part. The Y polarization additionally has stiffness energy $h\sum_i N_i h^2(\Delta_h Y)_i^2/2$ with the centered second difference. This gives the unit-weight closed-path dispersion at constant N with physical spacing h. The varying-N placement of the higher derivative is a choice. Probe energy is omitted from the source equation, the limit of spectator fields of vanishing strength. An adverse control replaces N by its square root throughout the W probe law. This control agrees perfectly in vacuum.

In the smooth continuum limit both matched fields have $u_t=Np_u$, $p_{u,t}=\partial_x(Nu_x)$. The combinations $p_u\pm u_x$ satisfy $\partial_t(p_u\pm u_x)=\pm\partial_x[N(p_u\pm u_x)]$. A right-moving displacement component therefore travels along $dx/dt=N(x,t)$. This is also a null path of $ds^2=-N^2dt^2+dx^2$, given fixed rods and the assumed clock rule. For this line element the only nonzero Christoffel symbols up to symmetry are $\Gamma^t_{tt}=N_t/N$, $\Gamma^t_{tx}=N_x/N$, $\Gamma^x_{tt}=NN_x$. The magnitude of its scalar curvature is $2|N_{xx}/N|$. We evaluate this diagnostic at the origin with centered differences. This construction is a scalar response in one spatial dimension. It neither implements the Einstein equations nor independently derives universal coupling.

## Launch and readout

On a periodic interval of length 64, set $p=A\exp(-x^2/2)$ and $s=g=v=0$. Probe displacements are Gaussians centered at −6 with standard deviation 0.65 and zero momentum. Record the displacement maximum at +6 over 18 time units with three-sample parabolic interpolation. This is a pulse peak, not an earliest nonzero signal. Integrate a separate ray from −6 with Heun stepping and linear spatial interpolation. Also integrate the central clock using trapezoids. The ray is a prediction from the complete simulated rate field, not a reconstruction from one clock.

Use step h/6. Symmetric splitting applies half a spatial potential step, half a matter kinetic step, a full v-kinetic drift, then the reverse half steps. Each matter substep updates v by its derivative with respect to the rate field. Relative energy drift is sampled every twelve steps, with zero assigned to the empty run. Simulation and ray share the same numerical background. Changing h alters both physics at lattice scale and numerical integration error. No separate temporal error exponent is estimated.

## Results

With $A=0.75$, the ray reaches the receiver at 12.86759 on the finest grid, compared with 12 in vacuum. Across h = 1/5, 1/10, 1/20, 1/40 and 1/80, the two probe peaks differ by 0.58717, 0.28166, 0.11186, 0.03667 and 0.01017. The final W and Y peaks are 12.86845 and 12.85828. The alternative probe arrives at 12.64070. The central clock accumulates 17.56887 over 18 coordinate units. Peak absolute scalar curvature at the center is 0.42368. The sampled relative energy error at the finest grid is below $4\times10^{-7}$ for both nonzero amplitudes.

The shared rate in the two wave Hamiltonians was an explicit assumption. The result verifies the predicted limiting response, detects finite-mesh birefringence and distinguishes a competing coupling that a vacuum calibration cannot exclude.
