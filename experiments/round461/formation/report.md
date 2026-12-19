# R461. Energy clumps under both arithmetic rules in a pinned cold sheet

The arithmetic rule allows energy concentrations to form even while the charge diagnostic changes. This statement is for planar data on a static pinned background. The disordered gas did not pass the same test. Releasing the homogeneous mode in the periodic box prevented the strong concentration in both cases.

## Archived 3D test

I used the local R410/formation/res snapshot, matching all gas argument keys except rule, out, pin and freeze, then pairing orig and rev with the same background treatment. Identical argument sets repeated under a different run name count once. I required the final sample to reach the configured duration. The 52 pinned pairs and three free pairs agree on initial total energy within 2.2×10⁻⁹ relative. Maximum absolute energy drift is 0.75% on this archive. This is a comparison of the two rules at matched resolution. It does not assume matching random fields under mesh changes.

| speed width | pinned pairs | orig late Q/Q₀ | rev late Q/Q₀ | orig late C2s | rev late C2s |
|---|---:|---:|---:|---:|---:|
| .05 | 16 | .342 | 1 | 2.75 | 16.13 |
| .15 | 27 | .567 | 1 | 3.56 | 7.84 |
| .30 | 9 | .901 | 1 | 1.74 | 2.45 |

Numbers are medians of final-third time averages over full samples, pooling densities, sizes and durations. Q=N1+N2. The late fraction of samples with at least one charge detection has median zero under orig for both .05 and .30. C2s is normalized by instantaneous charge, so its denominator changes. Neither statistic resolves unconditional energy localization. All three free pairs at .15 have median first sampled sign change in mean X at t=150, and median late detection fraction zero. These are small free samples.

## New unconditional test

I ran 528 CPU evolutions. The periodic 25-component model is constant along two physical axes, an invariant subspace of the 3D continuum equations. The y and w **internal** labels are suppressed too. The C++ code implements the original quartic and its k=±1 sign average, fourth-order spatial differences and staggered leapfrog. Pin removes the uniform acceleration. Freeze projects out the cell-average acceleration separately at every point. The analytic Hamiltonian density uses V=X·∇V/4 with cell averaging, synchronized kinetic energy and a positive gradient density. For lattice spacing h, each component contributes [(Δ₊X)²+(Δ₋X)²]/(4h²)+(Δ²X)²/(24h²), using unscaled differences. Its spatial sum generates the fourth-order stencil. No charge selection enters.

The initial state is the lowest k=2 eigenvector on a uniform mean of one, with nominal energy density 10⁻⁴. The gas has Gaussian random Fourier coefficients of spectral width m×.15 and cutoff π/8, identical physical input across meshes. There is no neutral pre-relaxation or extra cellwise noise. The cold follow-up replaces the zero Fourier coefficient by unity and suppresses other Gaussian coefficients by .001√(256/period). This is a per-mode factor. The protocol's shorthand of 0.1% RMS is inaccurate for the summed perturbation. The measured initial peak contrast near 1.01 is the applicable scale.

I scanned all periodic length-32 intervals for the greatest mean energy divided by global mean. The criterion was a final-third (t=1600…2400 with stride 10) time-average peak exceeding twice the initial ratio, beating the paired frozen control, with less than 1% global energy error. Results below are medians over eight common seeds at L=256, h=1, dt=.1.

| Initial data | rule | initial | pinned | frozen | free | pinned passes |
|---|---|---:|---:|---:|---:|---:|
| gas | orig | 2.042 | 3.118 | 2.331 | 1.316 | 0/8 |
| gas | rev | 2.042 | 3.269 | 2.569 | 1.331 | 0/8 |
| cold | orig | 1.010 | 2.936 | 1.008 | 1.252 | 8/8 |
| cold | rev | 1.010 | 3.024 | 1.019 | 1.330 | 8/8 |

The cold free background crosses zero at median t=150, well before first doubling in pinned orig (560) and rev (550). Neither free nor frozen cold sheets passed the doubling requirement. At h=2,dt=.2 the pinned cold medians are 2.933 and 3.028. At h=1,dt=.2 they are 2.926 and 3.022. Maximum sampled energy error across the full 528 runs is 0.15% and below 0.01% on the finest runs. At L=512, h=2, dt=.2, both cold pinned rules still pass on every seed with independent periods 128, 256 and 512. Exactly repeating the 256-period initial data to 512 changes late pinned peaks by less than 4×10⁻⁹. The free orig counterpart differs by up to .022, so its late time trajectory is much more sensitive.

The gas ordering is volume sensitive. At L=256 on the finest mesh, pinned beats frozen in 8/8 orig and 7/8 rev. At L=512, h=2 and dt=.2, it beats frozen in just 2/8 orig and 0/8 rev. The volume comparison changes the discrete random-mode ensemble, and gas already has substantial concentrations at t=0. There is no robust claim that the pin increases late peak contrast in disordered sheets.

**Scope.** The cold follow-up was chosen after the negative gas test. These are sheets with infinite transverse extent in the infinite-space idealization. The experiments neither demonstrate 3D particle formation under orig nor establish persistent tracking of an individual concentration. The pin is an imposed constraint. At fixed mean density an unpinned homogeneous periodic solution can roll before inhomogeneous modes become nonlinear, quite unlike an isolated finite object with vacuum at infinity. No cosmological expansion dynamics has been supplied here.

## Replay

Use python3 archive.py from this directory. The scripts run.sh, cold.sh and refine.sh use six CPU workers and g++ on cloudml3 in /public-tools/r461. Run in that order. Alternatively extract the saved data.tgz, cold.tgz and fine.tgz here. Run python3 analyze.py, python3 coldscore.py and python3 fine.py. Columns of the raw time series are t, mean X, mean energy density, maximum interval contrast and mean squared energy density divided by squared mean density. rev0 is orig, rev1 is rev, pin0 free, pin1 global pin, pin2 frozen. A first-event time 5000 in cold.csv denotes no observed event.
