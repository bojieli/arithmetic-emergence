# When an inverse-distance amplitude is radiation

Under continuous drive at 28 cycles per 80 time units, the RMS field at radius 16 was $3.55\times10^{-5}$. Doubling the radius nearly halved the amplitude to $1.81\times10^{-5}$. At the same time, the energy crossing the two detector surfaces was 0.00535 and 0.00540, compared with 0.00539 of work supplied to the source. **The apparent inverse-distance law accompanies outward radiation.** The signed mean changed sign with source polarity. No common static scalar signal was detected.

## Equal energy at a specified time

Use the round 52 real logarithmic field with step 0.2, microscopic distance 0.2, paired fifth-neighbor differences of weight one and ordinary differences of weight 0.25. The Y step increments the hidden residue by x modulo five. Starting from zero, drive all residues identically. This exact sector has no hidden variation. With A the positive spatial graph Laplacian and $K=I+A$, evolve
$$
\delta_t^2 u=-Ku+F(u)+J,\qquad F(u)=0.2u\log |u|,\quad F(0)=0.
$$
The external acceleration J is a Gaussian of width 0.8 cut at radius 2, multiplied by a sinusoid with 10, 16, 22, 28, 34 or 40 cycles per 80 time units. Its envelope rises as $\sin^2(\pi t/20)$ during the first ten units and is then constant. Stop driving at time 80 and observe through time 140. No extra potential is added.

For each frequency bracket the amplitude by doubling and then bisect 17 times to match energy at time 80. This specifies one bracket and need not find every possible solution. Weight each visible site by $5(0.2)^3$ to include all residues. The two-slice diagnostic for current and old slices x,z is
$$
E=\tfrac12\sum_i [25(x_i-z_i)^2+x_i(Kz)_i+V(x_i)+V(z_i)],\qquad V(x)=0.05x^2(1-\log x^2).
$$
The sum includes the volume weight. Calibration on side 80 was verified on side 128. The target was 0.01 with additional runs at 0.0001. The largest relative target discrepancy across zero-background cases was below $1.75\times10^{-5}$. Matching E at time 80 does not match supplied work or energy radiated over the entire trajectory. The explicit step does not conserve this E exactly.

## What travels through the detector

At every time sample record the field on a coordinate axis and the net outward transfer through an entire cube at half-widths 4 to 32 in steps of four. The full three-dimensional evolution is computed using cubic symmetry. Sign flips and permutations identify equivalent sites, with their multiplicities restored. No radial continuum approximation is used.

Write y for the next slice. In a single tick the contribution of an edge from inside i to outside j to outward transfer is
$$
\tfrac12 w_{ij}(z_i x_j-x_i z_j).
$$
Here $w_{ij}$ is the edge weight. Sum all crossing edges including every fifth-neighbor link straddling a face. The change of energy inside equals work minus outward transfer plus the discrete defect. The local work and defect are
$$
\tfrac12(y_i-z_i)J_i,\qquad
\tfrac12[F(x_i)(y_i-z_i)+V(y_i)-V(z_i)].
$$
These formulas follow by multiplying the update by $(y-z)/2$ and subtracting the two energies. An independent full Cartesian CPU calculation checked this balance for the first 14 ticks of the 28-cycle run at radius four. The largest identity error was below $5.6\times10^{-21}$. The CPU and GPU crossing transfers agreed within $2.0\times10^{-23}$ during this early small-amplitude interval.

## Frequency, source and background controls

For zero initial data the full trajectory with −J is the exact negative of the trajectory with J, since the update is odd. Every time average of the signed field shares the sign reversal. Reversal tests gave identically zero even component and unchanged energy flux across all six frequencies. This rules out a nonzero universal sign-even signed field in this preparation. Quadratic observables can still be sign-even.

By time 140 the net outward transfers at radius 32 divided by the 0.01 target were approximately 0.0329, 0.000450, 0.0000258, 0.745, 0.517 and 0.334 in ascending frequency order. These finite-time values can reflect dispersion and delays as well as differences in emission. They are not asymptotic transmission coefficients. Narrowing the source to width 0.45 at 10 cycles changed the first ratio to 0.133. At 28 cycles a quarter-cycle phase change gave 0.748, while lowering the energy target by a factor of 100 gave 0.628. Side 200 changed the recorded axial histories by less than $8\times10^{-19}$ in the three checked cases.

For a separate control start both slices uniformly at 0.001. Retain the zero-background drive strengths and subtract the free homogeneous evolution. Exact odd reversal at fixed background no longer follows. The late-train even means at radii 16 through 32 change sign across space in each of the three tested frequencies. This background has extensive energy. It is a sensitivity test, without energy matching to the vacuum launches.

## Continuous-drive follow-up

A longer run retained the original amplitudes through time 240 on side 200. The reported first example uses times 200 to 240. For radii 16 through 32, radius times RMS ranges from 0.000568 to 0.000634. Radius times the signed mean varies in sign. The outward energy transfers agree within 1% across all five surfaces. The cumulative change of field energy and the measured drive work must both be considered when interpreting any one shell.

At time 240 the 22- and 28-cycle drives had energies 0.03188 and 0.03207. Despite this near match, the 22-cycle outward transfer at radius 32 during the last 40 units was only 0.0000671. The 22-cycle field had not reached a steady transport state. The outer flux results were reproduced on side 280. Energy was explicitly matched only at time 80. A field-power envelope is not itself the force on a passive clock. A coupling and a measured response would be needed to infer one.

## An analytic bound for finite-energy time averages

The revised finite-step energy constrains another possible explanation. At $H=1$ one has $I\le K\le16I$ from the two sets of six symmetric differences. Put $m=(x+z)/2$ and $d=x-z$. Then $x^TKz=m^TKm-d^TKd/4$. If amplitudes are bounded by $\sqrt e$, V is nonnegative, so
$$
E\ge \tfrac12(\|m\|^2+21\|d\|^2)\ge\tfrac14(\|x\|^2+\|z\|^2).
$$
For an infinite system with uniformly bounded diagnostic energy and this amplitude bound, Jensen's inequality gives a uniform bound on the squared spatial norm of every time average. The same is true of the local RMS, and of finite-neighborhood Lipschitz observables vanishing at zero, using the bounded number of appearances of each site. A nonzero isotropic $1/r$ profile extending to infinity would violate that bound in three or more spatial dimensions. Any pointwise limiting profile inherits the bound by taking finite partial sums first. The argument allows inverse-distance behavior on a finite annulus. It allows continued pumping with unbounded energy, nonzero backgrounds, signals confined to a thin set of directions, and observables obtained by a nonlocal reconstruction. It does not exclude a force law in general.

## Reproduction

The local design and continuous-drive follow-up plans have separate SHA-256 records. Run `python3 run.py` to regenerate `results.json` from the saved traces. Two local analyses were identical. To regenerate GPU data on the assigned cloudml host use `sh launch.sh`, `sh controls.sh`, then `sh continuous.sh`. The last script reads the initial calibration file. Each uses CUDA device index 2 in a temporary directory. The CPU comparison uses `c++ -O3 -std=c++17 -ffp-contract=off balance.cpp -o balance && ./balance >balance.txt`. The results contain late-train, free-tail, unit-speed shifted, and continuous windows. The continuous run's peak field entries are upper bounds floored at 0.03.
