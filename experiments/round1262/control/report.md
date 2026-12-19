# R1262 | Same duration, different errors

**Duration alone does not explain the R1260 pass.** Clustering four cycles near the ends of the same span fails on both grids. Nearly equal spacing passes, so an exact cancellation at the two design frequencies is unnecessary for the six readings tested. The original waveform gives more margin.

We [froze](protocol.md) two controls before running 24 full smooth radial trials. The first and last cycle offsets are 0 and 776. The middle offsets vary. Each cycle has strength ±.005, the same sign throughout. The first rise starts at 112, the last fall finishes at 1240 and the total integrated shift is ±5.12. Use the [R1260](../../round1260/shared/protocol.md) three profiles with .8, 1 and 1.2 times the two integrated squared amplitudes. For each sign compare the six forward readings against the same prescribed time and all 15 pairs against each other. Every profile uses its own unforced calibration through 3104. Test all predicted intervals ≥32 through time 3072 at .5 cadence, dt=h/4, with no delay tuning.

## Full-record maxima

Each cell takes the largest absolute error over both signs. The thresholds are 500 ppm for rates and .05 for ages.

|Middle offsets|h|Individual ppm|Pair ppm|Individual age|Pair age|
|---|---:|---:|---:|---:|---:|
|266, 510 (R1260)|1|329.78|477.61|.02511|.03919|
|266, 510|.5|329.72|474.84|.02702|.04077|
|100, 676|1|1452.92|1422.30|.17636|.19869|
|100, 676|.5|1337.52|1306.18|.17824|.20073|
|259, 517|1|355.61|485.28|.03086|.04608|
|259, 517|.5|352.76|482.75|.03304|.04810|

The clustered trial fails 7 of 12 signed individual and 25 of 30 signed pair tests on each mesh. At h=.5 the most extreme individual rate is the 1.2 ordinary clock on the positive drive over 3030…3067.5. The nearly even schedule and R1260 both have their worst pair rate between the 1 and 1.2 ordinary clocks on the negative drive over 1018.5…1055. Their worst pair ages occur near 3012. The .04810 result is close to the threshold. No continuum pass is inferred. Over 1300…3072 at h=.5 the peak pair rates are 348.66, 1306.18 and 368.83 ppm for design, clustered and nearly even schedules. All errors (`scores.csv`) · Summary and terminal errors (`summary.csv`)

## Interpretation and checks

The magnitude of the linear response factor |Σ exp(2πi dⱼ/P)|/4 at periods 532 and 1020 is zero for the design, .548 and .466 for clustered, .041 and .015 for nearly even. This is consistent with the observed ordering. Overlap also changes the peak prescribed scalar excursion from .00616 in R1260 to .01000 and .00500 respectively. Matching duration and area does not isolate phase cancellation from changes in peak forcing and waveform shape. Drive diagnostics (`drive.csv`)

All forward phases are monotone with increments below π and amplitudes above .120 of launch. Minimum retention against both initial and instantaneous nonneutral energy is .54217 or higher. Driven energy drift stays below 4.41×10⁻⁶. Checks (`checks.csv`)

The solver uses R1244 shell.cpp with the R1259 launch implementation. Scoring follows R1254. Any eligible secant ≥65 splits into two eligible shorter secants, so rate extrema require only short lags. Direct enumeration of all eligible intervals for each worst h=.5 record agrees within 10⁻⁷ ppm. The archived R1260 four-cycle trial reproduces all 168 rate, age and terminal scores exactly. Schedule codes 4, 100, 259 denote design, clustered and nearly even. Mode suffixes a and b denote ordinary and central. Run `bash replay.sh` for stored data or `SOLVE=1 bash replay.sh` to build the solver and generate missing trials. Verification log (`replay.log`)
