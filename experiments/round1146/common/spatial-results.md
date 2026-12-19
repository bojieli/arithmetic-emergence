# R1146 | Spatial resolution can change whether a shared clock exists

**The h=2/3 data alone rule out 500 ppm for any common monotone calibration of accumulated phase.** The original h=1 constraints were feasible at 371 ppm. Both use dt=.05. Mesh refinement changes the field near the early .5 event enough to change the mathematical answer. These finite calculations do not establish what the continuum limit would do.

## Direct four-event certificate

The phase interval of [R1148](../../round1148/space/protocol.md) at rest from 2067 to 3111 lies strictly inside the phase interval of the moving .5 record from 2388 to 3592. The positive margins are .028793 and .001868 radians. The durations are 1044 and 1204√.75 = 1042.694586 respectively. A monotone function of accumulated phase must assign at least the inner interval's indicated duration to the outer interval. Therefore its largest relative error is at least

    (1044 − 1204√.75) / (1044 + 1204√.75) = 625.5893 ppm.

Both moving endpoints lie directly on axial mesh sites, as 3t/4 is an integer there. A new fitted table (`tables/refitmiddle-f626.npz`) reaches 626.00001 ppm across the rest, .3 and .5 histories. The time-only R1140 repeat (`refit-time.log`) on h=1 instead has a lower bound 341.4356 and admits 342.00001 ppm. These are separate fits to known outcomes. All nesting tests (`nest-middle.csv`) · Refit diagnostics (`refit-middle.log`)

## The additive phase origin

An alternative time origin might add a constant c to every moving phase. For a resting interval inside a moving one, a strict nesting occurs whenever c is greater than the resting final phase minus moving final phase, and less than the analogous initial difference. The list of 83 forbidden ranges (`offset-middle-1-500.txt`) covers every c from −2π through +2π. The [independent check](origincheck.py) uses unwrapped long-double arctangents, strictly positive phase overlaps of at least .000489 radians and squared integer duration comparisons. The smallest time conflict at 500 ppm exceeds .00273 units. The extended assertion uses all integer events. Restricting the search to moving events on exact mesh sites left gaps in this offset cover. No inference is made outside the stated origin range or for clocks using additional state.

## Frozen transfer to h=2/3

These tests use the unmodified [R1146 calibration tables](shared.md) trained at h=1. The .5 trajectory at h=1 was training. The test changes the mesh only. Its [rules and correction](intermediate.md) were frozen after examining temporal transfer and before examining the spatial transfers. The correction multiplies the accumulated phase by a constant determined by the free spatial dispersion at the given speed and the known carrier. It uses information beyond phase and is presented as a diagnostic.

|Training rule|Rest|.3 raw|.3 corrected|.5 raw|.5 corrected|
|---|---:|---:|---:|---:|---:|
|Graph 371|1173|734|731|1355|1368|
|Bounded slope 399|521|594|591|1103|1070|
|Rest only|140|438|437|1367|1338|
|Mean rest and .3|227|253|252|1189|1161|
|Mean rest and .5|463|297|298|999|971|
|Mean of three|446|238|237|1006|979|
|New direct rest reference|0|442|—|1387|—|

Values are maximum absolute interval errors in ppm. Every moving test here covers 6,001 events. Imported rest rules cover 6,000 and exclude the last event beyond their original phase range. On .5 the dispersion correction shifts the whole-interval discrepancy of the rest and .5 mean from +43.07 to +9.89 ppm. Compared with its original whole-interval residual, the change increases in magnitude from +3.38 to −29.79 ppm, contrary to the stated prediction. The full transfer matrix (`middle-wide.csv`) includes the two 500 ppm training tolerances and all support counts.

## Half spacing at dt=.05

The [R1138](../../round1138/spatial/report.md) resting and [R1147](../../round1147/wide/protocol.md) larger-domain resting sensors are identical in all 10 recorded channels at every event. Pair either one with R1147 moving at .5. The resting interval 2073–3118 lies inside the moving phase interval 2395–3600. The two strict margins are .013906 and .011443 radians. Rest lasts 1045 units and motion lasts 1205√.75 ≈1043.5606. The minimax relative error must reach **689.17724 ppm**. At 500 ppm the required indicated times disagree by at least .39511 units. Every integer moving event is on a mesh site at this speed.

The new fitted table (`tables/refithalf-f690.npz`) attains 690.00001 ppm across all three records. For arbitrary constant initial relative phase in [−2π,+2π], 51 strictly overlapping ranges (`offset-half-1-500.txt`) rule out 500 ppm. Every moving endpoint is again a mesh site. The minimum overlap is .00112358 radians and the minimum age conflict is .0027358 units. Nesting (`nest-half.csv`) · Verified offsets (`check-half.log`) · Long-double independent check (`support.log`)

|Base training|Rest|.3 raw|.3 corrected|.5 raw|.5 corrected|
|---|---:|---:|---:|---:|---:|
|Graph 371|1176|759|756|1413|1422|
|Bounded slope 399|542|630|627|1203|1198|
|Rest only|164|448|447|1484|1451|
|Mean rest and .3|232|266|265|1312|1279|
|Mean rest and .5|469|307|306|1123|1090|
|Mean of three|452|265|264|1131|1098|
|New direct rest reference|0|449|—|1504|—|

Maximum absolute interval errors in ppm. The same imported rest rules omit only the final resting event and cover every moving event. For the mean of rest and .5 the dispersion rescaling changes the .5 endpoint shift from +19.60 to −19.18 ppm, a marginal improvement. The analogous .3 shift improves from +47.54 to +46.52. This correction cannot account for the peak timing failure. Raw and scaled transfer details (`half-wide.csv`) · Rest domain comparison (`long.csv`)

## h=2/3 with dt=.025

R1161 gives a zeroed-phase minimax bracket of **561.88757–562.00001 ppm**. Rest 2074–3117 lies strictly inside the moving .5 phase interval 2396–3599, with margins .038618 and .011294 radians. The last moving event uses interpolation. The unaltered h=1 dt=.05 fit gives 1274.54 ppm on .5 and the best imported mean tested gives 866.70. Transfer (`midtime.csv`) · Nesting (`nest-midtime.csv`) · Fit and origin gaps (`refit-midtime.log`)

Here the relative origin is important. After reviewing uncovered intervals, I chose an additive offset +.527 radians for the moving .5 phase. A joint fitted calibration (`tables/midtime-offset0.npz`) then works to **499.90001 ppm** at rest and both speeds. Each moving series covers all 6,001 events. The adjusted phase origin and common table are retrospective. The zeroed-phase obstruction on this mesh cannot be extended to the whole ±2π relative-origin range. Check (`shiftmid.log`)

## h=.5 with dt=.025

The jointly refined R1150 rest and .5 and R1152 .3 give a minimax bracket of **595.15490–596.00001 ppm** using the same procedure. Rest 2074–3111 lies strictly inside moving .5 2396–3592, with margins .054944 and .008245 radians. All four samples are exact sites. 75 forbidden ranges (`offset-joint-1-500.txt`) cover every constant relative shift in [−2π,+2π], with minimum overlap .00000400 radians and minimum duration conflict .0027358. Independent check (`check-joint.log`) · Joint table (`tables/refitjoint-f596.npz`)

The original graph rule now reaches 1329.14 ppm on .5, and the best imported mean reaches 983.95. Every moving history still has full coverage. Imported calibration on rest covers all but the final event. The same-grid stationary inverse yields +426.53 ppm at .3 and +1385.53 at .5. Transfer (`joint.csv`) · Direct four-event comparison (`support.log`)
