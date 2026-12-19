# Stable slow-pulse agreement under time refinement

At dt .0625 → .04, the corrected active RMS errors in microtime change from 27.04 → 22.61 for W, 25.24 → 21.40 for M, 28.69 → 22.76 for P and 52.69 → 49.41 for .414. The RMS change of the curves is respectively 6.91, 6.15, 8.62 and 7.61. W/M/P RMS span changes from 25.57 to 25.38. All planned sensitivity checks pass. Including .414 gives 55.72 → 55.57 active and 108.52 → 107.78 late. The late .414 bias remains +91.61 and −91.33.

The R1054 pairwise diagnostic gives 37.106 → 36.989 using the fixed coefficient. A shared shift cancels in pairwise agreement, so compare individual curves as well. The R1052 step test (`../../round1052/adiabatic/step.txt`) explains much of their change from leapfrog carrier dispersion. Two steps leave spatial errors and deviations from the nominal incident-age law unresolved.

[Protocol](protocol.md), check.py results (`results.log`), pair.py results (`pair.log`). Regenerate with simulate.py on l, m, p and 414 then run check.py and pair.py. The inherited score.py targets both R1047 widths and is unused.
