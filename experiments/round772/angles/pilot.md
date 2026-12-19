# R772. Angular detector and local pilot

**The geometry has a useful negative control.** When spacing is so coarse that one material period exceeds the diameter of the detector sphere, axial and transverse threshold times differ by up to 76.2 time units. The same solver in a homogeneous medium gives a maximum range of 1.20 on this coarse grid. Halving the uniform mesh spacings reduces the range to .33.

[Prospective criteria](protocol.md) · CPU pilot (`pilot.log`) · Independent checks (`checks.log`)

## What is measured

Take R759's centered isolated weak W body with the initial neutral component removed and no scalar tail, periodic gradient correction, pin or companion. It is a prepared oscillating body. Only the neutral signal starts unseeded. The largest absolute means across the input profile after removal are 5.1e−17 for the displacement and 5.1e−19 for the velocity. All 21 probes begin exactly at vacuum. They passively sample the unfiltered cell mean and internal standard deviation of displacement. The detector sees a fixed location on a radial shell for polar cosine −1, −.8, −.6, 0, .6, .8 or 1. No average over directions or moving window is used.

The angular comparison extends [R762](../../round762/emission/protocol.md), which sampled only positive axial locations. The new radii are measured from one source centered on the same material phase as the earlier left source. The old axial detector and that source were displaced in the laboratory box. A matched-radius trace comparison checks this translation. The old locations and their translates differ by whole numbers of cells. The new box extends the radial margin of R759 to avoid a reflection during late transverse observations.

For H=−r mean(X−1)/(cQ), use the first three samples above .1 with linear interpolation back to the crossing. The timing threshold and the assumed launch mass scale are part of this diagnostic. The 10% time does not locate an exact front. The common transverse stiffness is imposed. Only the axial effective law and the resulting joint angular response are challenged.

| Coarse pilot | Angular range at 160 | At 200 | At 240 | Max delay error | Max RMS H difference vs transverse |
|---|---:|---:|---:|---:|---:|
| Uniform h=ΔR=4 | .887 | 1.049 | 1.205 | .195 | .00740 |
| Uniform h=ΔR=2 | .234 | .280 | .333 | .054 | .00191 |
| Tour h=ΔR=4 | 49.888 | 63.080 | 76.159 | 13.325 | .39592 |

All pilots use dt=.25 and T440. The tour period is 500 in the last row. At the proposed primary h=.04 it will be 5. This factor of 100 in axial resolution is why a coarse layered failure says little about the homogenized scaling limit. In the coarse layered case some directions never satisfy the 90% threshold, reported as NaN in the angular CSV. The finer homogeneous pilot reproduces reflection symmetry to 2.2e−14 in normalized H.

## Detector and numerical checks

[verify.py](verify.py) checks every grid location for the production layouts. Integer triples give all radii and cosines exactly to rounding. The CUDA branch was emulated sequentially on a CPU by substituting copies and a grid traversal in a temporary source. With synthetic initial values differing for every grid site and label, the emulated path and the CPU path agreed to printed zero across all five test frames. An independent direct sample of the 21 means and standard deviations agreed within 1.4e−17 initially. These checks address the memory ordering and detector coordinates. Actual CUDA compilation and accelerator behavior are outside this CPU pilot. The evolution kernel is byte-identical to R759.

The frozen program uses long array indexing in channel offsets. At h=.02, ΔR=1 each field has 4,002,281,500 doubles and the two arrays use 64,036,504,000 bytes. This requires 64-bit addressing. The per-channel spatial index used by the detector remains below 33 million. The h=.04 primary cases require 32.03 or 16.17 GB. The output is 296,040 bytes per trajectory at h=.04 or .02, and 148,200 bytes at h=.08. An int32 header stores nr, nz, T, steps per unit, sample stride in steps and number of probes. Float64 values follow in [time, radius, angle, mean or standard deviation] order. The output includes t=0.

## Reproduction

From this directory compile with `clang++ -std=c++17 -x c++ -DCPU -O3 -mcpu=native move.cu -o move` and use `export PYTHON=../../round408/clocks/.venv/bin/python3`. Run `bash run.sh uniform 4 .25 4 440`, `bash run.sh uniform 2 .25 2 440` and `bash run.sh tour 4 .25 4 440` if the corresponding files are absent. Run `$PYTHON verify.py` and `$PYTHON -c "from score import *; assess('uniform','2','2')"` with the desired law and spacings.

Production uses one invocation per host of `sh send.sh HOST GPU LAW H DR ...`. Primary cases are tour .04 2, tour .04 1 and linear .04 2. Add uniform .04 2, uniform .04 1 and mesh controls. Each worker checks a T2 run before T440. With `sh fetch.sh HOST ...` retrieve completed outputs and run `$PYTHON score.py`. The frozen hashes (`frozen.sha256`) cover the source, criteria, drivers and scorer.
