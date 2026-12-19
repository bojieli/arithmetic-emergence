# Two-way scalar transfer

Project the isolated receiver scalar onto the dipole about the W source by spherical integration. Evolve the first-order source response, project the scattered scalar back onto the spherical mean about the receiver, then evolve the receiver tangent and measure central phase age. This calculation allows both bodies to deform. It retains a single return and omits other transferred channels. Rates below are one-way M−W prediction minus observed M−W in ppm.

| Separation | 660–720 measured discrepancy | Dipole prediction | Remaining after dipole and scalar monopole |
|---|---:|---:|---:|
|200|13.980|13.033|.988|
|240|3.512|3.952|−.280|
|300|−.255|.000|−.255|

These are retrospective checks with the endpoint calibration corrected. Removing the last eight observations gives remainders 1.144, −.206, −.308. The D300 data end before the expected return. Rescoring (`earlier.log`). On the broader 480–720 window at D200 the dipole predicts 7.06 ppm, versus 8.25 ppm observed. Averaging the five source shifts in R899 gives 7.93 ppm observed. The distinction between the phase-dependent part and the shared error motivates separate interventions.

The prospective [predictions](protocol.md) change by less than .013 ppm across the tested grid and step choices at D200. The integrated field alone predicts 11.315 versus 11.472 ppm with finite receiver response. Numerical checks (`prediction.log`). R910 and R912 suppress odd or even interactions to test attribution. These artificial interventions use reflected sites and are unsuitable for estimating signal speed.

## Completed three-distance comparison

All three absolute errors are under 1.2 ppm and pooled RMS falls from 8.625 to .825 ppm. D300 measured 3.561 against 4.294 predicted. Score (`latest.log`) and [interpretation](../../round902/roundtrip/report.md).
