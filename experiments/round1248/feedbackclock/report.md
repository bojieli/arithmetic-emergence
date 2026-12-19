# Scalar feedback alone leaves a clock error after return

**None of the 12 driven cases passes both timing and age criteria.** The [R1247 reduction](../../round1247/release/report.md) keeps the two oscillations concentrated, and reduces the worst post-return rate error of the ground candidate from 680 to 515 ppm. The residual age error remains large. The Gaussian preparation has a worse peak error over the complete history than in [R1244](../../round1244/cycle/protocol.md). Either preparation can therefore show a return error without the extra nonlinear mode couplings of the original theory.

## Matched comparison

Follow the [frozen protocol](protocol.md). Initialize the same ground candidate and width-16 Gaussian, including the same mean depression and the initial neutral shell in both field and velocity. The empty central vacuum changes by ±.02 over time 112–208, stays constant until 368 and returns by 464, with quintic smooth steps. The predicted final offset from lab time is ±5.12. Only the interaction changes. With X=ρ+y and zero label mean for y, keep the potential ρ²〈y M y〉/2. This gives

    y_tt = .95 Δy − ρ² M y
    ρ_tt = .95 Δρ − ρ 〈y M y〉.

The restoring term and scalar source remain reciprocal. Terms of degree three and four in y are removed. The [simulator](simulate.py) carries ρ in a separate radial array and initializes its momentum from the full mean of the launch velocities. The extra common component in the oscillation array evolves freely and cancels from modal and nonneutral measurements. The inherited core column includes this inert component and is excluded from the tests.

Use h=1 and .5 at dt=h/4 plus h=1 at dt=h/8. For each preparation and mesh, use a separately evolved reduced rest clock through time 800. The unchanged [R1244 scoring code](score.py) uses first-site phases sampled every .5, with positive-frequency projection (q+i q̇/m)/2 and a raw q control. Each phase is calibrated by inversion of its matched rest history. For every endpoint pair with predicted duration at least 32, require both individual rates and their difference to agree within 500 ppm of the prescribed time increment. Require final individual age errors ≤.05, nonneutral radius-24 retention ≥.5 against both initial and instantaneous denominators, amplitude above .05 of launch and positive turns below π.

## Results

Worst absolute errors over signs and the three discretizations, comparing the same grids in each model. The post-return window is 480–768. Full history is 0–768.

| Preparation | Model | Positive full ppm | Positive post ppm | Raw post ppm | Positive final age error |
|---|---|---:|---:|---:|---:|
| Ground | Original | 680.41 | 680.41 | 1053.51 | .08950 |
| Ground | Feedback | 515.48 | 515.48 | 518.26 | .09220 |
| Gaussian | Original | 644.20 | 644.20 | 1122.31 | .01822 |
| Gaussian | Feedback | 738.38 | 635.81 | 637.52 | .05229 |

At h=.5 the positive pulse on the ground profile passes the rate test at 489.26 ppm. Its final ordinary and central age errors are −.07435 and −.03891. The negative pulse gives 511.45 ppm with +.09146 and +.05686. The unresolved ground rate error comes from an individual clock. The worst post-return pair error is only 160.78 ppm. The Gaussian on that grid yields 519.01 ppm for the positive pulse and 629.56 ppm for the negative pulse. Both Gaussian endpoint ages meet .05 on this grid. The worst coarse negative age error .05229 exceeds .05 narrowly, so the Gaussian age failure alone is grid sensitive. Halving the step at h=1 changes the four positive-projection post-return peaks by less than .1 ppm.

Both reduced launches passed readability and localization. Minimum retention across denominators and records was .57345 for ground and .76611 for Gaussian. Relative total energy drift was below 1.02×10⁻⁶ overall and 6.4×10⁻⁸ at h=.5. Using the [rest-normalized measured local mean](measured.py) as a secondary time reference increased the worst post-return positive errors to 1473 and 2623 ppm. This mean includes the core's scalar response.

Removing the higher couplings narrows the gap between raw and positive projections. Retention and timing remain distinct. These finite-duration spherical tests do not identify a unique cause of the remaining error, exclude better stationary preparations or determine the continuum limit to ppm precision.

## Checks and replay

The comparison log (`check.txt`) confirms identical initial central channels and projected velocities to R1244. Undriven channels, mean and nonneutral totals and apertures match R1247 through 768 within 1.1×10⁻¹². Extending the rest domain to accommodate time 800 adds a constant tail energy of approximately .0000533 or .0000694 to the ground and Gaussian totals. After subtracting initial energy the difference is below 1.1×10⁻¹². No tail adjustment was made to the clock scores.

Run sh replay.sh to rescore the archived measurements and verify checksums, or sh replay.sh full to repeat all 18 local evolutions. Saved-record replay passed. See scores (`scores.csv`), measured diagnostic (`measured.csv`) and window summary (`summary.txt`).
