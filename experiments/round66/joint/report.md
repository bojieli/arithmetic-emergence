# Measuring a product and a clock in the same field

We used one trajectory per input pair on each slab at N=1500. A reference slab without the inputs supplies a center trajectory. At that location we measure the transversely averaged field in the actual run by linear interpolation. A fit to successive positive-going zero crossings over the last 108 time units gives a period. We compare with a stationary slab receiving the same inputs. Speed is the linear slope of the independently predicted center and the squared continuum speed coefficient is 1.01. Relative error tolerance is 0.1%. Each product uses only simultaneous observations from the corresponding joint field. Blank and reference trials score the physical interpretation.

All 45,000 moving product readings were correct at the 600 consecutive ticks after the second write. The spatial criterion was evaluated over a prespecified 61-tick interval from 240 through 300. It requires a majority of the projected intensity within five units, beating a blank by absolute intensity and twice each of the launch and reflected measurements with separated windows.

- Nominal .25, measured .24144. All clocks passed with relative errors −.080% to −.072%. Fifteen pairs also met the spatial requirement throughout the interval.
- Nominal .35, measured .33270. Only five pairs passed the spatial test throughout. All clocks missed, with errors −.183% to −.177%.
- Nominal .45, measured .41633. No pair passed the spatial test throughout. Clock errors were −.417% to −.410%.

The respective no-write clock errors were −.075%, −.178% and −.413%. In these cases the largest rate discrepancy precedes any need to explain interference from writing. This is a mean-field clock with an externally calibrated position. Shared symmetry relates multiple cases, so the counts are exhaustive within this protocol and cannot serve as independent statistical trials. The arithmetic window and rate-fit window overlap but have different durations. This study does not test continuous phase accuracy or a second clock.

Run python3 run.py to regenerate results.json. Rows prepend nominal speed and mean field to the R63 single format, with mode 5 for the no-input reference. The fixed interval and controls are given in protocol.md.
