# R200 quiet release

Start with [report.md](report.md). The original sensitivity study, subsequent physical constraint and fresh validation have separate plans in protocol.md, sparse.md and validation.md. The accompanying checksums document the stored files. They do not authenticate timing or prove external blinding.

## Reproduce

The archive is standalone. Use Python 3.11 or later with the standard library, a C++17 compiler named c++, shasum and a POSIX shell. Run from the extracted quiet directory. All trajectory and fit calculations run serially.

- `sh replay.sh` regenerates templates and perturbations, refits both archived and fresh observations, scores against the keys and checks the hashes. This is the tested standalone replay path.
- `sh replay.sh --fresh` additionally regenerates the second nonlinear dataset. The archived R199 trajectories remain fixed.
- `sh replay.sh --score-only` is available after a replay has generated the binary intermediates. It repeats scoring and the independent timing derivative calculation.

The release excludes intermediate binary arrays. Binary calculations and hashes refer to the original macOS arm64, system C++ toolchain and Python runtime. Compiler and standard library changes can affect rounding and gzip byte hashes. Inspect the numerical summaries on mismatch. The driver rewrites local output files, so run in a disposable extracted copy if comparing to the supplied outputs.

## Data

The gzip files contain one JSON array per line. inputs.gz and key.gz are the archived R199 records, fresh.gz and freshkey.gz are the independent validation draws. Every observations line stores 61 times in chronological order, each containing five transverse means at axial coordinates −2 through +2 in lattice units. Only the first 265 scalars enter any fit. The corresponding key contains the discrete start index, simulation arguments, and peak displacement. Receiver processing occurs before scoring against keys. predictions.json is the earlier R199 decoder output used as a comparator.

The geometry mask uses bit positions 0…4 for axial offsets −2…+2. Thus 31 uses all positions, 14 uses the central three, 12 uses 0 and +1, 17 uses the outer pair, 4 uses only 0 and 16 uses only +2. Noise condition 0 is clean. Conditions 1…6 add Gaussian scalar noise with σ=10⁻¹¹…10⁻⁶ respectively. Conditions 7…10 have uniform jitter half widths .0001,.001,.01,.05 and 11…13 use deterministic positive shifts .001,.01,.05. Timing units are physical model time. These timing tests concern only the archived study.

- summary.txt and results.json contain the archived full fit. After mask and condition, numeric columns are correct start, correct range, correct arithmetic, wrong arithmetic, all three correct, false positives on omissions and disabled controls, median absolute range error and median magnitude error. The Jacobian lines give 10th, 50th and 90th percentiles for tolerance-scaled noise, magnitude gradient inflation, directional derivative checks, and QR diagonal ratios. The QR ratios are diagnostics, not singular-value condition numbers.
- clock.log gives predicted versus empirical coherent timing slopes and local jitter scales. The scales for uniform jitter include the factor of one third in the variance and account for shared timing errors across sensors.
- sparse.txt and sparse.json cover the exploratory constraint. Columns after mask and condition count correct constrained range and correct identification of both waveform families. The next fields use comma groups of correct, wrong, abstaining, false omission and false disabled counts for full phase, constrained magnitude and constrained phase.
- validation.txt and validation.json report the independent draw. Columns following mask and condition count correct start, original range and constrained range. Each subsequent group counts correct, wrong, abstaining and all false controls. The five groups are original magnitude, full phase, constrained magnitude, constrained phase and guarded constrained phase.

## Implementation

bank.py uses the R199 weak-field source predict.cpp. audit.cpp implements the independent projection fit. clock.cpp and clockcheck.py apply its Jacobian to interpolated timing errors. sparse.cpp restricts to physical template families. generate.py uses apart.cpp and tile.inc for fresh nonlinear draws. validation.py builds and runs the frozen guarded variant without reading the fresh keys. Scoring files check their prediction commitments first. release.py assembles this archive from source and compressed observations.

