# R1146 | Can a common monotone phase calibration repair the clock?

The answer depends on spatial resolution. With the nominal detector and W70 k=2 launches, a fitted table can satisfy every recorded rest, .3 and .5 interval to 371 ppm at h=1, dt=.05. At h=2/3 and .5 the durations of four events contradict the existence of any shared monotone phase calibration within 500 ppm, even allowing an entire cycle of relative phase adjustment in either direction. Each calibration can be chosen separately by grid. A changed observation path can evade these fixed-path constraints.

- [Initial fit and temporal transfer](shared.md) distinguishes calibration on known speeds from transfer to a new step.
- [Spatial transfer and the direct obstruction](spatial-results.md) records strict nesting, mesh-site and phase-origin tests.
- [Delayed receiver](../../round1143/recenter/report.md) follows a different trajectory and samples a different field history.
- [CPU replay](replay.sh) checks saved tables. Set SOLVE=1 to rebuild the graph solutions.

|h|dt|Fitted minimum bracket, ppm|At 500 with fixed relative origin|Allowing ±2π on .5 only|
|---:|---:|---:|---|---|
|1|.05|370.10 to 371|Feasible|Feasible|
|1|.025|341.44 to 342|Feasible|Feasible|
|2/3|.05|625.59 to 626|Excluded|Excluded|
|2/3|.025|561.89 to 562|Excluded|Feasible with +.527 radians|
|.5|.05|689.18 to 690|Excluded|Excluded|
|.5|.025|595.15 to 596|Excluded|Excluded|

Table limits are rounded for display. Each row uses a separate common fit on the known histories. A floating tolerance below .00001 ppm applies to the upper endpoints. The phase origin exception at h=2/3 dt=.025 was found retrospectively. The two h=.5 exclusions require no axial interpolation on the resting or .5 trajectories.
