# R452 • Which charge dropouts represent loss of matter?

J44 replay complete. Controls in progress. Original interaction, pinned 3D periodic grid. The J44 repeat uses the same rev-prepared profile, noise, mesh and time step as R439. It also records energy in spheres regardless of detection. The diagnostic calls use the solver's local energy including the total-derivative correction. Each sphere uses the same spectral top hat as the original detector. A uniform density deposits only 0.0488% of total energy in radius 25 at L=512. The 25% criterion is a prespecified indicator of strong concentration, not a binding test.

**Of 115 missed detections, 106 still held over one quarter of initial energy inside radius 25.** At t=20000 the original detector reports zero lumps, while E25/E0 is 37.59% and E40/E0 is 53.57%. The final 5000 mean E25/E0 is 31.44%, down from 71.80% in the first 5000. This is substantial spreading with a surviving central concentration.

The first 100 full samples have 28 misses. All 28 retain >25% of E₀ at radius 25. At t=13900 this fraction has fallen to .243 and the fraction within 40 is .450. Thus the charge detector misses both dense concentrations and much more diffuse states. The first two 5000-unit means of E25/E₀ are .7180 and .6036. A drop in energy concentration is real even though the first missed detections are poor evidence for destruction. No irreversible lifetime follows. The separate unpinned radial experiment [R444](../../round444/radiation/report.md) measures energy flux.

See current chart (`energy.svg`) and j44.txt for the latest archived window, including sample-by-sample agreement counts with the earlier trace. Q, E and detection counts match exactly through all 2001 light samples. The full output is only every 100 time units, too sparse to resolve some of the charge cycles. The chart uses nonoverlapping means. J38's earlier trace had all detections. The auxiliary full-cadence check is in [R451](../../round451/beat/report.md). See compare.txt for 5000-unit blocks by volume.

## Reproduction

Run from this directory. python3 patch.py generates core.py from the archived form.py. The remote drivers queue.sh, fast.sh and sector.sh assume cloudml3:/public-tools/r452 with the R410 profiles linked. These queues have already been launched. To refresh, run sh fetch.sh j44 y1j38 and include additional completed names from runs. Local-only scoring uses python3 score.py j44.jsonl y1j38.jsonl followed by python3 figure.py and python3 compare.py. The latter uses R442 snapshots. The live driver for matched sectors follows R440 on GPU 5. The time-step, noise and volume controls follow J44, J38 and rev on GPU 0. Results remain provisional pending those controls.

## Long radial comparison

I rescored the eight R444 outgoing trajectories through t=100000 with late.py. The final fifth mean E25/E0 spans 55.55–55.81% for J38 and 36.67–41.70% for J44. The respective mean E100/E0 ranges are 91.27–91.54% and 70.60–74.24%. The net flux through radius 100 over t=1000–100000 is 7.95–8.20% and 24.49–28.59% of initial energy. The spreads across absorber locations 400/800 and steps .025/.05 are sensitivity ranges. No J44 precision beyond these ranges is implied. The maximum relative energy-plus-work residual was 4×10⁻⁵. Long-lived cores and radiation coexist in the spherical original-rule runs. This does not test nonspherical stability.

## Matched component count

At fixed L=384, J38 orig with 25 and 125 components gives a last-5000 mean E25 of 10.694181 and 10.693610. The difference is 0.0054% of the former. Both completed all 201 full samples with one central detection. The 125-component initial condition adds y noise and the total energies differ by about .00636. This rules out the previously suspected dramatic acceleration over this interval in these runs. It does not test w perturbations. Replay with python3 sector.py.
