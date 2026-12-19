# Does observing seven establish that the field used five?

No. Three co-located harmonics can generate their sum without using a pair sum. This test resolves all leading contributions as complex amplitudes. They interfere, so their squared magnitudes do not constitute an additive energy budget.

## Perturbative bookkeeping

Take the stationary Gaussian subsystem with internal period 12, 96 sites and logarithmic coefficient 0.1. Write $u=e^{iΩt}(1+w)$ with $Ω^2=1.3$. Treat the conjugate perturbation z as a second variable when extracting polynomial coefficients. With $D_k=(16\sin(πk/96))^2$ the w equation is
$$
\ddot w_k+2iΩ\dot w_k+D_k w_k=0.1\,[w+z+w^2/2+wz-z^2/2-w^3/6-wz^2/2+z^3/3+\cdots]_k.
$$
Swap w and z and reverse the gyroscopic sign for z. Give the three initial positive harmonics 1, 4, 2 independent formal amplitudes, unit w coefficients, zero z coefficients at positive labels and laboratory frequencies $\sqrt{1.3+D_k}$. Extracting the coefficient linear in each input and measuring harmonic seven selects only the positive input labels at this order.

Quadratic sources produce pairs 5, 3 and 6. At third order each pair can mix with the remaining input. A fourth source comes directly from the cubic terms. Integrate each contribution independently with its own conjugate partner using fourth-order Runge–Kutta. The saved order is direct, via 5, via 3, via 6. Changing from 128 to 256 steps per unit changed the sampled complex coefficients by less than $10^{-7}$.

## Direct check against the field equation

We also evolve the full non-polynomial equations by velocity Verlet. Each of eight sign choices for the three amplitudes ±ε is an independent free evolution. Weighting by the product of signs, averaging and dividing by $ε^3$ extracts the trilinear coefficient with errors of order $ε^2$. In separate diagnostic runs we subtract the acceleration in a chosen pair of opposite intermediate harmonics at every step. Their initial displacements and velocities vanish. This projection is an intervention on the dynamics. No filtering is applied during the baseline evolution.

With ε of 0.005 and step 1/512 all four comparisons through time eight have maximum absolute complex error below 0.0000017. At time one, blocking five leaves 99.49 percent of the predicted amplitude. At time seven the remaining amplitude is 106.28 percent because the excluded path was partly destructive. The fourth-order remainder in the field expansion need not vanish, but the sign-weighted readout eliminates even powers of any input. The run halves ε and time step together, so the observed error reduction is a joint check.
