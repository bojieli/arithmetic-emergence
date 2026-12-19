# A tuned intermediate carries most of the final response

In a single continuous simulation we launch three waves around a rotating background. We supply no intermediate filter, gain or relaunch in the baseline. We then repeat the experiment while suppressing selected intermediate modes. The result depends strongly on the lattice dispersion.

## Finite geometry and selection

Take the round 26 detuning equation, $u_{tt}=Δu-(1.2-0.1\log |u|^2)u$, on two periodic axes, axial and internal. The omitted transverse directions have fixed Gaussian profiles. Write N and P for the numbers of sites, q and h for fundamental wave numbers. The mesh lengths are $2π/(Nq)$ and $2π/(Ph)$. For internal and axial labels (r,j) the nearest-neighbor Laplacian has negative symbol

$$D_{r,j}=[Nq\sin(πj/N)/π]^2+[Ph\sin(πr/P)/π]^2.$$

Use the lower positive frequency around the rotating background as in the double study. With N of 12 and P of 48, solve by nested bisection for $q=0.75484371$, $h=0.46660556$ such that the frequencies for (1,1) plus (4,−1) sum to that for (5,0), and the latter plus (2,3) sum to that for (7,3). Every nonzero D exceeds 0.2, avoiding the linear instability of long waves on the neutral background.

Launch the three lower-branch modes with their conjugate partners and common amplitude ε, using the eigenvectors in the double report. Integrate the full field by a symmetric fourth-order composition of Verlet steps. At intervals of 20 save time, intermediate and target Fourier magnitudes, energy, charge and mean squared amplitude. The target is known and its Fourier coefficient is measured directly. This is a selected transfer test. No decoding is attempted.

## Controlled interventions

The main run uses ε of 0.03 and step 1/64. At time 1280 the magnitude of (7,3) is 0.00518773. Removing both signs of (5,0) from the acceleration after every force evaluation leaves 0.00043577, a 91.60 percent reduction in amplitude. The residual is substantial and compatible with the direct cubic pathway. Blocking the other two pair channels (3,4) or (6,2) changes the result by less than 0.02 percent. Blocking (8,0) barely changes it. In each case the solver subtracts the selected complex spatial Fourier coefficient and the coefficient at opposite wave vector. The intermediate column in a blocked run monitors the blocked channel. Dropping any one of the three initial inputs leaves a final target below $2×10^{-15}$.

At step 1/32 the baseline ends at 0.00517941. Increasing q by one percent leaves only 0.00027881 at the endpoint. The corresponding ε of 0.01 and 0.08 controls give 0.00022745 and 0.036906 at the original q. Sampled relative energy and charge drifts remain below $2×10^{-7}$ and $5×10^{-15}$. The baseline endpoint is the largest of its recorded samples. We do not infer permanent growth or a later maximum.

## A failed refinement

Doubling N and P at fixed q and h, keeping the same physical circumferences and time step 1/64, changes the dispersion. The final magnitude is now 0.00024785. With five blocked it is 0.00027487. This failure is why the tuning cannot be directly extrapolated to a continuum theory. The perturbative continuum study used independent plane wave momenta in an unbounded axial domain. A genuinely periodic continuum test must satisfy both frequency constraints and the discrete momentum restrictions of the two circles.

The configuration array stores N, P, q, h, steps per unit, blocked label, amplitude and omitted input label. Zero encodes no intervention.
