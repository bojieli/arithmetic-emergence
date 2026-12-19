# R649. Formation of a weak rotating core without an equilibrium radial profile

**A Gaussian with a selected internal direction assembled a breathing core close to R634 weak.** Its mean E50 went from 2.99 initially to 10.37, the squared overlap of the main rotating field rose from .408 to .981, and its late rate was .40681 through t=120000. Three random rotating controls at the same width and energy also formed weak cores, each with a different internal field from R634. The radial shape and scalar binding can develop dynamically. Selection of the long-lived orientation from generic disorder is unresolved.

## Target and test

The R634 weak preparation (`../../round634/weak/results.log`) at angular frequency .407 has E100=11.1062 with the 4π factor restored. In the R634 dt=.05 runs E100 stays within a fraction of a percent of baseline at ten million. This makes it a useful target for a formation test. R532 saw realistic clock rates in collapsing random clouds, but a frequency match alone gives little evidence of the internal structure of the R634 state.

The [protocol](protocol.md) distinguishes a weak analog from a branch match. All launches evolve the original potential with 125 fields in the w-independent spherically symmetric sector. R634 supplies the graph and a separate prepared control. It supplies no radial field, neutral tail or higher harmonics for the Gaussian launches. The force, fourth-order transformed radial stencil, even-reflecting outer ghost and cubic damping from radius 400 to 800 match R634. Launches use h=2, dt=.1 unless stated. The energy diagnostic uses full spherical normalization with centered momentum, summing shells through each aperture.

Start X−1 proportional to exp(−r²/2W²) times the real part of a cell vector Y. For rotating launches set P to the same Gaussian times .41562694 Im(Y). Match total energy including gradients and nonlinear terms. The random rotating family chooses independent complex Gaussian coefficients within the five-dimensional lowest k_z=2 eigenspace, with the same random direction for both initial widths. Uniform chooses the y-independent vector there. Selected instead uses the [weak quartic minimizer](../../round486/mixed/report.md) in that space. Its internal orientation is very close to the target by construction. Standing uses its real part without velocity. All uses a real random direction in the full mean-zero space without velocity. The last two are controls. No ansatz or symmetry restriction on the rotating mode is enforced during evolution.

A weak analog needs E100 within 15% of the target, E50/E100 within .10 of .9266, fitted angular rate within .0015 of .407 and mean E100 over 38000…40000 at least 90% of its 30000…32000 mean. Otherwise use 30000…40000 for all averages. Rates fit the descending zero crossings of the R525 coherent cosine detector at radius 10 with sample interval 2. The signed unwrapped phase slope of that cosine plus i times the corresponding sine provides a cross-check. They agree well on the circular launches. On stationary controls with multiple frequency components the crossing estimate can be misleading.

A branch match additionally requires three quantities above .95. At each snapshot every 200, Fourier transform r(X−1+iP/.407) in z. Call its +2 component Z at all 25 x,y sites through radius 100. Compute the squared complex inner product of normalized Z against the corresponding prepared weak reference. This permits an overall phase. Also compute the squared overlap of the two radial vectors of spatial cell norms and the fraction of ±2 power in +2. Require all three **mean** scores to meet the cutoff. The power is a diagnostic norm, without a conserved-charge interpretation. For each trajectory also report the best mean under a single fixed left translation (x,y,z)→(x+a,y+b,z+ay+c). The last shift is absorbed by phase. This is a partial symmetry check. Other graph automorphisms are not searched.

## Broad clouds

Initial E=16 at W=70 or E=18.24275 at W=100. The prepared control has its own energy. The full and best columns give direct and translation-optimized squared overlaps. The radial column omits internal direction. σR is the temporal standard deviation of the energy-weighted RMS radius within 100. A plus fraction shown as 1 is rounded.

| Launch | Start E50 | E50 | E100 | Rate | Full | Best | Radial | Plus | σR | Test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| native | 10.29 | 10.27 | 11.09 | 0.407050 | 1.000 | 1.000 | 1.000 | 1.0000 | 0.01 | match |
| selected70 | 3.42 | 11.48 | 12.72 | 0.405188 | 0.923 | 0.923 | 0.955 | 1.0000 | 4.94 | — |
| selected100 | 1.56 | 11.50 | 13.10 | 0.404966 | 0.887 | 0.887 | 0.937 | 1.0000 | 5.97 | — |
| random70 | 3.42 | 10.98 | 12.50 | 0.407885 | 0.087 | 0.366 | 0.977 | 1.0000 | 3.77 | analog |
| random100 | 1.56 | 10.78 | 12.30 | 0.406149 | 0.157 | 0.451 | 0.979 | 1.0000 | 1.37 | analog |
| uniform70 | 3.42 | 11.15 | 12.22 | 0.406024 | 0.471 | 0.471 | 0.978 | 1.0000 | 3.18 | analog |
| uniform100 | 1.56 | 11.45 | 12.96 | 0.405329 | 0.445 | 0.445 | 0.948 | 1.0000 | 4.86 | — |
| stand70 | 3.41 | 11.64 | 12.40 | 0.404805 | 0.525 | 0.525 | 0.975 | 0.4975 | 2.35 | — |
| stand100 | 1.56 | 11.52 | 12.72 | 0.405758 | 0.425 | 0.463 | 0.949 | 0.4991 | 5.18 | analog |
| all70 | 3.42 | 5.81 | 7.19 | 0.401963 | 0.020 | 0.033 | 0.861 | 0.4919 | 1.73 | — |
| all100 | 1.56 | 5.87 | 7.55 | 0.404288 | 0.023 | 0.067 | 0.850 | 0.4994 | 1.88 | — |

No broad launch in this first panel matched the full branch. The same selected orientation as in R486 produced slightly stronger binding in both cases. Random70 and random100 show that similarity of the carrier and radial profile can coexist with quite different internal structure. Stand100 passes the weak analog criterion with almost equal power in both directions. The additional rotation and overlap tests matter.

## Energy follow-up

After seeing the first panel I lowered the selected W70 energy to 14. I also tried W50 at 13, W40 at 12 and W30 at 11.2. The narrower starts already have substantial energy in the aperture. Noise70 adds independent normal coefficients of standard deviations 10⁻⁵ in displacement and 4×10⁻⁶ in velocity, multiplied by exp(−r²/288), with seed 649. Space70 uses that same perturbed launch with h=1 and time70 with dt=.05 separately. Rnd650…652 are three fresh W70 E14 rotating directions. The same gates and windows apply.

| Launch | Start E50 | E50 | E100 | Rate | Full | Best | Radial | Plus | σR | Test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| new70 | 2.99 | 10.18 | 11.34 | 0.407048 | 0.958 | 0.958 | 0.974 | 1.0000 | 4.02 | match |
| noise70 | 2.99 | 10.18 | 11.34 | 0.407048 | 0.958 | 0.958 | 0.974 | 1.0000 | 4.02 | match |
| space70 | 2.92 | 10.13 | 11.34 | 0.407047 | 0.959 | 0.959 | 0.974 | 1.0000 | 4.02 | match |
| time70 | 2.99 | 10.18 | 11.35 | 0.407025 | 0.958 | 0.958 | 0.974 | 1.0000 | 4.02 | match |
| new50 | 5.77 | 10.45 | 11.45 | 0.406810 | 0.972 | 0.972 | 0.984 | 1.0000 | 3.32 | match |
| new40 | 7.74 | 9.90 | 11.41 | 0.407208 | 0.924 | 0.924 | 0.951 | 1.0000 | 6.28 | analog |
| new30 | 9.82 | 9.95 | 10.91 | 0.407545 | 0.990 | 0.990 | 0.994 | 1.0000 | 2.10 | match |
| rnd650 | 2.99 | 9.70 | 11.34 | 0.408269 | 0.158 | 0.619 | 0.957 | 1.0000 | 5.32 | analog |
| rnd651 | 2.99 | 9.74 | 11.19 | 0.408002 | 0.152 | 0.598 | 0.977 | 1.0000 | 2.64 | analog |
| rnd652 | 2.99 | 9.69 | 11.32 | 0.407729 | 0.045 | 0.471 | 0.960 | 1.0000 | 4.74 | analog |

The W70 E14 full overlap starts at .408, nearly equal to the radial overlap .408. Thus the initial mismatch was overwhelmingly radial. Initially the prograde fraction is already .99989. Assembling the profile and generating the monopole are the nontrivial changes in this launch. The chosen orientation and rotation are inputs. All three random E14 controls satisfy the weaker analog test and fail the full branch test, even after translations. The sample is too small to infer an attraction probability.

The noisy W70 E14 candidate passes the original gate in both refinements. A single averaged overlap hides fluctuations. In the default noisy run the minimum in 30000…40000 is .889, and the mean during 20000…30000 was only .917. I extended that launch to t=120000. All nine consecutive 10000-unit windows starting at t=30000 pass. In the last window the rate is .406810, E100 ranges from 11.26 to 11.43, the minimum full overlap is .969 and mean radial overlap .989. Mean prograde power is .999999 of the ±2 pair and .9984 of the norm remaining after removing the uniform cell mean. The RMS radius still fluctuates with σR=2.795, versus .008 in the prepared control at 30000…40000. Even a high mean overlap allows substantial breathing. The extended result uses h=2, dt=.1, where propagation of high harmonics and R634's long-time losses are sensitive to discretization. These CPU experiments do not establish the R634 lifetime.

## Generated components

Neither the cell-average displacement nor the k_z=4 sector occurs initially in the noiseless selected Gaussian. For the h1 noisy run during 30000…40000, the radial vector of mean r(X−1) agrees with the prepared reference to mean relative L² error .0287. At h2 with dt=.05 the corresponding error is .0286. Thus the attraction-producing scalar field developed with a shape close to that of the prepared object.

I estimated the second harmonic using the k_z=4 component of r[X−1+iP/(2ω)] aligned by twice the fundamental phase. Its complex coefficient along the reference averages .955−.041i for h1 and .978−.036i at half dt. The mean relative errors of the full second-harmonic vectors are large, .670 and .583. Even the h2 prepared control has .596 error by t=40000. Removing the assumed counterrotating third harmonic with (3X+iP/ω)/5 and comparing to the R494 harmonic coefficient leaves similar errors. The evidence supports approximate alignment of the dominant mode and the monopole. The small radiating components remain unresolved.

## Replay and files

Use `sh local.sh` for archived diagnostics or `sh replay.sh` on Apple silicon with clang++ and the R408 Python environment. Set PYTHON to an equivalent interpreter with NumPy and SciPy if needed. The former reads R634's weak_0.bin and R494's weak.npz. No GPU is required. The 22 histories include refinements and repeated launches. In data/ the y arrays contain t, coherent cosine and sine, mean scalar shift at 10, E50, E100, E150 and RMS100, stride 2. The q arrays contain t, full and radial overlap, prograde fraction, prograde fraction after removing the scalar, and 25 translation scores at stride 200. Examples retain r(X−1) and rP inside 100 every 10000 as float32. The later controls also archive mode comparisons every 200. The initial sweep stored only the selected snapshots for these extra checks. The full replay regenerates them. The main overlap and energy diagnostics are identical under the two storage choices. See results.txt for the 40000 scores and compare.txt for the longer run. Verification checks retained fields against the score arrays.

`export.py` writes the input cases listed in export.txt using the exact R629/R634 header, h1 and R800. The exported displacements and momenta include the factor r. R629/R634 outputs require a 4π multiplier for comparison to these energies. Gaussian and higher denote the selected W70 E14 and E16 states. Random, uniform and rest use E14 and random16 uses E16. The suffix is the noise amplitude. Checksums are in gaussian.sha256. These are input files for independent longer runs.
