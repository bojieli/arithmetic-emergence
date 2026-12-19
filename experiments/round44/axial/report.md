# Do both phases on one moving packet converge to the same rate?

Refining the axial spacing and tick together reduced the measured discrepancies from the expected slowing to 0.0072% for the carrier and 0.0123% for its tag. The discrepancy **between** their normalized rates did not fall monotonically. On the finest grid its sign changed when the stationary calibration was evaluated over matching clock ages.

## One field, two phase measurements

Repeat the round 43 same-object calculation using a real field on transverse periods 20 and 20, a residue r modulo five and axial length 121. X advances x and Y advances y while adding x to r. Use each inverse as well. For integer refinement factor s, the axial spacing is $h=1/s$, the number of W sites is $121s$ and the time step is $0.2/s$. The centered second time difference equals

$$
\Delta_{XY}u + \Delta_{W,h} u -(1-0.1\log u^2)u .
$$

The transverse graph difference has unit edge weights. Axial second differences have weight $1/h^2$. The squared-amplitude floor is $10^{-100}$. All residues and both phases participate in the same update. The transverse microscopic rule stays fixed. The original rule is the case $s=1$.

Prepare continuum samples at zero and one time step earlier. Use matched stationary and moving launches with speeds 0 and 0.4, $a=0.1$, $B=2\pi/5$, $b=\sqrt{a^2+B^2/4}$, $F=\sqrt{1+2b+a}$, $\gamma=(1-v^2)^{-1/2}$, $W=\gamma(w-vt)$ and $T=\gamma(t-vw)$. At signed physical coordinates x, y, w the field is

$$
e^{-a(x^2+y^2+W^2)/2} f(T)+
0.01 e^{-[b(x^2+y^2)+aW^2]/2}\cos(Br+FT-Bxy/2),
$$

where $f''=(a\log f^2-1.3)f$ starts at one with zero derivative. This is a proposed launch. The superposition of the two terms need not solve the nonlinear continuum equation exactly.

Use the unwrapped circular centroid X of squared centered velocity, potential $(1.1-a\log u^2)u^2$ and squared differences split equally between endpoints with the same spatial weights. Sample every time unit. Define predicted elapsed time by accumulating $\sqrt{1-(X_{j+1}-X_j)^2}$, with unit continuum speed, and denote its ratio to the 120-unit observation time by P.

At $x=y=0$ interpolate along W with four neighboring values at X. For the carrier take the argument of the residue mean of $u-i\dot u/\sqrt{1.3}$. For the tag take the argument of $\sum_r u_r e^{-iBr}$. Unwrap and fit each phase linearly in laboratory time. Divide moving slopes by the corresponding stationary slopes at the same grid spacing to get C and D. The two absolute comparisons are $C/P-1$ and $D/P-1$. The differential comparison $D/C-1$ cancels P.

## Full-window results

| Refinement | Speed | P | Carrier C | Tag D | Carrier error | Tag error | Differential |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.372982 | 0.927828 | 0.924954 | 0.924155 | −0.3097% | −0.3958% | −0.08635% |
| 2 | 0.393743 | 0.919221 | 0.918431 | 0.918387 | −0.0859% | −0.0907% | −0.00480% |
| 3 | 0.397339 | 0.917672 | 0.917369 | 0.917334 | −0.0330% | −0.0367% | −0.00372% |
| 4 | 0.398586 | 0.917131 | 0.916971 | 0.916869 | −0.0175% | −0.0286% | −0.01113% |
| 6 | 0.399468 | 0.916747 | 0.916681 | 0.916634 | −0.0072% | −0.0123% | −0.00505% |

Subtract the residue mean from both field and centered velocity to measure the tag's squared norm. Across all moving runs at least 96.08% of this norm stayed inside radius five of the energy center. The maximum separation of the tag and energy centroids rose from 0.262 to 0.368. Thus refinement improves the rate comparison without driving the spatial gap to zero. At the finest spacing the energy diagnostic varied by at most 0.0070% relative to its initial value. This is an approximate tracking quantity.

## Changing the calibration interval

For the finest run, comparing slopes over laboratory times 60–120 only gives a differential of −0.01957%. Following the tag centroid over the full interval gives −0.00986%. There is observable sensitivity to the time window and point of observation.

An alternative compares the moving phase to the measured rest phase at each predicted elapsed time. Cubically interpolate the unwrapped stationary phase, fit that predicted history over the same laboratory sample times, and divide the moving slope by this prediction. On the finest grid this gives −0.01145% and −0.00866% for carrier and tag, with differential **+0.00278%**. The largest pointwise phase differences are 0.060 and 0.100 radians. In the original coarse run the corresponding differential was −0.08512%. The equal-age comparison depends on the predicted time map. It quantifies sensitivity to calibration and phase modulation.

The results support approximate common slowing in a deliberately boosted preparation. Neither exact agreement nor a nonzero limiting difference is resolved. The axial continuum equation already has boost symmetry in the W direction. This experiment changes microscopic axial weights and does not derive that symmetry from the arithmetic twist.

Run `python3 run.py` with C++17. The script adapts the round 43 solver. Configuration entries give transverse period, launch speed, steps per time unit, tag amplitude, launch frequency multiplier, carrier flag and axial refinement. All ten runs use the same physical duration and length. The JSON retains ten-unit snapshots, rate fits, alternate tracking and equal-age tests.
