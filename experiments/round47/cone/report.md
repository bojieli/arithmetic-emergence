# Infinite spatial reference using finite propagation

Only the five-state internal coordinate wraps. Both compact sources and all four detectors have Manhattan radius at most three from the origin. Since one update travels at most one edge, a path from a source at time zero to a detector by T must stay within radius

$$
R(t)=3+\min(t,T-t).
$$

On expansion, sites outside the region are zero by causality. On contraction, each predecessor needed for the next observation was inside the region one tick earlier. The two-slice local memory respects the same bound. The code only evaluates these sites. Reflection of x together with negation of the residue is an exact symmetry of the links and sources. The same holds for reflection of y with residue negation. This permits the quarter-plane implementation. The diagnostic uses all five residues at the four positive-axis detector sites. Floating point addition order can break reflection by roundoff.

The field starts with the same compact source and probe as in the duration study. At T=1440 the maximum radius is 723. Padded storage is 3,808,153,125 doubles per time slice. Compared with the unwrapped calculation, the width 640 periodic result has relative Euclidean error below $5\times10^{-14}$ on all seven trailing windows. The width 160 error reaches $9.32\times10^{-9}$ in the final window. The reference still assumes the discrete rule and the five-state internal coordinate.

Compile cone.cu with nvcc -O3 --fmad=false -arch=sm_90. Run with argument 1440 and save standard output as samples.txt. Run python3 run.py with the sibling duration folder in place. The batch verifier uses the actual archived GPU histories.
