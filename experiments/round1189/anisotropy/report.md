# R1189 | Anisotropy and the moving clock

The light clock's drift is largely predictable from the forward packet's comoving angular shape. Use the prescribed forward amplitude of [R1186](../../round1186/shape/report.md), take the axial comoving width γWz and transverse width W, rotate initially at the rest rate and evolve at rest. The [Legendre solver](methods.md) keeps suppression of axial motion and retains angular dependence of the initial density. It uses no fit to the observed moving rates.

## Light W70 at v=1/√5

|Launch|Measured peak|Predicted peak L=4|Whole measured / predicted|Matched measured / predicted|
|---|---:|---:|---:|---:|
|R1174 phase only|+1146.82|+1142.03|+102.40 / +96.72|+298.82 / +292.35|
|R1182 corrected rate|−6263.67|−6261.26|−2729.24 / −2735.61|−3086.73 / −3094.36|

All entries are ppm. R1174 was known. R1182 was forecast before seeing its motion. The predicted worst pair 6162–7281 is also the measured one. In a stricter comparison over every qualifying interval, the largest unsigned difference is 25.08 ppm, and RMS discrepancy is 8.46 ppm. The equal-volume spherical approximation gave 56.50 ppm RMS and the unchanged resting object gave 3183.57 ppm. This agreement concerns the prediction of a timing error far above tolerance.

For R1174 the corresponding RMS difference decreases from 349.47 for the unchanged rest shape to 48.52 for the spherical approximation and 7.31 for the angular calculation. L=2 and L=4 predictions differ by at most .494 ppm on any qualifying pair for the two light launches. The L=6 control barely changes the R1174 prediction. With the isotropic launch, L=2 reproduces the independent radial phase to 1.8×10⁻¹¹ radians for light and 5.7×10⁻¹⁰ for heavy.

At comoving age 480 the predicted R1182 light axial width is 48.725 versus 48.759 observed. The relative magnitude profile error across |Z|≤128 is 1.40%. R1174 gives 51.248 versus 51.243, a profile error of 1.14%. These are retrospective tilted slices requiring future lab events, unlike the forward predictions of the nonlinear stationary model.

## Angular sensitivity of the heavy packet

The heavy field is much more sensitive. R1182 peak predictions are −7658, −6888, −5165, +4933, +6789 and +7797 ppm as the cutoff moves through L=2,4,6,8,10,12. Its matched slope also changes sign. R1174 and R1187 retain a positive peak as L increases. Angular sensitivity prevents using the first two truncations to establish a physically accurate prediction for the heavy field. Frozen forecasts through L=12 (`preobs.csv`) · Initial L=2,4 estimates (`low.csv`) · [CPU replay](replay.sh)

## Additional forecasts and controls

The reduced-amplitude launch R1187 produces +1391.10 ppm light peak on 6473–7592. The L=4 prediction was +1383.23 on 6495–7614, with whole-span +177.55 versus measured +184.27 and matched +382.17 versus measured +390.41. RMS disagreement falls from 443.50 for unchanged shape through 50.33 for equal volume to 8.75 for L=4. The worst residual over all common pairs is 23.95 ppm. At age 480 the predicted axial width is 51.318 versus 51.319 and the magnitude profile discrepancy is 1.15% versus 5.35% for equal volume.

Across R1174, R1182 and R1187, increasing L from 2 to 4 changes the predicted interval rates by .215, .183, .216 ppm RMS. Those changes are 2.9%, 2.2% and 2.5% of the remaining L=4 discrepancies. In all three cases L=2 actually has a slightly lower RMS error. Increasing angular resolution alone offers little evidence of further improvement for these light launches. For the contracted and advected R1185 light control, measured peak +36.43 ppm and RMS discrepancy 11.13 survive an effectively zero prediction. The residuals have several possible causes, including boost errors at finite resolution, asymmetric or backward disturbances and detector offset. All errors (`errors.csv`) · Predicted peaks (`panel.csv`) · Tilted profiles (`early.csv`)

The delayed trajectory diagnostic (`paths.csv`) uses the observed position at every event and compares predicted center phase at γ(t−vz). Worst discrepancies for the light detector are 20.89, 15.13, 16.78 and 16.65 ppm in order R1174, R1182, R1185, R1187. Substituting actual accumulated path age gives 23.38, 17.90, 17.06 and 18.87. All three uncontracted light nominal signals in this study all fail the 500 ppm tolerance against the original clock. The stationary shape calculation explains that failure quantitatively. It does not demonstrate a universal rate.

## Heavy control and breakdown

R1182 retains its positive predicted peak at L=16 and L=20, +8229.91 and +8262.52 ppm. These refinements are sensitivity checks. The L=20 refinement was completed near the first heavy readout. None of the uncontracted heavy launches yields an admissible nominal signal. Minimum relative amplitudes are .0466, .0344 and .0151 for R1174, R1182 and R1187. R1174 and R1187 reverse phase. R1174 also fails admissibility on both tracked paths.

|Heavy launch|Observed direct peak|Observed delayed peak|Predicted central peak|RMS discrepancy on delayed path|Worst discrepancy on delayed path|
|---|---:|---:|---:|---:|---:|
|R1182 (`../../round1182/light/k2-receivers.csv`), L=20|+6793.22|+24493.66|+8262.52|2723.26|+20777.91|
|R1185 (`observed/1185/k2-receivers.csv`), L=2|+623.49|+306.31|−8.55|71.19|+306.07|
|R1187 (`observed/1187/k2-receivers.csv`), L=16|+20097.37|+20772.10|+21104.90|725.83|+3719.60|

The predicted central peak is on a nominal trajectory. The last two columns compare the model along measured delayed paths, in ppm. R1187's broadly similar peak magnitudes conceal large interval discrepancies. R1185 is more sensitive to trajectory choice than its whole-span nominal result +.35 ppm suggests. The nominal worst error +1075.85 and direct worst error +623.49 both exceed tolerance. The delayed observer has zero violations among 11,854,061 qualifying intervals. Every qualifying R1187 delayed interval fails, even though amplitude and step checks pass. In both R1185 and R1187 repeating with twelve axial sites changes usable peaks by less than .0005 ppm. Independent prefix checks verify all usable eight-site extrema. Audit (`audit.log`) · [Replay](replay.sh)

The light primary forecasts use the original L=2 and 4 prescription, apart from the isotropic L=2 check. The heavy refinements followed observed angular sensitivity. [Initial protocol](protocol.md) · Additional angular forecasts (`higher-forecast.csv`) · [Detailed method](methods.md)
