# R1177 | When does approximate internal rotation survive spatial heterogeneity?

**For this smooth packet, weakening the excitation at fixed spacing leaves a measurable fractional charge variation. Refining the spatial grid reduces that variation.** With 1,000 spatial cells the linearized model gives 771 ppm. With 64,000 cells it gives 1.81 ppm. The homogeneous five-component reference instead shows the expected cubic dependence on amplitude. The crossover between the two scales moves as the grid changes.

## One model for spatial transport and internal rotation

We used all 125 H₅ labels in [R718](../../round718/mixing/cell.py), its right-neighbor Laplacian M and the local force X M(X²)/2. Unit vacuum sets the mass scale. The spatial operator uses the same group's left action. We regenerated [R962's](../../round962/rotor/report.md) walk from zero counts and repeated its balanced block from bond 1660 through 2659. Each offset occurs eight times. The stiffness on bond i for label g is b(pᵢg), with the unchanged 125-entry table. The harmonic coefficient is H=.508038492425, giving √H=.712768189824. Repeating a single return makes this test periodic. The unlimited previous-visit walk is aperiodic.

The spatial circle has length 64. For h=64/N the update uses a nearest-neighbor stiffness flux and centered leapfrog with dt=h/2. The initial displacement from unity is A f(s) cos(2πx/5) and the velocity A m f(s) sin(2πx/5), with m²=(1−cos(2π/5))/4. The periodic Gaussian f sums width-8 images centered at 32 or at 32+64√2/13. We kept images indexed −3 through 3, for a negligible seam error. There is no microscopic gradient corrector. The smooth pulse and initial gradient are the same physical functions at every resolution. The main amplitudes span A₀/32 to 8A₀ for A₀=.009208151015845567.

We evolve u=(X−1)/A, whose local force is (1+A u) M(2u+A u²)/2. Linearization is obtained by setting the parameter A to zero in this equation while keeping the normalized initial u fixed. This avoids subtracting nearly equal vacuum fields and gives a direct small-amplitude control. All 125 directions evolve freely.

## Which charge is measured?

Left multiplication by X sends (x,y,z) to (x+1,y,z+y), preserving y and w=z−xy modulo 5. Along these 25 orbits we take the five-point Fourier coefficients qₖ of u using the negative exponential, normalized by five. The [GPU implementation](full.cu) sums over the full space and both positive harmonics

    J(t) = −h/25 Σᵢ Σᵧ,𝓌 Σₖ₌₁,₂ k Im[conj(qₖ(t)) (qₖ(t+dt)−qₖ(t))/dt].

Since u is real these coefficients include both signed pairs. The physical charge is A² times this value. The reported fractional change J(t)/J(0)−1 therefore has the same normalization at all nonzero amplitudes. We use the first adjacent-level value as the reference. Its maximum relative difference from the analytic instantaneous launch value was 3.52 × 10⁻⁷. Our [protocol](protocol.md) records 251 samples, spacing .128, through t=32. Extrema refer to those samples. Fast oscillations between them may be larger.

The spectral derivative D on each left orbit multiplies the five signed coefficients by ik, k=−2…2. It is skew and commutes with the right-hop M. With positive spatial stiffness operator L, the linear equation is u_tt=−(L+M)u. For the real inner product averaged over labels and integrated in space,

    J = −⟨Du,u_t⟩/2,
    dJ/dt = ⟨u,(LD−DL)u⟩/4.

The same identity holds for the increment of adjacent-level J divided by dt at each interior leapfrog step using the current u. Uniform scalar stiffness commutes with D. The diagonal b(pᵢg) generally does not. Hence even the linear model can change this charge, with a fractional effect independent of the launch amplitude. At each fixed finite grid and finite number of steps the recurrence is continuous in A, and normalized initial J is nonzero. Thus its small-amplitude limit equals the measured linear control. The existence of a nonzero commutator alone would not imply a nonzero signal for every packet.

## Refinement and packet position

All charge changes below are in ppm. The centered packet columns use the first center. The shifted column is the absolute peak for the second center. Departure from the five-component subspace is the maximum norm of u minus its average at fixed x over the other two labels, divided by initial displacement norm. The last column uses the centered linear control.

| N | Linear min | Linear max | Shifted peak | A₀ min | A₀ max | Outside subspace |
|---:|---:|---:|---:|---:|---:|---:|
| 1,000 | −770.74 | 0 | 507.61 | −772.88 | 0 | 2.470% |
| 2,000 | −251.60 | 0 | 244.78 | −248.94 | 0 | 1.662% |
| 4,000 | −86.83 | 0 | 106.00 | −86.66 | 0 | .932% |
| 8,000 | −40.78 | +4.66 | 40.78 | −43.11 | +4.65 | .546% |
| 16,000 | −15.78 | +8.26 | 15.78 | −16.07 | +8.29 | .299% |
| 32,000 | −8.67 | +4.80 | 8.67 | −8.50 | +4.99 | .153% |
| 64,000 | −1.81 | +1.37 | 1.81 | −4.07 | +3.16 | .075% |

The last two grid sizes are a [follow-up](refinement.md) with four amplitudes including the linear control. At A₀/32 the full trace differs from the linear trace by at most .20% of that mesh’s linear peak across all grids and both packet positions. On the finest grid the two signed extrema at A₀/32 are −1.81068 and +1.36723 ppm. The peak at A₀ instead reaches 4.07151 ppm. The finest linear and nonlinear maxima occur at t=4.096 and 20.864 respectively. Taking differences of their magnitudes would discard information about timing and sign. All signed extrema, endpoint changes and departures (`results.csv`) are stored as fractions.

## Crossover and checks

For homogeneous stiffness an x-only excitation stays in the five-component subspace. The [continuum C5 reference](reference.py) uses Fourier spatial derivatives with 128 points and RK4 at dt=.004. A 64-point, dt=.008 check and spatially constant run are recorded separately. At A₀ the continuum packet gives −3.37686 and +2.97382 ppm. At A₀/16 and A₀/32 the absolute peaks are 8.08535 × 10⁻¹⁰ and 1.01002 × 10⁻¹⁰ as fractions. The factor of 8.005 agrees with the cubic law. The spatially constant reference gives a factor of 8.006. The full 125-label homogeneous-stiffness control at N=2000 leaks at most 1.1 × 10⁻¹⁵ of its initial displacement norm. Its A₀ signed trace agrees with the continuum reference to .038 ppm. See reference values (`reference.csv`).

The crossover bracket (`cross.csv`) compares the homogeneous nonlinear peak with the measured linear peak on each heterogeneous mesh. At 1,000 cells it lies between 4A₀ and 8A₀. At 16,000 and 32,000 cells it lies between A₀ and 2A₀. At 64,000 it lies between A₀/2 and A₀. These brackets hold at both centers. They compare two control scales. The two extrema need not add or occur together. The actual full result at 2A₀ on the finest grid is −27.70 to +23.75 ppm, close to the homogeneous reference of −27.57 to +23.54 ppm.

Halving dt (`time.csv`) at 4,000 and 16,000 cells checks the linear, A₀ and 8A₀ trajectories at both centers. At 16,000 cells the centered linear peak changed from 15.779 to 15.758 ppm and the A₀ peak from 16.075 to 15.540 ppm. The largest matched trace change there was 1.79 ppm. Independent CPU checks (`audit.log`) used direct H₅ ordering, a dense matrix and Fourier transforms at the first five observation times, at both centers on the 1,000-cell grid, for the linear and A₀ cases. The largest absolute discrepancy across normalized J and both squared norms was below 2 × 10⁻¹⁵.

The calculation establishes an operational small-amplitude limit for these finite discretizations. A short sampled time horizon, a single periodic block, and two positions do not establish an asymptotic rate in h, an exact charge for a continuum limit, or long-time protection. Absolute charge changes still shrink with the squared field scale. The measured residual concerns fractional variation.

## Reproduction

Run `./replay.sh` with the project Python environment to regenerate the inputs, verify archived GPU diagnostics, rerun the CPU controls and rebuild the tables. The two [main](launch.sh) and [follow-up](fine.sh) GPU launches used cloudml2 devices 1 and 2 after preflight. Only the small traces, input table and logs were saved. In the CSVs j=−6 denotes the linear control, other values denote A₀ times 2ʲ. Ratio is h/dt.
