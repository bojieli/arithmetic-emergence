# A moving localized pattern can briefly give the wrong sign

The radius-four writer passed every check at +96, +108 and +120 in round 56. Repeating those trajectories at one-unit readout intervals revealed **11 wrong-sign readings between the three late checks**, all in diagonal motion. The sign-dependent field remained concentrated near the carrier throughout the late window. The change in sampling explains the difference. Earlier sampled observables agree to within 9 × 10⁻¹⁶.

## What we read

At time 60 of the moving carrier, an external apparatus adds a signed first harmonic from a positive pilot field inside radius four. Both the current and preceding states are changed. Three directions and three preparation variants give nine cases. Each has two input signs with the carrier and the same two signs on an empty background. Case 0 has no phase shift. Case 1 uses π/3. Case 2 also displaces the write profile one physical unit in Y. See ../../round56/write/report.md for the exact setup.

At the moving center measure the complex first residue harmonic D in a five-site cell. The reference P is the corresponding positive pilot measurement rotated by the programmed phase. Decode using the sign of Re(D/P). For scoring, let Z = 2sD/P with the true sign s. A paired time is wrong if either sign scores Re Z ≤ 0. A weak paired time has either score ≤ .25 or pilot amplitude below .0004. Weak times include wrong ones. The physical test independently tracks the concentration of differences between opposite inputs inside a radius-five ball, compared with the blank and spatial controls. It requires disjoint apertures and separation from the initial write region.

| Window | Paired observations | Wrong | Weak | Physical passes / eligible | Joint passes / eligible |
|---|---:|---:|---:|---:|---:|
| +0 through +120 | 1089 | 16 | 124 | 690 / 813 | 631 / 813 |
| +96 through +120 | 225 | 11 | 34 | 225 / 225 | 191 / 225 |

The stronger joint test also requires more than twice the absolute local contrast of the blank. This added comparison caused no additional physical failures here. The time samples are repeated observations of the same initial bits.

## Timing of the failures

In W and X the two unshifted variants each gave a wrong sign at +53. The displaced W variant never gave a wrong sign and the displaced X variant was wrong at +53. For the diagonal cases, both unshifted variants gave wrong signs at +97, +100, +103 and +106. The displaced variant was wrong at +97, +100 and +103. The unshifted cases also failed the physical criterion from +57 to +70 inclusive, and the displaced ones from +58 to +70.

Across both sign streams and all nine conditions there were 64 sampled sign changes. The longest wrong-sign run was one sampled time, the longest weak run six and the longest joint failure 15. An interval of consecutive sampled failures can include unobserved reversals between samples. The numerical integration step was .2. A unit readout interval cannot bound missed rotations.

The magnitude of the time average of Z/|Z| measures relative phase coherence. Taking the less favorable sign per case, it ranged from .841 to .892 with the carrier and .017 to .035 without it over the full records. The blank had 531 wrong paired readings and 1006 weak ones. High mean coherence can coexist with temporary decoding failures. It does not establish an independent clock.

## Reproduction

The original prospective comparison is in protocol.md. The raw data follow the same columns as ../../round56/write/report.md at integer read times. The low-level replay retains the original integration step. All per-sign counts, error intervals and phase diagnostics are stored in results.json with pair summaries in summary.md.

    shasum -a 256 -c protocol.sha256
    python3 analyze.py
    python3 summary.py

For new double-precision GPU histories run python3 launch.py first using the authorized cloudml GPU 0 with CUDA 13.1.
