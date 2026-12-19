# Reproducing the packet experiment

Use Python 3 and a C++17 compiler for all local analyses. Starting in this directory with the archived records, run

    python3 check.py
    python3 identity.py
    python3 spectral.py
    python3 compare.py
    python3 run.py

The small real-field check compiles check.cpp into a temporary directory and integrates the full unreduced five-counter deviation law. The spectral calculation separately compiles spectral.cpp and generates .spec records. Root bisection and the spectral projector are independent of the CUDA time stepping. The launch uses the same cell and phase convention for the three calculations.

For new GPU records use a fresh directory with the source, launch references, prior.json, protocol files and manifests. Exclude .txt and .part outputs. The scripts require an explicitly reserved CUDA device at index 3 on SSH alias cloudml with /usr/local/cuda/bin/nvcc. The largest case needs about 75 GiB free. Only that index is selected via CUDA_VISIBLE_DEVICES=3, and a temporary directory is used remotely. The code checks available memory before running a batch. The launcher skips completed files.

    python3 gpu.py 0 1 2 3 4
    python3 -c 'from volume import large, batch; batch(large())'

The second command omits the original calendar cutoff in volume.py, which applied to the original reservation. Each case is independent. Subset the dictionary by case name for a partial replay. The primary GPU setup used double precision and native architecture without fast math. Launch stage 0 is the code check. Stages 1, 2 and 5 are amplitude .2 at transverse lengths 320, 500 and 800, with the axial lattice twice as long. Stage 3 raises amplitude to .6 at 320. Stage 4 reverses the coupling sign at amplitude .2 and 320. The last digit in each case name is γ in units of .001. The word upper or low denotes the carrier branch. X and W denote the launch axes. The numerical coordinate order is (axial, other of X/W, Y). When exchanging X and W, the twist still uses the physical X coordinate and the physical Y step.

## File layout

Each case JSON gives its launch and mesh. The corresponding .txt contains axial profile rows P at scheduled times and diagnostic rows D every eight updates plus ticks 1,2 and end. A STOP row, if present, gives the first update violating the affine guard. The device checks the guard at each site and tick and the host stops at the next diagnostic, rejecting observations at and after the crossing. Only the leading completed portion can be used.

After the letter D, zero-based fields are

| Index | Meaning |
|---|---|
| 0–2 | Tick, wrapped center in physical units, absolute first circular moment of intensity |
| 3–7 | Outer cylinder action and intensity, centered axial second moment, inner cylinder intensity and action |
| 8–11 | Total intensity, transverse second moment, total action, action with transverse cutoff alone |
| 12–14 | Sum of μ, sum of μ², intensity with transverse cutoff |
| 15–17 | Transverse first moments and sum of squared intensity |
| 18–23 | Real and imaginary fifth-step action components, axial then both transverse directions |
| 24–27 | Intensity and action with inner transverse cutoff, two transverse second moments |
| 28–29 | Maximum of |μ|+|ψ| and maximum of |μ| |

Here intensity is |ψ|² and columns containing sums are unnormalized. All distances use the shortest periodic displacement. P rows store tick, axial cell, transverse sums of intensity, its transverse second moment, action, action with transverse cutoff, μ, μ² and intensity with transverse cutoff. The normed response uses sums over the entire periodic volume including radiation. The outer moving cylinder has radius and half-length 19. The inner has radius and half-length 9.5. The transverse center remains the launch axis, and the axial center follows the first circular moment. A width ratio divides the RMS by its launch value. Unwrapping is performed before computing any velocity.

## Follow-up runs

The amplitude follow-up uses the m=500 launch at amplitude .6. To run it independently of the original reservation deadline, use

    python3 -c 'from amplitude import extended, batch; batch(extended())'

Use python3 figure.py to regenerate packet.svg. The images and echo subfolders are separate studies with their own replay notes and records. Each time series is a deterministic single launch on one torus. Missing runs are listed explicitly in results.json. Rendered values are rounded from the full records.
