# R935 | Late discrepancy with a nonlinear radial background

**The nonlinear scalar corrections tested here do not explain the late D200 discrepancy.** At D200 they change the 900–1072 residual from +5.225 to +5.240 ppm. The improved D300 agreement is smaller than the effect of the one-way charged-channel convention. The [R937 point motion test](../../round937/accelerations/report.md) examines another possible explanation separately.

## Calculation and sign

Use R902 one-way all-channel M−W minus measured M−W, then subtract the return calculated in R911. Call this discrepancy E. For a clock trajectory let A denote M−W. A positive modeled correction reduces E. In each case compute the complete central k2 phase, invert the isolated reference at that phase, and report changes at equal lab time. No fit, phase alignment, or time shift was applied. Use the R902 records through 1072. Anchored RMS subtracts the discrepancy at the start of the given window. These are retrospective checks.

1. Direct correction is the linear scalar one-way A minus the nonlinear direct-only scalar A. This keeps R902's linear charged contribution.
2. Monopole correction is the direct-only A minus the nonlinear scalar return A. The W source sees the spherical mean of the isolated receiver scalar. The receiver sees the direct scalar plus the translated mean scattered by the W source, as in R929, without a mask or cutoff.
3. Dipole correction is the nonlinear monopole-only A minus the nonlinear monopole-plus-dipole A, less the original R911 contribution. Propagate the dipole on the finite monopole background of the W source. The receiver remains radial and responds nonlinearly to the total translated scalar. The original isolated receiver still drives the source. The model includes only one return.
4. As a sensitivity test, propagate a closed Galerkin model with angular degrees zero and one at the source. Let X+μrP be the full field including the incident signal and vacuum, μ the polar cosine. For F=½X M[X²], the extra monopole force is r²(X M[P²]+2P M[XP])/6. The extra dipole force divided by r beyond DF(X)P is 3r²P M[P²]/10. The radial coefficient P evolves with the five-dimensional radial Laplacian as in R911. These projections follow from the moments 1/3 and 1/5 of μ² and μ⁴. The two-mode closure discards the generated quadrupole and higher components. A finite translation of the source does not stay in this subspace.

## Late rate shifts in ppm

| D | E | direct | monopole | dipole | remaining after 1–3 | remaining with Galerkin |
|---|---:|---:|---:|---:|---:|---:|
| 200 | +5.225 | −.260 | −.001 | +.246 | +5.240 | +6.115 |
| 240 | +1.387 | −.392 | −.010 | +.089 | +1.700 | +1.822 |
| 300 | −.207 | −.320 | −.018 | +.024 | +.107 | +.117 |

The near-cancellation at D200 is confined to the slope. Anchored RMS rises from 1090 to 1481 microtime. D240 rises from 316 to 534, D300 falls from 259 to 147. On 720–900 the D200 error increases from +2.625 to +3.136 ppm. In the R902 post window of +40 to +160 after 2D/c the error changes from +1.197, −.268, −.732 to +1.369, +.094, −.253 ppm respectively. The different windows and separations do not establish a consistent improvement.

At D200 changing (h,dt) from (1,.125) to (2,.125) or (2,.0625) gives +5.252 and +5.246 after steps 1–3. The scalar monopole term changes sign and is unresolved near .002 ppm. The corrected slope changes to +4.427 when the interval ends at 1050. The R28 minus R42 differential slopes are −.092, −.043 and −.018 ppm at 900–1072, which only tests aperture dependence of the moving detector. The fixed-site comparison in R919 is a much larger effect. All windows (`scores.txt`).

## Charged-channel sensitivity

The linear one-way full minus scalar difference is +2.211, +2.334, +.586 ppm. Dropping this term in the finite scalar prediction gives residuals +3.029, −.634, −.479. A diagnostic replacing the direct field by the spherical mean B in each graph coordinate, with receiver scattered force f(R+Z+B)−f(R)−f(B), gives −21.530, −6.794 and −.919. Restricting the charged part of B to physical radius 80 gives +6.273, −.135, +.163. Radius 120 gives +4.080, +1.251, +.210. The unrestricted result changes the incremental scalar return correction by less than .017 ppm at D200 relative to the scalar calculation. Most of the sensitivity is in the direct term.

These charged variants do not provide a consistent nonlinear truncation. The angular projection of a nonlinear product is not its product of projections, and near the source the receiver-centered spherical average spreads a small strong core tangentially. The same distributed interaction ambiguity appeared in R906. With no unique physical cutoff, selecting a radius to match the late slope would not identify the cause. Control data (`assess.txt`).

Run `bash replay.sh` here to rescore cached histories or `bash replay.sh full` to regenerate them. Modes −1, 0, 1 and 2 denote direct, monopole, dipole tangent on monopole, and Galerkin. Modes 3 and 4 supply matched linear references for alternate grids. Observed E is held at the original R902 and R911 baseline, so alternative-grid changes test the additional corrections.
