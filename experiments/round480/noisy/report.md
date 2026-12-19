# R480 | What a noisy one-site observer can predict

**A single actuator and one detector can predict two held-out wave profiles well for a generic trial, yet miss a simple positive interaction.** Across 2,500 translated preparations, doubling the number of active sites per reset substantially improved conditioning. Even then, detecting a departure from orig was much easier than learning enough of that departure to predict new measurements.

## Experiment

R469 leaves 31 unknown parameters among radius-one homogeneous quartics after fixing the graph group and Hessian. I used an orthonormal basis of that nullspace in the monomial orbit coordinates. The detector reads only displacement, never derivatives. The forward model integrates the nonlinear cell with canonical kinetic terms and all 625 components by leapfrog. There is no smooth spatial gradient. The test waves are internal Fourier profiles. The estimator assumes the correct locality, graph, normalization, Hessian, scheduler and reset conditions.

A fixed detector reconstructs a full relative response by translating each pattern through 625 independent resets. Four profiles displace one site by .25, −.25, .125, −.125. The comparison splits the same Euclidean amplitude in 4:3 ratio between two sites at differing separations. This matches initial norm and sample count, not energy. Samples every .5 through t=16 give 80,000 independent noisy scalar observations per design. Independent noise and repeatable resets are optimistic assumptions.

The first hidden perturbation is a fixed random coefficient vector of norm .01. Its global positivity is unverified. Use the full forward trajectories from this perturbed potential as synthetic data. The two withheld initial displacements are .04 cos(2z+.43)(1+.2 cos x) and .025[cos(z+x)+sin(y+2w+.1)], with angular labels measured in units 2π/5. Scores are RMS errors through t=8 across all translated readouts, divided by the RMS difference between the true and orig signals. Those denominators are 3.10×10⁻⁵ and 2.89×10⁻⁵. This isolates what nonlinear inversion contributes.

## Information and finite noise

| Prepared sites | Horizon | Largest singular value | Smallest | Condition |
|---|---:|---:|---:|---:|
| 1 | 8 | 13.56 | 9.08×10⁻⁶ | 1,493,256 |
| 2 | 8 | 7.40 | .001321 | 5,606 |
| 1 | 16 | 21.31 | .0003117 | 68,375 |
| 2 | 16 | 10.89 | .002712 | 4,016 |

These are raw displacement Jacobians around orig, verified against independent centered parameter differences to relative error below 2×10⁻⁹ at step 10⁻⁵. At RMS noise 10⁻⁵ and t=16 the least-visible .01 perturbation has linearized signal-to-noise .312 for the one-site design and 2.71 for the two-site design. These figures assume the direction is known.

For the 128-draw comparison, project independent Gaussian noise onto the Jacobian's left singular vectors, exactly sufficient for this linear estimator. With linear synthetic truth, ordinary least squares has RMS relative coefficient errors 316% and 50% at t=16 and σ=10⁻⁵ for one and two sites. Ridge with an isotropic prior of total RMS .01 reduces those errors to 36.5% and 31.4%. Under actual nonlinear data, even σ=10⁻⁷ gives 49.5% and 14.2% coefficient error in a single linearized ridge step. The small 1.2% trajectory linearization error aliases strongly into weak directions. See errs.csv for the full projected noise tests. Wave predictions there use tangent responses.

I then used three regularized Gauss–Newton updates including exact nonlinear derivatives and evaluated the resulting laws by forward simulation on both held-out profiles. Each row below uses **one full independent noise draw**, separate from the 128-draw tangent benchmark. The nominal prior scale is supplied and matched to the truth. The inversion never sees the wave holdouts.

| Sites | T | Noise | Coefficient error | Wave 1 error | Wave 2 error |
|---|---:|---:|---:|---:|---:|
| 1 | 8 | 10⁻⁷ | 5.59% | .209% | .255% |
| 2 | 8 | 10⁻⁷ | 1.71% | .054% | .098% |
| 1 | 16 | 10⁻⁷ | 1.44% | .023% | .056% |
| 2 | 16 | 10⁻⁷ | .455% | .035% | .042% |
| 1 | 8 | 10⁻⁵ | 53.4% | 1.47% | 1.97% |
| 2 | 8 | 10⁻⁵ | 45.7% | 1.61% | 1.75% |
| 1 | 16 | 10⁻⁵ | 39.4% | 1.61% | 1.76% |
| 2 | 16 | 10⁻⁵ | 27.8% | 2.40% | 1.47% |

At t=16 and σ=10⁻⁵, absolute wave errors were 5.01×10⁻⁷ and 5.08×10⁻⁷ for one site and 7.45×10⁻⁷ and 4.24×10⁻⁷ for two. Both passed the predeclared 10% prediction test. This does not certify generalization to the entire interaction class. Replacing the hidden law by the weakest singular direction of each design gave 226%,129% and 93%,83% wave errors respectively. Both failed.

## A physically admissible hidden term

The follow-up uses a sum over centers of (X_{x+}−X_{x−})²(X_{y+}−X_{y−})² with a smaller contribution from (X−X_{w+})⁴. Subscripts refer to the graph hops at each center. Normalize each coefficient vector separately, mix 1 to .1, then normalize to total .01. This deformation preserves the full graph permutation group and Hessian, is manifestly nonnegative and drops the independent component sign symmetry. Its detector force agrees with an independent energy derivative to 2.6×10⁻¹¹. The two held-out excess signals now have RMS 1.98×10⁻⁷ and 1.57×10⁻⁶.

| Noise and stimulation | One-site errors | Two-site errors |
|---|---:|---:|
| 10⁻⁵, original | 365%, 93.6% | 594%, 81.7% |
| 10⁻⁵, doubled | 51.6%, 49.0% | 25.6%, 6.22% |
| 10⁻⁷, original | 27.7%, 4.56% | **5.26%, .470%** |

Only the last two-site case passes both gates. Under original amplitudes at noise 10⁻⁵, the ideal known-alternative separation ‖trajectory difference‖/σ is 29.55 for one site and 13.55 for two. A binary test could distinguish the alternative from orig, even while learning 31 unknowns fails. The inversion does not impose positivity. Relative errors on very small excesses are especially sensitive to contamination by spurious fitted directions. The no-change predictor would score 100%.

## Numerical sensitivity

When simulation and inference share dt=1/32, small errors benefit from matched discretization. Repeating both at 1/16 still passed the generic wave threshold at σ=10⁻⁷, T=16. Fitting 1/32 data with a 1/16 model gave wave errors 32.7%,43.1% for one site and 12.6%,31.2% for two. Every one failed. The inverse problem requires a better controlled forward solver.

Against 1/128 data, the one-site model at dt=1/32 gave 10.1%,13.4%, improving at 1/64 to 1.94%,2.68%. Richardson extrapolation combining 1/32 and 1/64 gave .783%,.904%. Also extrapolating the reference using 1/64 and 1/128 gave .110%,.0217%. These follow-ups use one common noise draw. Their improvement supports temporal discretization as the source of the discrepancy, without proving convergence of every inverse direction.

## Replay

The compact CPU inputs basis.npz and positive.npy retain the actual coefficient basis. Copy this folder to a Linux CPU directory with NumPy and g++ and run `sh remote.sh`. The command rebuilds the tangent solver and emits text summaries, errs.csv and temporary trajectory arrays. The optional command `uv run --with numpy --with python-flint python positive_basis.py` regenerates both coefficient files from R469 and also checks the energy derivative. Regeneration can rotate the SVD null basis across numerical libraries, changing the seeded random law. Use the archived files for direct replication. Larger raw arrays can be regenerated on the recorded host. No GPU was used.
