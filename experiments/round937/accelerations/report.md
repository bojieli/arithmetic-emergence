# R937 | Mutually accelerated scalar point clocks

**The model accounts for most of the late D200 and D240 discrepancy left by the single-acceleration calculation.** At D300 it slightly worsens the result. These three W-source histories were known before model development. This is a conditional model of motion. Neither its small late error nor agreement of the leading shifts demonstrates a universal clock law.

## Rates

The target is R902 one-way full M−W minus measured M−W at the moving R36 detector. All rates are in ppm. R931's linear and retarded columns are computed from isolated trajectories. The coupled column uses isolated scalar waveforms, without measured positions, fitted constants or time offsets.

| D | 900–1072 measured | R931 linear | R931 retarded | coupled | remaining |
|---|---:|---:|---:|---:|---:|
| 200 | 37.906 | 32.810 | 35.704 | 37.480 | +.426 |
| 240 | 15.807 | 14.478 | 15.159 | 15.544 | +.263 |
| 300 | 4.755 | 4.921 | 5.024 | 5.081 | −.325 |

R911's independently propagated linear dipole leaves +5.225, +1.387, −.207. The point model is an alternative estimate of the same mechanism. It cannot be added to that dipole prediction.

In the +40 to +160 post-return window the respective observations are 12.668, 7.071, 3.561, while the coupled estimates are 11.853, 7.502 and 4.360. The absolute errors increase relative to R931's retarded estimate at both larger distances. Window comparisons (`evaluate.txt`).

## Point model

Coordinates have wave speed one. The initial distance is d=D/.712768189823743. Positive displacements xᵢ of each body point inward, from its launch location toward its partner. The nominal scalar charge history qⱼ(u)=−d bⱼ(u+d,d) uses the isolated R931 waveform of the other body. Each profile is read as an outgoing pulse including a precursor at negative u. Before time zero the extrapolated trajectory is stationary. This is an assumption about how a spatially extended launch is represented by a point.

For an observation at body i and time t define

    s=t−d+xᵢ(t)+xⱼ(s),   ρ=t−s,   w=xⱼ′(s),
    K=qⱼ(s)√[(1+w)/(1−w)],    b=−K/ρ.

This is the retarded massless scalar potential of an assumed proper-time source, with a prescribed lab-time charge profile. Its derivatives in the inward spatial coordinate and at fixed position are

    K′=√[(1+w)/(1−w)] [qⱼ′(s)+qⱼ(s)xⱼ″(s)/(1−w²)],
    bₓ=−(K′+K/ρ)/(ρ(1−w)),   bₜ=−(K′+wK/ρ)/(ρ(1−w)).

Differentiating the point action with integrand −(1+b)√(1−v²) gives

    xᵢ″=−(1−v²)(bₓ+v bₜ)/(1+b),   v=xᵢ′.

Both bodies start at rest. Iterate trajectories eight times with spline antiderivatives of the accelerations. Each retarded time uses five iterations and an explicit residual check. Convergence here is numerical for the recorded trajectories. The model omits self-force, internal clock changes, angular structure of the bodies and gravitation sourced by the intervening fields. It uses an imposed scalar propagation speed.

The excess age rate relative to a stationary source and stationary detector splits into three terms. With b₀=−qⱼ(t−d)/d and bₓ₀=−qⱼ(t−d+xᵢ)/(d−xᵢ), these are

    return = bₓ₀−b,     sampling = b₀−bₓ₀,
    velocity penalty = (1+b)(1−√(1−v²)).

Here bₓ₀ denotes a field value, distinct from the derivative above. Integrate each contribution and subtract WW from MW. At D200 the late contributions are 36.395, .175 and .910 ppm. At D240 they are 15.296, .036 and .212. At D300 they are 5.044, .003 and .033. Omitting the acceleration term in K′ reduces D200 from 37.480 to 37.165. Using the unmodified R931 trajectory prescription with the variable isolated profiles gives a D200 return of 35.703, versus R931's constant-charge 35.704.

## Checks and limits

* At D200 halving the integration spacing from .5 to .25 changes the late result by less than .00001 ppm. Near the last D200 samples retarded emission time can slightly exceed the tabulated charge support. Evaluation caps the profile argument there. Extracting all charges at radius 225 instead of d removes this issue and changes each late rate by less than .0001 ppm. These checks address the numerical model, not errors in its physical assumptions. Ablations (`score.txt`).
* At D200 the predicted M versus W difference in W-source displacement at t=720 is 1.587 in speed-one units versus 1.575 from the earlier R791 histories. The fitted source velocity difference over 560–720 is .004643 versus .004638. R902 does not track source position. Its zero entries on that channel are placeholders. The trajectory test (`trajectory.txt`) uses earlier source records up to 720 and marks unavailable samples as NaN.
* The model misses much of the measured receiver centroid difference. At D200 t=1072 the predicted M minus W displacement is .023 versus .152. Replacing the receiver trajectory alone in the proper-time integral with a filtered measured centroid changes the late D200 result to 34.23–36.27 ppm across smoothing windows of 31, 49 and 81. This sensitivity arises in a calculation using velocity squared. A centroid that includes internal motion need not be the trajectory of the mass center. The small residual of the original prediction does not independently identify that velocity contribution. Filtered-centroid diagnostic (`validation.txt`).
* The post windows share a retarded phase across distances, while the late absolute windows sample different phases. The D300 trajectory has less time for higher-order corrections. R935 shows that the choice of one-way reference also changes the inferred discrepancy at the ppm scale.

The ten additional transfer estimates (`transfer.txt`) were frozen (`freeze.sha256`) before consulting R920/R928 production records. The complete comparison (`evaluate.txt`) gives linear, retarded and coupled RMS errors of 1.644, 1.473 and 1.389 ppm in the post window. Over 900–1072 the errors rise from 4.243 through 5.188 to 5.792 ppm. Better post-return accuracy therefore does not guarantee better late predictions. See [R955](../../round955/cadence/report.md) for the one-way time-step check. Run `bash replay.sh` for updated scores, transfer comparison and hash verification.
