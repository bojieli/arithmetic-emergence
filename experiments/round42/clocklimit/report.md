# Does the moving-clock discrepancy shrink under refinement?

**Yes, when space and time are refined together.** Over four transverse patterns and two speeds the largest relative rate discrepancy fell from 0.447% to 0.0126%. The largest moving-energy discrepancy fell from 1.74% to 0.0241%. Refining just one step could make both discrepancies larger.

This tests a family of discretizations with an explicitly Lorentz-invariant axial continuum limit. The original graph rule is the coarsest member. The finer models change its microscopic parameters. This study also replaces the earlier approximate launch by an exact continuum boost sampled on the grid. It cannot attribute all differences in the earlier experiment to resolution alone.

## Holding physical modes fixed

Keep the transverse x and y cycles of length ten, hidden z period five, and unit transverse spacing. X increases x, while Y increases y and adds x to z. Include inverse steps. The flat control removes the change in z. Let $L_\perp$ denote four times the identity minus the transverse adjacency. Axial coordinate W has spacing h and the time step is $\tau$. Write $a=0.1$. The real field satisfies

$$
\frac{u_{j+1}-2u_j+u_{j-1}}{\tau^2}
=\Delta_h u_j-L_\perp u_j-u_j+a u_j\log u_j^2 .
$$

The logarithmic term is zero at zero and $\Delta_h$ is the centered nearest-neighbor second difference divided by $h^2$. The axial sites span −96 through 96 with a periodic link. Only axial and time resolutions change, so an alternating transverse pattern retains the same physical wavelength.

For any real profile S satisfying

$$
L_\perp S-aS\log S^2=(M-1)S,
$$

the product $u=S f(W,t)$ reduces exactly to the scalar axial update with acceleration $\Delta_h f-Mf+af\log f^2$. This follows by splitting the logarithm of a product and using continuity at zeros. The full energy diagnostic divides by $\sum S^2$ to give the reduced one. For the three transverse signs $1,(-1)^x,(-1)^{x+y}$ the values of M are 1, 5 and 9. These sectors are insensitive to the twist.

## A clock sensitive to the hidden coordinate

For a fourth pattern impose y independence and oddness in z. The shifted Y steps occur in opposite pairs so both symmetries are preserved. Starting with a sine in z, take descent steps of size 0.12 for the left side of the profile equation and normalize the largest absolute component to one. The twisted profile gives $M=2.1281051481$ with maximum residual below $10^{-13}$. In the flat graph a profile constant in x and y with values $(0,1,1,-1,-1)$ around z has exactly $M=1$. Its reduced evolution is already covered by the first M value.

To check the numerical separation, evolve all x, z and W values independently in the y-independent subspace, without enforcing oddness or the product, at $h=1$, $\tau=0.2$, speed parameter 0.22. Through time 120 the largest relative two-frame field norm difference from the separated prediction was below $8\times10^{-13}$ for the correctly matched graph and profile. Swapping the twist while keeping the same launch and prediction gave peak discrepancies above two in both directions. Thus the twist affects the clock profile. Both odd preparations have vanishing signed mean over z, so reading their ticks requires a residue-sensitive detector or another observable. The test addresses a coherent preparation and does not show stability under arbitrary perturbations.

## Matched launches and expectations

For rest amplitude A, integrate

$$
b''=-(M+a-a\log b^2)b,\qquad b(0)=A,\quad b'(0)=0.
$$

With $\gamma=(1-v^2)^{-1/2}$ sample the same continuum solution in the previous and current frames at $t=-\tau,0$,

$$
f(W,t)=e^{-a\gamma^2(W-vt)^2/2} b(\gamma(t-vW)).
$$

This is an exact solution on the infinite axial continuum because the Gaussian curvature cancels the spatial logarithm and the wave operator is Lorentz invariant. The finite periodic calculation samples this localized launch. The continuum reference predicts a center frequency ratio $\sqrt{1-v^2}$ and integrated energy ratio $\gamma$ relative to the stationary copy. Each rest and moving pair has identical A, M and uncontracted physical width. The rest oscillator uses fourth-order Runge–Kutta with steps at most 1/512. After initialization every tick uses the nonlinear graph update.

For each tick evaluate the conventional reduced energy

$$
E=\frac h2\sum_i\left[p_i^2+
(f_{i+1}-f_i)^2/h^2+(M+a-a\log f_i^2)f_i^2\right],
$$

where p is the centered time derivative, and i labels axial sites. Assign half of each bond term to each endpoint for the energy centroid. This energy is only approximate at finite step. During times 40 through 120 estimate speed $v_m$ by fitting centroid displacement. Interpolate the signed field through eight sites around the centroid, locate upward zero crossings with cubic time interpolation, then fit their times against cycle number. For the odd profile this is equivalent to reading a line with S equal to one.

The principal errors are $\omega_{\mathrm{moving}}/(\omega_{\mathrm{rest}}\sqrt{1-v_m^2})-1$ and $(\bar E_{\mathrm{moving}}/\bar E_{\mathrm{rest}})\sqrt{1-v_m^2}-1$ with time-averaged energies. Also compare the rate to the nominal speed to expose launch errors. The energy centroid and integrated energy share a diagnostic, so their uncertainties are correlated.

## Resolution sweep

For $A=1$ take nominal speeds 0.22 and 0.4 with a separate rest control. The maxima of absolute rate and energy errors over all eight moving cases are as follows.

* At $(h,\tau)=(1,0.2)$, rate 0.447% and energy 1.745%.
* At $(0.5,0.1)$, rate 0.151% and energy 0.431%.
* At $(0.25,0.05)$, rate 0.0477% and energy 0.324%.
* At $(0.125,0.025)$, rate 0.0126% and energy 0.0241%.

Holding h at one while reducing the time step to 0.05 gives 0.591% and 4.102%. Holding the time step at 0.2 while reducing h to 0.25 gives 0.619% and 3.026%. The signed errors can partially cancel. The resolution sweep includes every combination of the first three h and time steps, plus two finer runs at h equal to 0.125.

The coarse grid can strongly change velocity. The alternating xy preparation at nominal speed 0.4 travels at 0.2594 on the original grid and 0.3984 on the finest one. Across the eight cases the maximum rate discrepancy against **nominal** speed falls from 5.41% to 0.0631%. At least 93.3% of the diagnostic weight stays within seven axial units on the original grid and 99.7% on the finest. The maximum single-period deviation from the fitted period drops from 2.07% to 0.00594%. For the twisted odd profile at nominal 0.4 the rate error against measured speed changes from −0.447% to −0.00713%.

Additional trials use amplitude 0.65 or initialize the earlier frame to match the exact continuum **velocity** at zero via the centered discrete update. In the latter control the largest moving-energy discrepancy at the original resolution rises to 9.97%, falling to 0.431% at $(0.25,0.05)$. Finite-step preparation matters.

Run `python3 run.py` with C++17. The JSON includes the profiles, four direct field checks, and 60 sets of three trajectories. Entries n and d are inverse spacing and inverse time step respectively. Initialization 0 samples both continuum frames and 1 matches velocity. This experiment tests boosts along one independent axis. General directions and interactions between profiles remain open.
