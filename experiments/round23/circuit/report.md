# A localized clock returns with a phase set by the internal integer

For a ring of circumference 36, a clock launched at speed 0.5 returned to the starting detector at time 72.10709. Its phase differed from that of a matched untwisted run by −3.13801 radians. The signed twist predicted −3.13813. More than 99.01 percent of the axial intensity stayed within five units of the tracked center. On a short ring the return times differed enough to obscure this relationship. A comparison at a common time was more reliable.

## How a circuit can change the reading

Retain the logarithmic packet with α = 0.1, one internal harmonic r and two continuous transverse coordinates with their Gaussian profile. Use the mixed derivative from the twist experiment, with $\rho=1/2$. The periodic axial lattice has spacing h and N sites, length $L=Nh$. The internal circle has period $12/h^2$ and length 12. Write
$$
B=2\pi r/12,\quad J=\sin(Bh^2)/h^2,\quad C=4\sin^2(Bh^2/2)/h^4,
\quad a=\rho hJ,\quad \theta=\arctan a,\quad R=\sqrt{1+a^2}.
$$
The original periodic variable ψ evolves by
$$
\ddot\psi_j=\frac{(1+ia)\psi_{j+1}+(1-ia)\psi_{j-1}-2\psi_j}{h^2}
-(1+C+2\alpha-\alpha\log|\psi_j|^2)\psi_j.
$$
With $\psi_j=e^{-ij\theta}\chi_j$, the logarithm is unchanged. The transformed equation is
$$
\ddot\chi_j=R\Delta_h\chi_j-(F+2\alpha-\alpha\log|\chi_j|^2)\chi_j,
\quad F=1+C-2\rho^2J^2/(1+R),
\quad \chi_{j+N}=e^{iN\theta}\chi_j.
$$

At each parameter choice run three simulations. The first is periodic in χ, the second uses the twisted boundary in χ, and the third evolves periodic ψ with the complex hopping above. The periodic χ control shares F, R, the launch field and launch velocity with the twisted χ experiment. Simply turning off the coupling ρ would change the frequency and speed of a free packet. The third run begins with the rephased field and velocity and independently checks the boundary transformation. The detector at j = 0 reads the same phase in either description.

A positive circuit takes the packet to a copy of the detector at j = N. Expressing the value on that copy back at the original detector multiplies it by $e^{-iN\theta}$. For a localized packet with negligible overlap with other copies, the expected difference after signed circuit count k is therefore $-kN\theta$ modulo $2\pi$. This prediction assumes that the control and twisted packets have comparable local evolution through the observation. The boundary identity itself does not equate two solutions with different boundary conditions. In the limit of small h the phase approaches $-k\rho BL$. The length and coupling are prescribed. A phase reading alone cannot recover the integer uniquely.

## Preparation and measurement

Place the seam halfway around the ring from the launch point. For $z=jh$ in the interval $[-L/2,L/2)$ set $\gamma=(1-v^2/R)^{-1/2}$, $\omega=\sqrt{F+3\alpha}$. Start with
$$
\chi=\exp[-\alpha\gamma^2 z^2/(2R)-i\omega\gamma vz/R],
\quad \dot\chi=(\alpha\gamma^2vz/R+i\gamma\omega)\chi.
$$
Taper both fields by the same smooth cutoff from one at $|z|=0.35L$ to zero at $0.499L$ using $1-10s^3+15s^4-6s^5$ on the rescaled interval. This suppresses a seam discontinuity. Untapered runs provide a control. Leapfrog uses a Taylor startup and step h/4 with a logarithm floor at squared amplitude $10^{-150}$. The time stepping in the isolated harmonic uses no requested path or phase history.

Compute the first circular moment of intensity at every step. Unwrap its angle, multiply by $L/(2\pi)$ and detect the first crossing of the required signed distance. Cubically interpolate crossing time and the complex detector signal there. Compare the two phases at their respective returns. Also compare signals at the same recorded time nearest $|k|L/|v|$. Energy and charge are axial integrals with the transverse normalization omitted. The trace columns store time, unwrapped distance, real and imaginary detector field, normalized circular moment magnitude, intensity fraction within five units of the center, energy and charge.

## Results

| r | L | v | Circuits | Predicted phase | Phase at respective returns | Phase at common time |
|---|---|---|---|---|---|---|
| 1 | 12 | 0.5 | 1 | −3.14044 | −1.47053 | −3.12139 |
| 1 | 24 | 0.5 | 1 | +0.00231 | +0.00232 | +0.00231 |
| 1 | 30 | 0.5 | 1 | −1.56791 | −1.56947 | −1.56782 |
| 1 | 30 | −0.5 | 1 | +1.56791 | +1.56656 | +1.56802 |
| 1 | 30 | 0.5 | 2 | −3.13581 | −3.13553 | −3.13585 |
| 1 | 36 | 0.5 | 1 | −3.13813 | −3.13801 | −3.13809 |
| 2 | 36 | 0.5 | 1 | +0.02768 | +0.02766 | +0.02769 |

All entries use h = 1/8 and the tapered launch. At L = 36 and r = 1, the control returned at 72.10703. The difference from the nominal time of 72 reflects numerical propagation and launch effects. The energy drift in the twisted run was below 0.000000217 relative and charge drift below $1.2\times10^{-14}$. The normalized circular moment stayed above 0.944. At L = 12 the twisted and untwisted clocks returned at 24.8244 and 23.6461. Their minimum moment magnitudes were only 0.428 and 0.611. Their respective-return phase discrepancy from the prediction was 1.670 radians. The untapered launch still gave a 1.464-radian error. Comparing the tapered runs at time 24 reduced the error to 0.0191 radians. Finite-width effects and unequal arrival times limit the simple circuit prediction.

For the common set of one-turn positive-speed 0.5 cases at L of at least 24, the largest respective-return phase errors at spacings 1/2, 1/4 and 1/8 were 0.03011, 0.01777 and 0.001862 radians or less. At L = 30, r = 1, h = 1/8, halving the step changed the respective-return difference by 0.00030 radians and the common-time difference by less than 0.000002. In all cases the rephased and original formulations agreed within $10^{-7}$ in crossing time and $10^{-6}$ radians in phase.

This is a deliberately prepared classical clock circulating on a supplied periodic space with a supplied twist. The experiment tests a phase prediction of that law. It does not show a self-generated geometry, eternal recurrence, or a unique inference of topology from circulation.

Run python3 run.py beside clock.cpp using a C++17 compiler. All 34 parameter triplets reproduced byte-for-byte.
