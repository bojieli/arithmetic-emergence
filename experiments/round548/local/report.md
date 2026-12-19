# R548 | Relative time direction from coupling

**Twenty independently reversed clock records can be aligned using the original interaction.** All 32 primary panels recover every relative orientation, including those with reversed reference histories, then pass the offset, rate and spatial-coefficient gates. These primary states are smooth enough for a simple neighboring increment comparison to recover the same signs. A stronger test with alternating fields separates the two methods. The result identifies a *relative* ordering. Simultaneous global reversal remains a symmetry.

## Observation model

Use R541's R515 orig unpinned cell system. Each of 20 observers supplies 81 ordered samples of all 625 components on a locally uniform nominal tick .05, with no remote timestamps, momentum or initial state. Hidden clocks have offset uniform ±.25 and rate error RMS .003. The simulator adds independent Gaussian noise per scalar reading then reverses each entire record independently with probability 1/2. The observer gets the resulting array, known graph, nonlinear acceleration scale, spatial operator shape, and a rough assumption of overlapping clocks. The nonlinear force fixes the unit as in R541. The direction of observer zero sets the sign gauge. Midpoint offsets therefore flip when its stored direction flips, while inverse-rate corrections do not.

## Why the sign problem simplifies

Reflect each record about its own midpoint to obtain its even and odd parts E,O. At a test sample, a candidate orientation sᵢ=±1 yields Xᵢ=Eᵢ+sᵢOᵢ. The odd part of an original nonlinear neighbor product is exactly

    odd(Xᵢ Xⱼ²) = sᵢ Oᵢ(Eⱼ²+Oⱼ²) + 2sⱼ EᵢEⱼOⱼ.

This identity includes i=j. The linear spatial force and the acceleration term are also linear in signs. Thus the entire odd weak residual at assumed spatial coefficient g is **(A+gB)s**. The signs are not inferred by treating temporal order as an arbitrary shuffle. Precisely two orientations per locally ordered record are allowed.

Use R537's compact polynomial window centered at 2.75 minus its reflection centered at 1.25, half-width .65. Compute odd residual coefficients using Simpson integration on local samples, so no interpolation is needed for this stage. Independent direct evaluation under six random sign assignments reproduced the matrix expression within 1.78×10⁻¹⁵. The identity is exact at these samples. Approximate simultaneity only enters when minimizing the residual, since offsets and rates have yet to be estimated.

At assumed g=1 take the smallest right singular vector, round its components to signs and normalize the first sign to +1. Feed the reoriented samples to the R541 integrated residual fit, solving for 19 offsets, 20 rates and g, initialized at zero shifts and unit rates and g. Both fits use equation rows 0 mod 5, and held-out residuals use 3 mod 5. The input fields overlap. The sign stage requires a 20-column singular decomposition in place of 524,288 relative sign trials. For fixed stencil degree, the corresponding normal matrix stays sparse because only pairs of co-occurring neighbors contribute. Dense eigensolution costs cubic time in the number of observers. Sparse iterative eigenmethods are possible, but no larger network has been benchmarked here.

## Primary blind tests

For each state and g, four independent clock settings were reused for clean and noisy comparisons. Two settings reverse the reference. Each run scored all 19 free signs. All orientation vectors matched, as did the simple baseline that propagates the signs of dot products of neighboring 625-entry differences across the ring. Every final fit had rank 40. The following are maxima across four draws of per-run 95th percentile errors at field noise 10⁻⁵. The last column is the largest relative coefficient error.

| State | g | Midpoint offset | Inverse rate ppm | g error |
|---|---:|---:|---:|---:|
| Mixed | 1 | .000337 | 35.1 | .178% |
| Mixed | .64 | .000408 | 34.8 | .272% |
| Wave | 1 | .001230 | 139.5 | .130% |
| Wave | .64 | .001249 | 146.1 | .191% |

Clean maxima were .00000539 and 1.73 ppm. Noisy held-out weak residual RMS stayed below 4.07×10⁻⁵. These are repeated observation checks on four trajectories and four sign settings, not 32 independent physical replications.

## Discriminating controls

For the follow-up, alternate the signs of initial perturbations X−1 and momentum across successive cells. Also test independent white initial perturbations. At 10⁻⁵ noise, ±.25 offsets and g=1, force-based orientation recovered all 12 alternating sign patterns while the neighbor-increment method got zero complete patterns and missed ten signs every time. On white states both solved all 12. Under both starts, the first two signed trials yielded joint 95th offset errors below .00032 and rate errors below 41 ppm.

There are two separate failure modes. Widening the offsets to ±.45 on the alternating g=1 case caused six of twelve orientation failures even with the right coefficient. Keeping ±.25 but using actual g=.1 caused twelve failures when the first stage assumed unity. Supplying .1 fixed all twelve. Constant or exactly time-even histories give a zero sign matrix and cannot discriminate direction. Reversing every record simultaneously negates the odd residual, leaving its squared norm unchanged.

### Profiling the coefficient

After observing the g=.1 failure, generate candidates at 21 equally spaced coefficients 0 through 2. For each rounded sign candidate minimize the squared residual over g analytically, clipped to [0,2], then choose the best. Test on 12 fresh clock settings per condition, keeping ±.25 offsets and field noise 10⁻⁵. This is a heuristic search over coefficients. No proof of joint optimality is assumed.

| State | g | Correct with unit initialization | Correct after profiling |
|---|---:|---:|---:|
| Alternating | .1 | 0/12 | 12/12 |
| Alternating | .4 | 12/12 | 12/12 |
| Alternating | .83 | 12/12 | 12/12 |
| Alternating | 1.25 | 6/12 | 12/12 |
| White | .1 | 11/12 | 12/12 |
| White | .4, .83, 1.25 | 36/36 | 36/36 |

Two alternate relaxations, projecting A off B or using the singular vector of the augmented matrix, missed two of twelve alternating g=1.25 cases. Full calibration of four profiled g=.1 records recovered g within .00003 and midpoint and rate errors below .00047 and 29 ppm at the 95th percentile.

### Fixed-coefficient optimality check

For a candidate s set Q=(A+gB)ᵀ(A+gB), L=Q−diag(s ⊙ Qs). Then Ls=0 and for any other sign vector z, zᵀQz−sᵀQs=zᵀLz. If L is positive definite orthogonal to s, the minimizers are precisely ±s. This tests a discrete optimum without enumeration. It certifies the chosen surrogate at the given g, not physical correctness of a misaligned history.

All 32 primary cases passed the numerical eigenvalue test with margins at least .00394 relative to ‖Q‖₂. In another 48 cases with profiled g, alternating fields and both ±.25 and ±.45 offsets, the test accepted 42 correct solutions and rejected six wrong ones. All failures were at g=1.25 and ±.45 offsets. This is a useful abstention test for those cases, without a guarantee against model error.

## Interpretation and replay

No absolute arrow of time has appeared. Pairing every local trajectory with its reversed version yields the same equation and physical fit. This removes shared orientation as a necessary *input* on the tested records. It retains ordered local histories, reliable component labels, simultaneous internal readings, sufficient overlapping records, uniform affine clocks and a known time-reversal-invariant interaction basis. Offline comparison is assumed. Larger drift, more general forces and causal online exchange remain open.

Run `sh run.sh` from here using R408's environment and a C++ compiler. The script imports R541's helpers and R537's stencil and kernel. trials.csv, summary.txt, checks.txt, stress.csv, stress.txt, adapt.txt and certificate.txt record all tests. Local CPU only.
