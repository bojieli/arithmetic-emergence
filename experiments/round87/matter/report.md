# Does nonlinearity stop a moving wave from spreading?

**No case passed the confinement test.** We did find a carrier whose high-amplitude packet spread less than the same shape in the weak regime. The improvement was too small to counteract dispersion over 80 model time units. The measurement uses only simultaneous differences among five counter copies and requires no reference evolution.

## Preparation and detector

We reused the unforced [round 77](../../round77/tunedclock/report.md) rule and first counter mode. The step is 0.2, spatial spacing 0.2, short weight 0.20890894205034952, long weight one. On every one of the 360×360×800 visible sites the checkerboard background has five copies. In the linearized problem multiplying a mode by the checkerboard sign converts the spatial eigenvalue λ to 12(1+κ)−λ. This lets us compare carriers with opposite signs of the curvature of frequency versus wave number.

Each packet is prepared on two consecutive slices via the Floquet eigenvector of the central wave and an isotropic Gaussian envelope. Thereafter only the nonlinear update operates. We test amplitudes 0.2, 2, 10, 25, 50, 80, 120, 160. We intentionally compare amplitude within each family because the two bands use different launch widths. The [protocol](protocol.md) specifies each gate. The spatial weight is

    M = (1/5) Σₖ<ₗ (uₖ−uₗ)² = Σₖ (uₖ−mean(u))².

The detector needs access to five local readings. M is nonnegative by construction. It is insensitive to a common shift of the five amplitudes and is not a conserved energy. For a cylinder with both its transverse radius and axial half-length fixed at twice the launch width, we measure the share of M inside it. A circular axial center from the M profile tracks periodic motion. Widths are RMS distances from this center along the axis and from the transverse origin in the plane. The participation volume is the physical cell volume times (ΣM)²/ΣM². It measures concentration even when the peak changes.

For a Gaussian envelope of width s and quadratic dispersion curvature Dᵢ in one direction the weak prediction for a width ratio at time T is √[1+(DᵢT/s²)²]. We evaluate Dᵢ from the unforced linear band, using physical wave numbers. The weak reference itself uses the nonlinear equation at amplitude 0.2.

## Outcomes

* **Moving lower band.** At q=0.16 radians per site and width 7.5 the weak transverse and axial widths grew by factors 1.840 and 1.027, compared with predictions 1.863 and 1.007. The center moved +62.90. At amplitude 120 transverse spreading increased to 2.235.
* **Moving upper band.** At the same axial phase and width 4.5 the weak growth factors were 1.522 and 1.307 versus 1.527 and 1.309 predicted. The center moved −16.80. At amplitude 120 the center moved −16.74 and growth decreased to 1.397 and 1.264. At least 84.7% of the counter weight stayed inside the measurement cylinder in the final half. Yet participation volume grew to 2.276 times launch. The larger width ratio improved by 8.2%, below the required 20%.
* **Stationary upper band.** At q=0 with width 4.5 the weak growth factors were 1.513 and 1.519 versus predictions 1.523 and 1.529. The best final largest width ratio was 1.443 at amplitude 80.

All cases missed the requirement that both widths stay below 1.25 times launch during the second half. The upper-band improvement is sensitive to amplitude, decreasing again at the highest launch. The Hamiltonian difference relative to the unperturbed checkerboard, recorded separately, changed sign in every lower-band run. It remained positive in the upper-band samples but changed substantially. At amplitude 120 on the moving upper band the final signed difference was only 49% of its initial value. Neither a bound state nor a positive conserved excess energy has been demonstrated.

## Verification

We reran the nonlinear dynamics independently on a smaller 40×40×80 visible grid for moving upper and lower tests. The CPU reference uses direct modular indexing of each directed neighbor and variance around the counter average, while the CUDA detector uses all pairwise differences. The axial center, total M, sum of squared weights, two second moments, enclosed M, fundamental content and circular resultant agreed to within 1.87 × 10⁻¹⁵ using absolute differences below one and relative differences otherwise. This is a numerical consistency check, with no bearing on which preparations are physically natural.

Run sh replay.sh for the CPU check and recorded measurements. Run python3 jobs.py to rebuild the launch definitions. To regenerate the main trajectories run python3 launch.py in a separate clean folder with no packet files, CUDA GPU 0 and SSH access to cloudml. Run python3 check.py --gpu for the independent small CUDA case. Each archived packet row contains the case, tick, checker amplitude, M center, complex central wave projection, three energy measures globally and in a fixed 16-unit cylinder, energy-weighted transverse second moment, squared field perturbation, energy-weighted axial second moment and circular resultant, then the seven M observables compared by the reference. Energies use the same conventions as round 77.
