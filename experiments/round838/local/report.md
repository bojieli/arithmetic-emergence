# R838 · Frozen order-only clocks on uncontracted kicks

**R804’s mass-block counter recovered the complete endpoint counts on all 18 R823 trajectories for every subsequence with gaps ≤7.** The R810 learned plane missed the 1% count target on irregular masks. Nevertheless, its mean absolute phase error was smaller than the mass counter’s. The contrast is caused by the endpoint phase relative to a cycle boundary. A clock can count reliably on the prescribed window and still be inaccurate at other registrations.

## What changed

The fixed detectors came from [R810](../../round810/local/report.md) and [R817](../../round817/local/report.md). [R823](../../round823/kicks/protocol.md) replaces a boosted launch with a spatial phase kick while retaining the uncontracted resting shape and velocity quadratures. This is a new set of trajectories for the order-only rules. R823 already used the dense R796 estimator for curvature. It is a reference on the same trajectories. The validation is retrospective, with the [test specification](protocol.md) fixed before scoring. W, M and P each have two kicks (.18 and .32) and three background gradients (0 and ±.0003). All are in the balanced material at h=.02, radial step 2. No trace was dropped.

The stored 125-vector is interpolated at a moving mass-power centroid. The [upstream tracker](../../round823/kicks/reduce.py) uses a supplied graph block, a uniform time step, a .407 frequency scale, axial samples and an extrapolation from the previous center. R823 retained no 125-vector from a fixed site. Moments of power and a moving point cannot determine those missing phases. [R839](../../round839/local) addresses fixed sensors separately, as recorded in the [pre-score amendment](amendment.md).

The downstream event detectors use only ordered snapshots at this supplied point. The mass counter sums angles between successive real vectors projected onto a known 14-dimensional graph eigenspace. The all-channel counter subtracts each snapshot's mean and sums the angles. The learned plane instead projects each successive pair onto the top two uncentered principal directions from the latest eight mean-subtracted vectors before accumulating angles. None receives timestamps, omitted-frame counts or velocity. Their unsigned count assumes no reversal or unresolved winding. The dense causal reference uses regular sampling to fit a temporal quadrature in the mass block over the last 24 frames.

## Frozen counters and limits

Start at 40 with zero phase. Compare every retained reading against the registered dense reference. Use the same 100 masks per trajectory as R804, with integer gaps uniform on 1–5, explicitly retaining 200 and 240. There are 1,800 cases per endpoint and detector. The masks reuse histories.

| Endpoint | Detector | Half-cycle slips | Drift ≥.25 rad | Wrong whole count | Worst drift, rad |
|---|---|---:|---:|---:|---:|
|200|Mass|0|533|0|.342|
|200|Learned plane|0|51|99|.298|
|200|All channels|0|679|249|1.680|
|240|Mass|0|600|0|.436|
|240|Learned plane|0|177|159|.383|
|240|All channels|0|990|477|2.129|

Only the mass counter meets both criteria of zero drift excursions ≥π and below 1% whole-count errors. The additive R804 recurrence also checks all admissible prefixes against the dense reference. At gap cap 5, maximum drift across all such paths is .389 rad through 200 and .493 through 240. At cap 7 it rises to .810 and 1.044 rad, still with exact endpoint counts. At cap 8 one trajectory allows a wrong count at each endpoint, and one permits a half-cycle slip through 240. For random gaps 1–10, 1295/1800 mass and 1201/1800 plane cases slip by 240. Dense all-channel angles can also overcount higher-mode variation, slipping on six of 18 dense histories by 240. Bounds (`bounds.csv`) and all scores (`events.csv`)

### Sensitivity to registration

All learned-plane count errors at cap 5 occur on P. At frame 200, P with .32 kick and +.0003 gradient ends .0448 rad below a complete cycle. A +.177 rad mean plane error takes 99 of 100 records across it. At 240, zero-gradient P at .18 and .32 end .116 and .187 rad below the next boundary. The corresponding mean plane errors are +.198 and +.212 rad. These two cases account for 90 and 69 errors.

A post-score control (`boundary.txt`) shifts the common counting boundary uniformly over one cycle. For an endpoint phase difference δ, the fraction of offsets that disagree on whole count is min(1, |δ|/(2π)). Across the primary masks the resulting mean mismatch fractions at 200 and 240 are 1.80% and 2.26% for mass, 1.16% and 1.38% for the plane. The mean absolute endpoint differences are .113/.142 rad for mass and .073/.087 rad for the plane. The prescribed whole-count ranking is therefore sensitive to which part of a cycle happens to be sampled.

## Independent rate scale and retention

For zero-gradient runs only, use the matched dense R806/R813 rest oscillator to invert elapsed age by linear interpolation on its available prefix. Each speed v comes from the R823 center. The rate error subtracts sqrt(1−v²/u²), u=.713625356 as in R823. Each age error is the maximum absolute deviation from the corresponding constant-speed line over 40–240. This uses external cadence and rest calibration. Signed-gradient histories are used in the count tests above, with no assumption of constant-speed physical time under a varying background.

| Profile | Kick | Dense moving/rest ratio 40–200 | Rate error | Peak age error through 240, samples | R40 retention at 240 |
|---|---|---:|---:|---:|---:|
| W | .18 | .955056 | +.000027 | .020 | .956 |
| M | .18 | .953713 | +.000002 | .017 | .955 |
| P | .18 | .953811 | −.000020 | .010 | .955 |
| W | .32 | .877073 | −.000003 | .133 | .879 |
| M | .32 | .872890 | −.000122 | .114 | .878 |
| P | .32 | .873089 | −.000245 | .086 | .878 |

The strongest kicks all miss the .90 projected retention target even though their central clocks remain readable. Across the 18 trajectories the dense reference's minimum explained power is .9936 and its minimum step overlap exceeds .99999. Maximum disagreement with retrospective Hilbert phase reaches .0532 rad by 200 and .202 by 240. These checks support carrier tracking on the supplied path. They do not recover causal elapsed time at a fixed local receiver, establish localization, or test acceleration universality.

Run `sh round838/local/replay.sh`. [Analysis](kicked.py) reuses the unchanged R817 event and recurrence functions. In event (`events.csv`) and bound (`bounds.csv`) tables inherited columns law, tag, m denote profile, gradient, kick. Dense diagnostics (`rates.csv`) include a constant-speed residual for signed gradients for bookkeeping only. Summary (`results.txt`) and [registration control](boundary.py) are local.
