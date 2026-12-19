# R1093 | Calibrated one-bit computation with unequal speeds

**The original panel missed its 90% criterion. In a separately frozen follow-up, 7 of 32 alternating primitive media exceeded 90% on both sets of test launches despite speed gaps of at least 19.46%.** The same task can reward different media depending on whether the detector is calibrated in each medium. Small speed spread is insufficient by itself, and in the enlarged experiment it is unnecessary for this particular computation.

This is an externally prepared two-bit sign test with a trained detector and measurement noise. It does not produce an autonomous observer, repeated gates, fault tolerance, or a selection principle. The tests compare one spatial direction. They do not address rotational invariance or a uniform bound on all signals.

## Frozen primary

[Protocol](protocol.md) · Panel (`speed.csv`) · Direct curvature solves (`exact.csv`) · All per-ID scores (`scores.csv`) · Per-launch scores (`scenarios.csv`)

Use the 125-label original nonlinear law, no sign-twist averaging. With displacement u relative to +1, label g, axial bond coefficients b and h=.02, integrate

    üᵢ = [bᵢ (uᵢ₊₁ − uᵢ) − bᵢ₋₁ (uᵢ − uᵢ₋₁)] / h²
         − (1 + uᵢ) M (2uᵢ + uᵢ²) / 2

where multiplication and squares are componentwise and M is the four-neighbor right Cayley Laplacian divided by eight. Use the axial R718 static stiffness table b(pg) and conserved labels across bonds. The box has side 80 and periodic boundaries. The centered time step is .01, duration 36. Each run starts at the exact homogeneous position and two compact, spatially disjoint **velocity** inputs. The total kinetic energy h Σᵢ mean_g(vᵢ²)/2 is .028 for every sign pair and material. No forcing is added later. The missing-bit control deliberately uses half this energy.

Both packets use the first positive mass eigenspace projection of the label-zero delta normalized to unit RMS. Their profiles are cos(kr) cos²(πr/10) on |r|<5, zero elsewhere, individually normalized. Their signs s,t encode the two bits. Both are launched at once on opposite sides at distances d−δ and d+δ. The relative arrival delay is controlled through distance. A velocity-only packet can propagate both ways. A path going around the far side from initial support to detector is at least 65 units, exceeding the fastest local speed times duration (52.2). This is a scale check, not a strict lattice support argument.

| Independent uniform jitter | Calibration, 24 settings | Test, 32 settings |
|---|---:|---:|
| d | 9 ± .20 | 9 ± .35 |
| δ | ±.24 | ±.40 |
| k | .82 ± .020 | .82 ± .035 |

The same launches and support phases are used across all materials. Requested circular shifts come without replacement over 125 sites, so calibration and test phases are disjoint only to the extent allowed by the actual word period. The data include all four signs for every setting. Packet start time, sampling cadence, graph, internal polarization and readout position are supplied.

### What counts as computing

Measure one scalar at one axial point, the mean displacement over the 125 internal labels, every .5 time units from 8 through 36. Assume additive independent Gaussian readout errors of standard deviation σ=.002 on each of the 57 samples. A detector calibrated on its own material uses a single affine threshold on that history. Positive means equal signs. Negative means XOR true. For centered calibration histories X and y=st, the weight is

    w = (XᵀX/N + σ² I)⁻¹ Xᵀ y/N.

This integrates the noise in the training objective. Accuracy on a clean held-out history x equals Φ(y wᵀ(x−mean_train)/(σ‖w‖)), with random guessing for a vanishing weight. We integrate over measurement noise analytically. The experiment averages probabilities over four inputs and the held-out settings, without access to shift, distances, carrier or speeds at test time. No stochastic dynamical noise was used. The linear readout has memory and calibration data supplied externally. Training includes every truth-table entry, so the generalization tested is across launches.

### Independent speed test

Speed is the square root of a k² coefficient in ω² about the uniform vacuum, computed at finite spacing before any refinement. Gap is max over all branches of |cⱼ/c₀−1| relative to the neutral speed. The [R886](../../round886/flow/report.md) trial and residual bounds classify high (lower bound ≥5%) and small (upper bound ≤1%) before evaluating XOR. The [direct solver](exact.py) also minimizes the [R881](../../round881/cone/report.md) cell functional for every vector in each mass basis and diagonalizes each relaxed quadratic form. All direct values fall inside the numerical bounds with 10⁻⁸ allowance. The largest absolute equation residual is 1.34×10⁻¹⁰. Uniform and frozen media have spatially constant coefficients, so their curvature reduces to compression inside each mass block.

### Results

Each row averages eight IDs. These are designed contrasts. Several IDs differ solely by group translation or generator direction, so their speed spectra coincide despite differences relative to the launch polarization. Treat the eight as configurations, not eight independent estimates of a universal effect.

| IDs | Material | Gap | Own detector | Shared detector | Own, half noise | ≥90%, main |
|---|---|---:|---:|---:|---:|---:|
| 0–7 | Uniform control | 0 | 74.17% | 55.30% | 85.09% | 0 |
| 8–15 | Balanced tours | .283% | 74.54% | 73.83% | 90.17% | 0 |
| 16–23 | Unbiased bridges | 2.23–3.35% | 71.99% | 65.94% | 82.88% | 0 |
| 24–31 | Slab-biased bridges | 2.59–3.88% | 71.29% | 63.69% | 80.67% | 0 |
| 32–39 | Five-step cycles | 10.11–13.81% | 80.07% | 66.92% | 94.81% | 0 |
| 40–47 | Frozen offset controls | 22.02% | 91.50% | 45.54% | 99.50% | 5 |

Only IDs 8–39 require primitive steps everywhere. The balanced words are right translations of the 125-step R718 tour, the bridges are conditioned to return at 125 steps per R886, and the cycles repeat one signed primitive generator. No primary primitive ID reached 90%. The two controls change admissibility by removing primitive changes along the axis. Neither small gap nor exact equality sufficed for the fixed threshold. The fastest and slowest uniform controls score 68.31% and 89.59% despite both having zero gap. Half noise is a separate predeclared comparison in which every cycle reaches 90%. Control and noise table (`summary.txt`).

**Calibration changes the ranking.** Every individually calibrated cycle beats every individually calibrated tour. Averaging within family, cycles lead on all 32 paired launches. The launch bootstrap (`audit.txt`) gives a 5.53 percentage point mean difference with descriptive 95% range 4.95–6.11. With one common detector trained on the first four IDs per family, cycles instead trail by 6.91 points (5.12–8.62). Restricting evaluation to the four wholly unseen IDs per family gives 65.84% for cycles versus 73.91% for tours. The bootstrap conditions on the panel and trained weights.

A follow-up baseline check (`transfer.txt`) trained one pooled decoder after subtracting each material's own calibration mean and used the corresponding mean at test time. That extra calibration erases the reversal on unseen IDs (68.96% cycles, 68.36% tours). The original common decoder also performs below chance on some frozen controls, a systematic transfer failure. The ranking is sensitive to the information given to the readout.

Both linearized dynamics and the missing-bit sham give exactly chance for the specified refit on the frozen control subsets. The norm of the sign-product waveform is below 10⁻¹⁸ in the linear case and exactly zero with one bit deleted. Removing the product term algebraically from nonlinear traces and retraining also gives chance. With dt halved on six held-out settings per ID, the largest absolute accuracy change was below .00012. CPU checks (`verify.txt`) on IDs 8, 33 and 47 at setting 24 reproduce the GPU traces within 4.2×10⁻¹⁵.

## Alternating primitive follow-up

[Separate freeze](alternate.md) · Speed bounds (`altspeed.csv`) · Scores (`altscores.csv`) · Launch outcomes (`altscenarios.csv`) · Summary (`altsummary.txt`)

The strong frozen controls motivated a primitively admissible intermediate case. Alternate a single signed group step with its inverse, making both transitions primitive. At h=.02 the two-bond motif fits the side 80 exactly. The first eight cases keep the initial two offsets of the original five-step cycles. The other 24 sample new edges. Repeat the old calibration unchanged on each new medium. The gate now requires ≥90% mean on both 64 fresh tests and the original 32 test launches. The new tests draw fresh positions and wave numbers from the original test intervals and sample the two phases. This is a distinct intervention after the first result. Two-bond words cannot close in 125 steps, so the example extends the material class beyond a fixed 125-layer cell. It meets the same physical box and spacing and the same primitive-seam constraint.

Seven IDs (50, 55, 56, 57, 62, 67 and 74) met the two-set criterion. Across all 32 the fresh mean was 87.42%, ranging from 77.53% to 93.72%, and the original-set mean was 87.20%. Both null controls gave chance throughout. Time refinement changed individual setting accuracy by less than .00020 in every paired test. ID 67 had the highest fresh mean (93.72%, original-set 92.88%). Its branch gap was 19.46%. None of the 32 reached 90% separately on every sign pair or every launch. The following example was selected from the first eight before all results were available.

**ID 55** starts at group index 12 and alternates Y⁻¹ then Y (offset indices 12 and 7). It gives 93.15% on the fresh set and 92.70% on the original set. The neutral speed is .8561834 and the worst long-wave departure 19.46268%. Its minimum fresh launch score is only 67.38%, and its weakest truth-table entry averages 88.29%. The primary shared detector transfers at 63.86%. These differences matter when interpreting the word “reliable.”

The calibration check (`altcheck.txt`) for this example gives a minimum fresh-set mean of 91.47% over deleting one calibration setting and 93.05% over deleting one fresh test setting. The descriptive 95% launch-bootstrap range is 91.05–95.08%. This interval treats ID 55 as fixed and omits selection across media. CPU replay of fresh setting 24 agrees within 2.3×10⁻¹⁵. This is a finite test-set counterexample under a specified mean criterion. It does not establish a population lower confidence bound or worst-case reliability.

### Are the mismatched modes irrelevant to the launch?

The polarization check (`selected.csv`) projects the actual input vector onto the curvature eigenvectors in its own mass block at long wavelength. Weight each branch by its squared projection, normalized to sum to one. For ID 55, 91.23% of this weight sees a speed more than 5% from neutral, and the weighted RMS departure is 8.62%. For balanced ID 8 the corresponding figures are 0% and .041%. The gap is not confined to an unrelated high mass block. Actual finite packets span nonzero spatial frequencies, so the weights do not measure their transported energy fractions.

### Why the decoder succeeds

For each launch, write the noise-free history as a + s b + t c + st d. The balanced affine least-squares direction is proportional to the inverse covariance of a, b, c and centered d, with σ²I added, times mean d. Indeed the full covariance differs by the rank-one term mean(d) mean(d)ᵀ, which changes only the scale of that direction. The decomposition (`mechanism.txt`) projects all four terms onto the unit fitted direction, scaling by σ.

| ID | Mean product signal | RMS baseline shift | RMS single-bit leakage | Score | If baseline known |
|---|---:|---:|---:|---:|---:|
| 8, balanced | 1.32 | 1.75 | .039 | 74.54% | 90.62% |
| 33, cycle | 1.99 | 1.62 | .263 | 84.01% | 97.20% |
| 55, alternating | 2.67 | 1.44 | .082 | 93.15% | 99.58% |

The last column removes the true sign-independent response of each test launch while keeping the same fitted weights. This diagnostic uses all four sign cases, information unavailable to the actual decoder. The varying sign-independent response is the dominant projected nuisance. The gain for the alternating case combines a larger product signal with reduced baseline sensitivity. The table uses the respective primary and fresh test ensembles. The original 32 settings also give a substantial advantage for ID 55.

The task has a fixed carrier, polarization, direction, launch-time prior and observation interval. The common-speed and reliability measurements share a medium, not a data-fitting objective. The medium can alter absolute speed, overlap, conversion to the neutral channel and nuisance variability together. No causal effect of speed dispersion alone follows from these comparisons.

### Is a scalar effective speed an adequate description?

[Exploratory test](mechanism.md) · Measurements (`ablate.txt`)

For ID 55, rerun the first eight fresh settings on a fivefold coarser mesh with dt=.02. Compare the original two-layer pattern on that mesh, each label's harmonic stiffness repeated uniformly in space, and the same neutral stiffness c₀² on every label. Keep the nonlinear graph and the original calibrated weight vector. The eight launches are unusually easy. Accuracy here measures transfer, not how well a new decoder might do in another medium.

| Model | RMS neutral waveform error | Relative product waveform error | Accuracy |
|---|---:|---:|---:|
| Fine original | 0 | 0 | 98.71% |
| Coarse alternating | .000106 | .241% | 98.67% |
| Coarse label-wise harmonic | .000068 | .142% | 98.69% |
| Coarse scalar at c₀ | .051934 | 52.80% | 50.00% |

The relative error uses joint L² over time and the eight product waveforms. Resolving the layer-scale interference is unnecessary for this approximation. Retaining the contrasts between labels matters. The scalar surrogate loses both the product shape and the sign-independent baseline. This test cannot isolate their individual causal effects on accuracy.

### How much synchronization does it need?

An exploratory timing stress test (`jitter.txt`) shortens the nominal window to 9–35, leaving space for a global shift drawn uniformly from −1, −.5, 0, .5 and 1. The same ordered samples are available, without the actual shift supplied to the readout. ID 55 scores 92.21% at fixed timing, falling to 68.37% when the shifts are introduced only at test. Augmenting training histories with the same five shifts restores 95.25% across shifted tests. These are correlated subsamples from the 24 launches, not independent new launches. The readout still requires a stable sample interval and a prior on approximate timing. Arbitrary offsets, drift and independent clocks remain untested.

## Reproduction

Run `sh round1093/compute/replay.sh` from the root for CPU scoring from the saved detector arrays, speed solves and direct trace checks. Then run the [optional ablation](ablate.py) in this folder with the same Python environment. `prepare.py` and `altprep.py` regenerate the material banks and bounds, and `build.py` extracts the worker-side functions from [sources.py](sources.py). The frozen copies of the banks retain the launch vectors for cross-platform replay. Primary hashes (`freeze.sha256`) and follow-up hashes (`alt.sha256`) cover the protocols, arrays, workers and integration code.

The original computation used [xor.cu](xor.cu) in FP64. Independent runs produce arrays ordered by ID within group, setting, sign pair (--, −+, +−, ++), detector channel (neutral, launch polarization), and sample time 0 to 36 in steps of .5. [Worker](worker.py) reads the common input bank. [Follow-up worker](altworker.py) uses alt.npz staged as media.npz, and its output is stored separately in alt/. The dispatch and shell scripts document the original allocation. No network or GPU access is needed to score the traces or check selected simulations. Main measurements were taken on 6 GPUs, then one for the separate follow-up.
