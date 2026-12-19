# When can the boundaries change a measured interaction?

We evolved the full six-link real nonlinear rule in double precision on a GPU. Every site has five possible counter states. The smallest grid has 4,500 field values and the largest has 164,352,000. The bounds below concern spatial wrap, with the counter kept cyclic throughout.

## Protocol

On an m by m by n periodic base set the preceding slice to zero. The source is a unit disturbance at the origin, the probe has amplitude 0.1 at axial position −3, and both use residue zero. Simulate the source alone, the probe alone and both. Measure all five amplitudes at the origin and three sites displaced three steps along each positive axis. Subtract the two separate signals from the joint one to isolate nonlinear interaction. The empty field stays zero. The logarithm uses a squared-amplitude floor of $10^{-100}$.

Compare cumulative Euclidean waveform error relative to the norm of the largest-box interaction through tick T, pooling all four locations and five residues. At fixed spacing a signal travels at most one edge per tick. The closest possible periodic copy can affect a detector no earlier than $\min(m-3,n-6)$ ticks. Every input has compact support and the hidden shift is compatible with each horizontal period. Through tick 240 the largest grid is therefore equivalent at these detectors to an infinite spatial grid with the same counter. No continuum claim is implied.

## Findings

At tick 240 the cumulative error is 110.7% for 10 by 10 by 9, 61.3% for 20 by 20 by 21, and $6.31\times10^{-7}$ as a fraction for 40 by 40 by 41. From 80 by 80 by 81 onward the recorded histories match the largest grid exactly at working precision. Absence of measurable influence differs from a causal guarantee. Keeping W short at nine with both other axes at 160 gives 115.4% error. Keeping the transverse axes at ten while enlarging W to 161 gives 35.2%. Both directions matter. These are deviations in a difference waveform, not fractions of total energy.

## Reproduction

Two executions on the same CloudML GPU gave byte-identical records. Compile with nvcc -O3 --fmad=false -arch=sm_90 box.cu -o box and run ./box >samples.txt. The hardware was listed as NVIDIA M403 by nvidia-smi. Python3 run.py analyzes the saved records, checks all pre-return intervals and reruns 61 samples of all three small-grid simulations independently on CPU. Maximum absolute CPU disagreement was below $7\times10^{-16}$. The batch verifier replays analysis of the saved samples rather than requiring a GPU.
