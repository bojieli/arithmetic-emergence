# R540 · Charged wave forecasts for two unseen separations

The same outer B field model predicts the negative mean timing shift of the compact A receiver at D260 and its near cancellation at D300. Suppressing the initial B k1 exterior makes both shifts positive. The neutral-only prediction misses the sign at D260. The larger interaction region improves the five-shift pattern. The remaining absolute error at D260 is larger than the very small measured numerical uncertainty in the incoming estimator.

## Forward calculation

Use R529/tide's cubic projection at h2 dt=.05, time 0…1100. The left and right B clocks begin at ±D with identical reversed internal rotation and equal counter translation j. B charge .908592572, A charge 1.452589931. A is at rest by reflection symmetry, with launch scale 1−2Q_B/D. For each outer B, evolve a full 25-component scalar profile at scale 1−(Q_A+Q_B/2)/D in the prescribed neutral point field of the other two bodies. A supplies a Coulomb field. The opposite B travels at distance D+d(t) from the initial B origin with d''=−(Q_A+Q_B/4)/d², d(0)=D, d'(0)=0. Project the retarded scalar wave from that trajectory using the R523/tide integral. Keep all spatial Legendre modes through ℓ=8. Extract the emitted component Y by subtracting the prescribed background. Compute its source force F(X_B) from the actual simulated X_B including that background. The tapered variant removes k=±1 from both Cauchy arrays with a sin² ramp from 100 to 160. No post-launch taper is applied at B.

At A, transform Y and the projected force F to 24 polar angles at every radius, including both companions. Apply reflection and translation in the five-state internal counter to each. Advance the residual Y_A using the acceleration

    ΔY_A − F(1+Y_A+ΣY) + Σ F(X_B).

This algebraically separates the total nonlinear force from that already included in the emitted fields. The solution is approximated by the five even harmonics ℓ=0,2,4,6,8 with 17 angular nodes for exact projection of the truncated cubic polynomial. The separate B evolution approximates the incoming charged and neutral fields. Changes in A do not feed back to the outer cores beyond prescribed forcing. The matching rule blends these fields into neutral forcing outside A's patch. Within r≤102 use the entire projected fields. Multiply their difference from the neutral model by exp(−((r−102)/10)²) for 102<r≤118 and by zero outside. Apply the same weight to the compensating force, whose neutral reference is zero. Retain the measured-in-model shell contribution from the source fields and the response, with no external adjustment.

The independent neutral reference uses R511/tide's retarded central drift continued as a regular free wave. For ℓ≥2 use instantaneous Coulomb harmonics. Normalize phase shifts by the isolated clock slope. Apply the matched uniform comparison and incoming derivative on R80,88,96. Compare the complex k2 carrier angular ratio W₂/W₀, with subscripts denoting Legendre degree. Time interpolation of emitted fields uses cubic samples at integer times. Both the 25-component fields and forces are stored temporarily in single precision between projections. Evolution uses double precision.

## Frozen predictions and comparisons

All five individual timing and complex angular predictions for both treatments and both distances were generated before receiving either measurement. The independent solver, archive hashes, score definitions and analysis are in ../compact. Entry values here use R88 and t900–1100. SD is population SD across shifts. Timing is in ppm.

| D | B exterior | neutral | charged prediction ± SD | measured ± SD | centered RMS error | shape error |
|---|---|---:|---:|---:|---:|---:|
| 260 | full | +.394 | −.65046 ± .26354 | −.76071 ± .28740 | .02502 | .690% |
| 260 | tapered | +.394 | +.35750 ± .02159 | +.35204 ± .02202 | .00147 | .688% |
| 300 | full | +.186 | −.02773 ± .10381 | −.04540 ± .11110 | .00830 | 1.085% |
| 300 | tapered | +.186 | +.19066 ± .00259 | +.18799 ± .00320 | .00070 | 1.085% |

Shape error uses predicted RMS at r20,40 over t400…1080. The shift harmonic 2 error relative to measured RMS is .338%, .344%, 1.384%, 1.385% respectively. Neutral-only total shape error is already 1.126% at D300 full and .993% tapered. Thus aggregate performance at large separation alone does not establish a charged contribution. Its fixed shift pattern and signed timing test provide the discrimination. All primary gates in ../compact/protocol.md passed. The D300 small mean is comparable to changes with shell radius. A precise zero crossing is not established.

## Overlap sensitivity

After D260 became available, extend the interaction support to r198, retaining the same Gaussian width with onset at 140 or 180. Repeat the D300 full calculation with these two choices before receiving its outcomes. The D300 secondary arrays were separately hashed in ../far/wide.sha256. At D260 the predicted mean ± SD changes from −.65046 ± .26354 to −.73957 ± .28543 at 140, then −.72576 ± .28527 at 180. Centered error falls to .00230 and .00439 ppm. At D300 the corresponding forecasts are −.04088 ± .11140 and −.04033 ± .11118, with centered errors .00048 and .00044 ppm. This shows substantial recoverable error from discarding charged interactions beyond r102 and a residual sensitivity even at 180. It does not prove convergence for an isolated source, other orientations, or arbitrary incoming states.

## Replay

Here and in ../far run bash run.sh then ../../round408/clocks/.venv/bin/python neutral.py. For the secondary forecasts run bash widerun.sh in each directory. These scripts write large scratch arrays (.npy) which may be removed after creating the .npz archives. Preserve archived predictions when checking original hashes, since rebuilt containers can have different metadata. Each full_102_j.npz or taper_102_j.npz contains net at R80,88,96, s with shape [time,radius index,even angular index], z the central phase, and sh the shell term. Angular radii are 20,40,60. The same convention applies to wide_140_j.npz and wide_180_j.npz. j=3,4 correspond to −2,−1.
