# R1150 | Joint spatial and temporal refinement at v=.5

Reproduce R1147 on cloudml2 devices 1 and 2 in /dev/shm after idle, device memory, host memory and disk checks. Use identical solver, width W=70, mode k=2, .5 axial and matching rest, undamped R4800 z=±7000 at h=.5 through T=8000. Change dt from .05 to .025.

Use R1140 inverse nominal q₂ criterion at ≥1000 nominal proper duration over every integer endpoint pair during t=2000…8000. Require both phases to advance, usable amplitude ≥5% launch on the scored segment, both E100 median fractions >.5 and ≥20/21 successful late chirality reads, maximum absolute error ≤500 ppm for a joint pass. Report ≥3000 duration, full endpoint and fitted same-lab and matched-age slopes separately.

On the full 2×2 design with R1132, R1140, R1147 and R1150, report sup and RMS changes of signed errors for the aligned endpoints. For the mixed term take the fine-minus-coarse temporal change at h=.5 minus that at h=1 for each pair. Report both the maximum of the pointwise difference and the difference of the maxima. The rest reference at h=1 uses a different z wall, so compare the h=.5 dt=.05 R1138 rest when available. No claim of continuum convergence or order from two mesh sizes. Prediction before inspecting R1147 and final R1140 .5 results is that the original h=1 dt=.05 timing failure persists after joint refinement.
