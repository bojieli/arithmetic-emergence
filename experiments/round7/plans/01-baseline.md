---
title: "Can one physical object satisfy all the tests?"
subtitle: "Twelve-hour research plan for four GPUs and independent CPU checks"
lang: en
---

## Decision to make

Does the transformation that records a product also constrain the motion, timing and gravitational response of the object that carries it? A shared codebase is insufficient. A positive result requires a common state, dynamics and calibration across measurements. This plan uses at most 48 GPU-hours if all four devices are available throughout. The time blocks are allocation targets. Progress depends on validation. No elapsed-time milestone counts as evidence.

The baseline is the six-neighbor real logarithmic wave with five counter states and spatial steps X, Y and W. Y increments the counter by x. The principal intervention changes Y to increment the counter only when it wraps around. This keeps the graph connected and removes the rectangle product. Compare with an irregular shift and an unchanged graph under a relabeling. Record changes in energy, topology and preparation. If these cannot all be held fixed, separate matched-state and matched-energy comparisons.

## Where the evidence starts

The 320 × 320 × 321 compact pulse reference has 164,352,000 amplitudes. Returning spatial copies cannot reach the specified detectors through tick 240. A separate reflection-reduced causal calculation checks the same five-counter experiment to tick 1,440. The 80 × 80 × 81 box agrees early but deviates later. This is a bound for a specific source and receiver layout. A uniform or extended background has to be tested separately. Enlarging the internal period while fixing the harmonic also changes the elementary phase.

A clock pulse transported along W has sustained two readable oscillations. Its internal variation can grow far from the object. A binary message at the center can remain readable even while the fraction of variation inside the core falls. The assumptions of identity, stability and clock quality must each be tested.

## Four parallel tracks

1. **Transport and stable matter.** On GPU 0 compare axial, transverse and oblique motion. Launch paired messages at matched energies. Track energy centroid, total and outside variation, inner shape correlation, decoded symbol and clock rate separately. Freeze decoder thresholds before new launches. If a stationary tail carries the information while a different pulse travels, the object fails.
2. **Time, relativity and energy.** On GPU 1 compare internal and mean ticks on that family of objects. Estimate signal speed from standing waves independently. Reject phase slopes spanning a vanishing amplitude. Compare equal-age and equal-laboratory windows, matched preparations, tangent growth and exact local energy balance in a separately labeled revision. A changed energy law must retain the arithmetic tests.
3. **Gravity and geometry.** On GPU 2 compare a source-dependent geometry, a local restoring-force shift and dispersion. Fit one probe and predict untouched frequencies, trajectories and delays. Vary source energy, distribution, radius and composition separately. A common metric must predict all retained observables with one calibration. If two interpretations agree algebraically, report underdetermination. Gravitational evidence would additionally require consistent source dynamics and long-range scaling.
4. **Arithmetic and physical information.** On GPU 3 use actual ordered walks to prepare input states. Compare sums, signed products modulo the period, stride return times and null controls. Test whether the information reaches a moving receiver with no operand or timing information. Vary counter size at fixed harmonic, fixed phase, and on connected graphs. Repeated copies of an old state do not constitute extra degrees of freedom.

CPU tracks check independent solutions, graph reconstruction, distance from multiple signals, and whether dimension can be selected by dynamics. A gauge-field extension must specify the additional variables, test constraint preservation, and count the low-frequency propagating polarizations. Gapless scalar propagation alone fails the light test.

## Schedule and decisions

- **Hours 0–2.** Establish independent CPU/GPU agreement, spatial boundary controls and numerical floors. Freeze analysis criteria before each new sweep. Record the time step as well as the number of ticks.
- **Hours 2–5.** Execute the four screens. Change one of box size, resolution, duration, counter period, perturbation strength or density at a time, then test interactions between the important factors.
- **Hours 5–8.** Take the strongest failure and the strongest success into matched longer runs. Check whether the same tag still defines a clock and a mobile object. Test one minimal revision per diagnosed failure, together with the unchanged baseline. Preserve all failed controls.
- **Hours 8–10.** Freeze the most promising common configuration. Use new directions, message phases, speeds and sources. A revision selected on these data requires fresh validation. If no configuration passes, document the incompatible requirements.
- **Hours 10–12.** Reproduce key runs, audit the independent observations, and revise the article around the strongest supported causal claim. Use remaining time for a falsification test with an explicit alternative prediction.

## Common evidence rules

Report both cumulative and late-window errors against larger boxes or a causal reference. Require the estimated boundary and discretization errors to be materially below the claimed effect. A provisional target for attribution is each below one tenth of the effect. For a null result state an upper bound at the attained precision. Unresolved numerical effects do not count as physical effects.

The unit of replication is an independently prepared trajectory or source. Multiple readings from a trajectory are a time series. Use paired comparisons, independent seeds for random backgrounds and separate uncertainties for detector noise, preparation, size and resolution. Exact symmetries are stronger than repeated numerical agreement.

For the final joint test, record the full transition rule, grid and period, initial states, source, clock and energy conventions, launch calibration, held-out inputs, measurement window and rejection reasons. Preserve sufficient raw measurements to reproduce every reported figure. Keep local storage bounded by saving projections and selected checkpoints. Do not sustain GPU load with duplicate jobs lacking a scientific purpose.
