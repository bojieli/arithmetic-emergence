# R665. Prospective ranking of 16 rotating clouds

**The primary forecast ranks random66513 highest and random66514 lowest for retention at ten million.** The 16 launch files and predicted ordering (`prediction.csv`) were frozen before launch. Only complete terminal traces are scored. This page describes the forecast and checks. It does not report an observed R665 outcome.

The [protocol](protocol.md) asks whether lower effective quartic energy predicts a larger late-to-early ratio of E100 among random rotating orientations. R654 and R658 found that a specially selected internal wave survived better than several random waves. This panel instead compares randomly drawn directions with each other.

## Preparation

Use sixteen consecutive, unfiltered seeds 66501…66516. For each, normalize five complex Gaussian coefficients in the lowest k_z=2 family, use their real field and the imaginary part times vacuum frequency as velocity, and apply a W=70 Gaussian envelope. The R649 amplitude solver sets total energy to 14 before a common noise field. All 16 perturbations have the same actual values as the R654 selected run (seed 649, field amplitude 10⁻⁵, velocity amplitude 4×10⁻⁶). Verification subtracts each noiseless launch from its binary. This fixes a confound in R658, where the orientation and perturbation draws shared the same generator. The R654-compatible inputs use r(X−1), rP, h=1, R800. The planned radial orig solver uses 125 internal fields, dt=.05 and 500-unit reporting.

## Frozen scores

Prediction CSV (`prediction.csv`) SHA-256 is `bd290671923db42e3234bef34c72f4781b6b95fe798615a26b25075c54b11584`. Input checksums (`predictions.sha256`) include the protocol, initialization and verification programs and all 16 binaries. Scoring checksums (`score.sha256`) cover the primary and sensitivity analysis. Rank 1 predicts the greatest retention.

| Rank | Case | Effective quartic | Maximum overlap² | Bare quartic | Ensemble rank |
|---:|---|---:|---:|---:|---:|
| 1 | random66513 | 0.387785 | 0.8449 | 0.056420 | 1 |
| 2 | random66512 | 0.447997 | 0.6788 | 0.065950 | 2 |
| 3 | random66501 | 0.450585 | 0.6518 | 0.096922 | 4.5 |
| 4 | random66502 | 0.567983 | 0.7073 | 0.060800 | 4.5 |
| 5 | random66504 | 0.575129 | 0.6716 | 0.046432 | 3 |
| 6 | random66508 | 0.632946 | 0.6606 | 0.047772 | 6 |
| 7 | random66515 | 0.657555 | 0.6055 | 0.060847 | 9 |
| 8 | random66511 | 0.658906 | 0.7021 | 0.054031 | 8 |
| 9 | random66510 | 0.672941 | 0.5932 | 0.048277 | 7 |
| 10 | random66509 | 0.724093 | 0.6135 | 0.064049 | 11 |
| 11 | random66505 | 0.817912 | 0.5185 | 0.057687 | 10 |
| 12 | random66516 | 0.827618 | 0.5111 | 0.063324 | 13 |
| 13 | random66506 | 0.834643 | 0.4549 | 0.067916 | 16 |
| 14 | random66503 | 0.862890 | 0.4812 | 0.063796 | 14 |
| 15 | random66507 | 0.873799 | 0.5919 | 0.051366 | 12 |
| 16 | random66514 | 0.940200 | 0.4702 | 0.056769 | 15 |

Apply the [R482 reduction](../../round482/ybranch/report.md) with normalized fundamental a, massive static response and second harmonic response eliminated at zero radial momentum and vacuum frequency. In the notation there, b=|a|², g=a², D and B are the zero and fourth counter matrices, G=D+2μ, H=B/2+μ. The primary score is

    E₄ = [ bᵀ (D−G D⁺ G) b / 2 + g† (B/4−H(B−4μ)⁻¹H) g ] / 25.

Here μ is the squared mass and identity factors are implicit. Bare omits both induced responses. The static pseudoinverse excludes the uniform massless field. The lowest-order long-range binding is common to every orientation. The perturbative local quartic describes a possible energetic preference. It does not calculate the radiation rate or the late remnant. The nearest double-frequency denominator is small and sensitive to detuning.

The secondary scores measure maximum squared overlap with the 25 translations of the R482 minimum up to phase, projected quartic gradient norm, squared norm of the forcing Hg in the nearest double-frequency eigenspace per cell, bare quartic, and squared norm of the eliminated second harmonic per cell. Higher overlap and lower values of the others predict better retention. The ensemble uses average ranks of all six physical scores. In this sample the drive and second-harmonic ranks coincide. Each correlates .968 with the effective quartic rank. Bare correlates only .003 with effective. The gradient is almost zero both at the selected minimum and at the pure saddle, illustrating why it cannot by itself establish stability.

Verification checks the prepared field orientation and noise, directly evaluates the bare quartic, compares analytic gradients to finite differences, tests graph translations, recovers R482's selected and uniform effective energies .0993390 and .4450374, and reproduces R658 seed 658's retention .79024907. The selected quartic lies below every random launch in this panel. The experiment cannot characterize retention close to that minimum without further targeted launches.

## Scoring

Run `python3 score.py` and `python3 sensitivity.py` with NumPy and SciPy in this directory after receiving all 16 full traces. The scorer verifies every manifest entry in predictions.sha256 and requires 20001 chronological records per trace. All energies include 4π. The primary endpoint is E100 averaged over (9900000,10000000] divided by median E100 over [30000,40000]. The primary test is a positive Spearman correlation of predicted and measured ranks with one-sided permutation p<.05 based on 100000 label permutations and an add-one adjustment. Report all secondary scores with Holm correction. A supplementary top-four contrast for the ensemble breaks its fourth-place tie by the already fixed primary order. No secondary test changes the primary verdict.

The [sensitivity checks](sensitivity.md) report late E100 and its share of total launch energy, compare early and late E50 and E150 to expose radial redistribution, change both averaging windows, assess leave-one-cloud-out stability and require three consecutive blocks below 90% to identify sustained loss. The first such block is labeled by its end time. The original 90% score instead uses the first single block below threshold. A case that never crosses is censored at ten million. These survival measures are finite-time and conditional on spherical symmetry, rotation, this noise field and resolution.
