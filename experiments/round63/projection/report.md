# A local average can replace the saved wave during reset

Averaging the five counter values at each spatial position restored all 32 tested replacement answers at radius ten. This reproduced the best decoding result from the externally supplied undisturbed wave in R62. The new operation used 48.33% less squared field adjustment. Only 16 of those 32 observations also met the spatial criteria. When the next write was omitted, all 16 old answers remained readable. These trials demonstrate assisted replacement with residual memory.

## Why the graph makes this operation available

The graph records horizontal motion in an extra counter z. A forward X step increments x. A forward Y step increments y and adds x to z modulo five. Travel k steps in X, one in Y, undo the X motion and take the inverse Y step. The counter changes by k. Five such paths of widths 0, 1, −1, 2 and −2 reach all five counter values at the original spatial position.

Averaging these endpoints projects the field onto the component uniform in z. The update is local to five associated labels in the simulation. The longest corresponding walk on the base graph uses six short edges. The intervention still requires a way of combining values and replacing them at the chosen time. The ordinary scalar wave update does not implement that operation on its own. See the [derivation and minimum-adjustment result](derivation.md).

## Numerical test

We repeated R62/reset on the five-residue W carrier, nominal speed 0.35, periodic 150 × 150 × 300 grid. The first operation writes b=1 then a=1,2,3,4 two ticks later. At +42 after the second source we intervened on both stored slices before replacing b by −1 or 2, again followed by a two ticks later. This changes the target from a to −a or 2a modulo five. For each target we made four observations, +36, +42, +48 and +60 after the second a input, on each of four trajectories of inputs. Repeated observations of an input reuse the same five phase-scan histories.

At each spatial position, let h equal one up to distance R−1 from the neutral centroid, decrease smoothly by a half cosine, and vanish at R+1. On each time slice mix the five observed values with their own average using weight h. This preserves their mean and multiplies all deviations by 1−h. The reset requires no stored values from the reference wave. The experiment still uses a separately evolved trajectory to locate the interventions and moving detector, a scheduled trigger, and both time slices.

The instantaneous receiver takes the first cosine counter harmonic on the central disk, extracts its complex coefficient over five synchronized input phases, then adds the squares of those coefficients over pixels. It selects the closest doubled product phase. No old answer or reference field is subtracted from the measured signal.

## Which controls passed?

At the primary +42 observation of the −1 replacement, radius ten succeeded on four of four inputs. Radius five succeeded on two, compared with four under the R62 reference intervention. No reset and both translated reset masks gave zero. All four solitary new inputs and untreated old-only controls succeeded.

Across all times and targets the centered radius-five reset gave 28/32, the centered radius-ten reset 32/32 and both translated masks and no intervention 12/32 each. The matched empty-field control gave 2/32 with the radius-ten projection. The translated masks were displaced 25 length units behind the neutral center and had the same support as the centered masks. They changed far less field energy. See [all scores](counts.md).

The volume gate measures both quadratures of the projected response in a radius-five moving sphere. It requires over half the total projected intensity, double the fixed and reflected intensities and more local intensity than the matched blank. The radius-ten operation passed this and the phase test on 16/32 observations. Its old-only controls still gave the old phase in all 16 cases while failing the spatial test every time. At +42 their moving shares were only 3.24–4.37%. Although the operation removes all locally nonuniform counter values in its inner region at the reset tick, it leaves exterior signals and neutral perturbations. Later measurements do not show complete deletion.

## Energy and validation

Means below cover four old inputs and five phase-scan histories per input. At radius ten, squared adjustment of both time slices fell from 147.24 in R62 to 76.09. Summed absolute local energy changes fell from 4,304.18 to 2,866.38, equivalent to 3.48% of pre-intervention energy in the latter case. The mean net energy change was −102.94. At radius five the mean net change was −80.79, larger in magnitude than the R62 value −51.77 despite a smaller squared adjustment. The minimum-adjustment argument is about the field norm. It gives no universal ordering for energy or physical controller cost.

The largest measured local mean drift was 3.34 × 10⁻¹⁶ or less and the maximum error in the nonneutral contraction law was below 1.12 × 10⁻¹⁶. An independent CPU check verified all 562,500 rectangular endpoints at one W layer, including both seams. The 280 unchanged or pre-intervention observations agreed with the earlier data within 3.11 × 10⁻¹⁵. The tested headings and input families repeat R62 and give no independent generalization test.

## Replay

Run sh replay.sh in this directory with R61/twopass and R62/reset present. It recreates the source and reanalyzes archived data with Python 3. To regenerate both GPU runs on an authorized cloudml host use sh replay.sh --gpu. The runner uses GPU 0 and the R62 binary layout. The archive preserves both intervention diagnostics and every complex pixel from the moving disk. The two scans are a prevalidation and the main experiment.
