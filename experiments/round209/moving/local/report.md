# A local clock can stay concentrated and still mistime the interval

This follow-up uses the same lattice law and preparations as the global R209 report. We locate a candidate for the moving center from the complex relation ∂wU+(v/c²)∂tU=0 at the first observation. For a boosted radial clock on infinite space this relation is true at the center. It makes the estimator sensitive to the target physics. A fixed straight line extrapolated from that observation is used throughout. The receiver knows the laboratory axis and a centered aperture. It receives no velocity or family label. The primary version has simultaneous access to projected complex field and canonical momentum. [The protocol](protocol.md) includes peak and fixed-origin controls.

## Direct lattice tests

An endpoint pass requires a delay ratio within 5% of one, maximum absolute timing error below 1% of terminal predicted age, monotone age increments and a timelike path. For a joint pass, stationary and moving radius-four spheres must each retain strictly more than half of both canonical intensity and signed charge throughout the 100 samples. A separate count assesses the stricter 5% relative test at each noninitial duration.

| Active family and grid | Trials | Endpoint passes | Delay ratio | Relative passes out of 99 | Minimum paired fraction |
|---|---:|---:|---:|---:|---:|
| Boost d2 L90 and L120 | 8 | 0 | 1.05805–1.05942 | 2–5 | .56668 |
| Translation d2 L90 and L120 | 8 | 0 | 1.17697–1.18276 | 0 | .56668 |
| Boost d4 L60 | 2 | 2 | 1.01565–1.01619 | 98–99 | .55714 |
| Translation d4 L60 | 2 | 0 | 1.14354–1.14710 | 0 | .55714 |

These use the original phase-aligned local detector and γ=.032. The coarse labels include the .275 and reversed .20 holdouts. The finer active box includes .20 and .35 only. Rest runs are matched within each grid and coupling. The translated launches retain a localized signal yet fail the timing test. The enclosure measure is specific to these observables. A signed charge fraction is not a probability or an energy fraction.

At fixed L60 with feedback removed the exact free magnetic evolution gives the following results. Spatial and temporal spacing are both .2/d.

| d | Boost .20 ratio | Checks | Boost .35 ratio | Checks |
|---|---:|---:|---:|---:|
| 2 | 1.059613 | 43 | 1.059713 | 5 |
| 4 | 1.015649 | 98 | 1.016192 | 99 |
| 8 | 1.002090 | 71 | 1.003996 | 99 |

A more accurate endpoint can coexist with fewer successful relative checks. Changing the period to L120 at d8 brings both boosts to 99/99. Feedback shifts either d4 L60 ratio by less than 5×10⁻⁷. This comparison separates a discretization effect from the small effect of feedback at these amplitudes. It provides no bound for arbitrary modulation, amplitudes, times or lattice volumes.

## Assumptions of the receiver

* [Unknown constant gain](phase.md). With the measured initial derivative H and a two-unit stationary age bracket, the eight d2 boosts still fail at the endpoint. Their relative counts change to 40–79 of 99. The d4 boosts retain 98 and 99. Initial age and absolute phase assumptions matter particularly for short elapsed times.
* [Derivative checks](covector.md). The d4 active boosts meet all three canonical derivative tolerances at 51 and 100 of 100 observations. The d2 active boosts do so at 25–43. At d8 L120 without feedback, all four boosts pass all 100 observations. The derivative check is more demanding than terminal timing.
* [Delayed receiver](causal.md). The primary finite-speed version measures displacement only, with ideal external wires and a common recording delay. At d4 L60 the active boosts give 77 and 89 of 89 relative passes, while both translations give zero. All eight d2 active boosts fail the primary endpoint test. Contrary to the pilot forecast, .35 at d2 L90 did yield a candidate at −2.39345 just inside the permitted ±2.4. Its ratio was 1.05240. Starting the scored interval a unit later lets all eight d2 boosts pass at the endpoint despite only 18–21 of 79 relative checks. It also admits four of eight d2 and one of two d4 translated endpoints. The later version is therefore an unreliable discriminator.
* [Synthetic measurement noise](noise.md). The d4 boost .20 already misses one check without noise. At relative RMS 10⁻⁴ the primary stencil passes the endpoint in 256/256 trials, and all durations in only 5/256. At .35 those counts are 256 and 155. Separate free-wave tests, branch stability, gain controls and the fitted-path adversary appear in [controls.md](controls.md).

## Verification and scope

All 21 direct d2 aperture runs, including three free checks, reproduce the corresponding full-record charge and signal diagnostics exactly. The five d4 free direct runs agree with exact linear projections within 1.13×10⁻¹³ and sampled unprojected sphere fractions within 5.84×10⁻¹⁴. Across the ten d4 direct runs the aperture's central displacement agrees with the global axis value to relative error under 6×10⁻¹⁶. A transfer interruption of the last d4 translation required repeating that run. Its recovered prefix agreed byte for byte with the repeat.

The full summaries are in audit.json. Run `sh audit.sh free direct active` here after generating the local scores. The [coupled replay](../coupled/README.md) contains a portable 15-record subset. The score and noise commands there regenerate the estimates, including failed controls. Additional displacement and hidden transverse-origin tests use a separate archive under ../blind.
