# R1095 | Does successful information processing favor a common wave speed?

**These tests found no such requirement for local inference.** The supplied estimator recovered the middle frame, graph and force family in every medium, including all eight with a long-wave speed gap above 10%. Adding a demanding XOR criterion left no survivors at the original detector noise. With half the noise, the two tasks succeeded together at both small and large gaps.

![Every medium passed local inference. Thirteen of 32 also met the XOR threshold at half the original detector noise.](../../manuscripts/visuals/overview/observer.png)

## What exactly did we select?

The [protocol](protocol.md) and [hash](freeze.sha256) preceded inspection of the four score tables. A medium receives weight if specified external tests work. This lets us ask whether conditioning on measured abilities changes the distribution of a **different** property. We never simulate a self-sustaining observer. The frequencies describe the constructed sample under stated weights. There is no probability measure over universes here.

Only [R1093](../../round1093/compute/protocol.md) and [R1094](../../round1094/observer/protocol.md) use the same environments. Their medium files are identical byte for byte. The join (`joined.csv`) verifies IDs and family names, and uses the native quartic law with 125 fields on a periodic line of length 80, spacing .02 and time step .01. Both codes use the same right and left link divergence and internal graph. XOR shifts the medium relative to the detector across trials. Local inference samples a fixed offset for each medium. The initial disturbances, instruments and time windows differ.

- **Local inference O** uses three shuffled frames of all channels at three adjacent sites in repeated disturbances. Identify the middle frame in at least 95% of 64 held-out trials, infer at least 95% of the 125 exact four-neighbor sets and identify the force family correctly. The estimator has 256 training trials, a known stencil, vacuum and calibration, and bounded reading noise of ±10⁻⁷. O excludes speed estimation. Also requiring accurate recovery of local right-link speeds leaves every pass unchanged.
- **XOR X** asks whether two incident packets have opposite signs. A separately fitted affine detector looks only at the mean local displacement. Require at least 90% mean expected accuracy on 32 held-out launches after 24 training launches. Each launch includes all four sign combinations. Independent Gaussian reading noise has standard deviation .002. Fitting and evaluation average over noise analytically.
- **Speed gap** measures the largest absolute fractional difference of any long-wave branch speed from the neutral speed in the periodic medium. The category below 1% uses an upper bound ≤1%, and the split category uses a lower bound ≥5%. These are linear long-wave coefficients. A causal front, exact Lorentz symmetry and a universal limiting speed require different evidence.

## Results across the 32 primary media

All four families of primitive walks have eight members. Frequencies below weight each ID equally. The main outcome is the intersection X and O. Blank conditional means in selection.csv (`selection.csv`) mean an empty selected set.

| Selection | Passed | Gap ≤1% | Intermediate | Gap ≥5% |
|---|---:|---:|---:|---:|
| All media before selection | 32 | 8 | 16 | 8 |
| Local inference O | 32 | 8 | 16 | 8 |
| X and O at .002 | 0 | 0 | 0 | 0 |
| 80% XOR and O at .002 | 5 | 0 | 0 | 5 |
| 95% XOR and O at .002 | 0 | 0 | 0 | 0 |
| 90% XOR and O at .001 | 13 | 5 | 0 | 8 |
| 90% XOR and O at .0005 | 28 | 8 | 12 | 8 |

The last two rows are exploratory joins of R1093 noise controls. They preserve the 90% gate and refit the detector for each noise level. Double noise and a shared decoder at the original noise each yielded zero primary successes. With all 48 IDs included, the original joint test admits five spatially constant, label-dependent controls (42, 43, 45, 46, 47). These controls fall outside the 32 primary walks. The period-two follow-up below is scored separately.

### Why does family composition matter?

The mean speed gap before selection is bounded between 4.49% and 4.93%. For a change in normalized weights from w to v we bound the shift by summing the smaller or larger of (vᵢ−wᵢ) times the two gap endpoints for each medium. These intervals reflect the physical bounds, with no sampling or confidence interpretation. We also checked all shifts using the separate finite-cell calculation (`../../round1093/compute/exact.csv`).

- At the prespecified 80% cutoff, the five successes are cycles 33, 34, 35, 38 and 39. Conditioning increases mean dispersion by 5.92–6.36 percentage points overall. **Within cycles**, it decreases by 1.11 points. Four of the five successful cycles are in the lower-gap subgroup. Omitting cycles leaves no selected medium.
- At .001 noise and 90% accuracy, all eight cycles and balanced walks 8, 9, 10, 13, 14 pass both tasks. The mean gap increases by 2.58–3.07 points overall. Leaving out cycles reduces it by 1.36–2.30 points. Equalizing the weights of the two represented families before and after selection gives a change bounded by ±0.113 points, numerically zero using finite-cell values. Neither of the other two families has any successes. This comparison only covers the two represented families.
- Giving each family half the total prior weight in turn keeps the overall .001 shift positive. Its direction fails the leave-one-family-out check. Family membership fixes the speed category throughout the primary panel, so this design cannot identify a causal speed effect.

### How sensitive are these counts?

We performed two exploratory checks after seeing the primary outcomes.

1. Leave out one launch (`launch.csv`) across all media. For a training omission we refit on 23 launches, keeping all 32 test launches. For a test omission we retain the original fit. Across all 56 omissions the original joint count stays at zero. At half noise the count ranges from 8 to 15 for training omissions and 10 to 16 for test omissions. Balanced medium 9 and cycles 32, 33, 34, 35, 36, 38 and 39 pass throughout. The count of 13 depends on the finite test design. Examples from both speed regimes survive every single omission.
2. Limit access in R1094 (`../../round1094/observer/controls.csv`). Training on 32 local disturbances leaves six O successes among 32, including two balanced walks and three cycles that also pass XOR at half noise. Sampling at four times the interval leaves zero O successes among the 32, but all sixteen spatially constant controls pass. Observing only 32 channels or increasing the bounded noise to ±10⁻⁵ yields no O successes. These comparisons keep the original inference method and graph target, which can demand hidden neighbors.

## Can the same two tasks pass together at the original noise?

**Yes, in a separate exploratory family.** The [R1093 follow-up](../../round1093/compute/alternate.md) alternates a primitive step with its inverse. After learning the first eight XOR outcomes, I specified an [observer replication](alternate.md) for every one of these 32 media at the original noise levels. All 32 passed local inference, including the extra right-link speed criterion. Seven passed both tasks (`alternate_joint.csv`) with XOR accuracy ≥90% on both the 64 new launches and the original 32 test launches. Their IDs are 50, 55, 56, 57, 62, 67 and 74.

The observer uses each exact two-bond R1093 table with the same graph, time step, spatial grid, disturbance distribution and [decoder](../../round1094/observer/decode.py) as R1094. We generated 320 independent disturbances per medium. The [CPU solver](cone.cpp) starts on the 69 sites that can influence the three samples at step 33 through the nearest-neighbor stencil. It shrinks by one site at each end per step, retaining frames 31, 32 and 33. Independent [full-line replay](alternate.py) for the first trial of each medium differed by at most 1.18 × 10⁻¹⁴ in any observed displacement.

For an exploratory robustness check (`alternate_omit.csv`) we deleted each training scenario in turn and refitted the XOR detector. For each refit, we also removed the single most favorable test scenario in each panel. Both ID 55 and ID 67 stayed above threshold for both panels under all such deletions.

| ID | Long-wave gap | Fresh 64 | Worst reduced fresh | Original 32 | Worst reduced original |
|---|---:|---:|---:|---:|---:|
| 55 | 19.46% | 93.15% | 91.34% | 92.70% | 90.53% |
| 67 | 19.46% | 93.72% | 92.05% | 92.88% | 90.76% |

These are examples of coexistence with large speed gaps. Every medium in this extra family has a large gap, so this comparison cannot determine whether large gaps generally help. Each XOR detector is calibrated to one medium. An external experimenter supplies the tasks and interprets the responses. No individual physical device performs both tasks autonomously.

## Does local memory select three dimensions?

The [R1091 radial test](../../round1091/memory/report.md) supplies dimension and a unit wave speed. We weight five dimensions and four preparations equally. Passing requires both rotations to be writable and correctly readable at least 96 of 101 times each with no opposite calls over t=30,000–40,000. The score measures finite local recall under the supplied readout.

| Selection at radius 800 | d=1 | d=2 | d=3 | d=4 | d=5 | Share of d=3 |
|---|---:|---:|---:|---:|---:|---:|
| Before | 4 | 4 | 4 | 4 | 4 | 20.0% |
| Fixed signal floor | 3 | 4 | 4 | 3 | 0 | 28.6% |
| Sign only | 3 | 4 | 4 | 4 | 3 | 22.2% |

Lower, higher and relative floors give the same counts as the fixed floor. Removing one preparation at a time gives d=3 shares from 27.3% to 30%, always tied with d=2. The d=3 peak and matched RMS prescriptions coincide, so these are weights on design choices. Adding the equal-total-norm prescription gives d=3 alone within that prescription, but d=4 and 5 fail the initial write. The combined d=3 share becomes 5/15. Restricting to writable settings and giving each prescription equal weight changes it to 36.2%.

**Boundary and grid sensitivity limits the nominal percentages.** For peak, narrow and matched RMS, widening the radius to 3200 changes the counts from (2,3,3,2,0) to (0,3,3,2,0). At radius 3200 with spacing .5 and time step .05 the refined tests cover d=2…5. Two and three dimensions both pass all three preparations, four passes matched RMS alone, five passes none. The additional d=1 large-domain peak run also fails. The useful conclusion is repeated local storage in at least two supplied dimensions. No tested filter uniquely requires d=3 across the numerical controls.

## Can localization predict accurate timing?

The [R1092 comparison](../../round1092/persistence/protocol.md) supplies a common unit propagation speed. Its 12 non-boost preparations (`clock_inputs.csv`) combine three profiles with four launch variants. A localized pair keeps at least 80% of its initial radius-36 energy inside that moving aperture at every sampled time from 200 to 900 in both runs. Timing requires a usable phase track and a ratio of moving to rest slopes within the stated absolute tolerance of √(1−v²), with velocity estimated from the moving peak. Localization uses an independent energy center.

| Timing tolerance | All pairs | Localized | Unlocalized | Mean within-profile increase |
|---|---:|---:|---:|---:|
| 500 ppm | 9/12 | 8/9 | 1/3 | 13.9 percentage points |
| 100 ppm | 4/12 | 4/9 | 0/3 | 11.1 percentage points |

At 500 ppm omitting one profile at a time (`clock.csv`) preserves increases of 8.3–20.8 points. At 100 ppm they range from 4.2 to 16.7 points. All three analytic boost controls pass both thresholds and localization separately.

There are counterexamples in both directions at the main tolerance. The weak profile in low-amplitude case C passes timing at +337 ppm while the minimum local energy fraction is only 7%. The pure profile in enhanced-amplitude case D keeps at least 96% but misses timing at +734 ppm. These are primary-grid results for the specified whole-window peak estimator. A different measure of accumulated phase versus integrated age gives +89 ppm for that D pair. The estimator matters.

All localization failures come from case C. Two of its three clocks fail the minimum amplitude requirement. **Among usable clocks**, 9/10 meet the 500 ppm criterion, versus 8/9 after requiring localization. Thus the favorable shift in the full sample depends on counting unusable signals as failed clocks. Changing initial amplitude can simultaneously affect local energy and whether the phase can be read. These observations cannot establish that confinement itself improves time dilation.

## Reproduction

Run `./replay.sh` here with Python 3. The script checks the frozen plan, tests interval weighting against all corners of a toy problem and rebuilds the data join (`joined.csv`), weighted contrasts (`selection.csv`), memory comparisons (`dimensions.csv`), the timing comparison, input digests (`inputs.sha256`) and log (`scores.log`). The matched rows normalize each represented family separately and have no single selection rate. Run `./launch.sh` separately with the project NumPy and SciPy environment and raw R1093 traces to reproduce launch sensitivities (`launch.log`). Run `./alternate.sh` to regenerate the separate follow-up, including CPU trajectories and [simultaneous launch omissions](alternate_omit.py), with a C++17 compiler and the same Python environment. The [figure script](../../manuscripts/visuals/overview/observer.py) reads the join directly.

These panels do not supply a joint sample of memory, clocks, XOR and inference in one world. Multiplying their success rates would require an additional model connecting them.
