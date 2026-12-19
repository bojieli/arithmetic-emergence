# Measuring velocity against a simulated clock

We replaced R248’s homogeneous phase calibration and supplied local bias by an independent phase measurement in the standing wave. A probe at the endpoint compares its phase at times four ticks before and after the nominal readout. The velocity uses this measured frequency relative to the same reference in vacuum. Grid-length units stay fixed.

For the first charged carrier at .8c the full interaction gave a normalized response of +.35720 using either a smooth neutral wave or the first charged rest clock. With the blended interaction the neutral reference gave +.35484 and the charged clock gave +.98330. The distinction has a precise origin in the two continuum Hamiltonians. Both terms in the full dispersion shift together. In the blended case the shift remains in the rest-frequency term alone. Consequently the neutral phase velocity stays fixed to leading order while the charged rest frequency changes.

Across the smooth modes all 160 velocity predictions agreed within .000199. At .8c or faster the minimum predicted-class separation observed under the blend was .62845. The 160 within-class comparisons, including all pairs of smooth full-law clocks, differed by less than .000032. Calibration depends on wavelength. With 25 sites per neutral wavelength the same full-law response became +.22357 and with 50 sites it was +.31875. All 80 fixed-wavelength predictions agreed within .000204. These figures are for refinement 128 and wavelength 10240 of the grating.

Averaging over two reference periods is material. Raw phase rates missed the .001 criterion in eight of twelve settings. The averaged rates all passed to .000041. Independently, the smaller nonlinear five-counter evolution reproduced all 64 complex sideband measurements within 7.10×10⁻⁷ on the prescribed scale and all 32 centered rate changes within 5.25×10⁻⁷.

These are phase references on fixed planes in separate probe preparations. They do not demonstrate the existence of transported clocks, solid measuring rods or inertial observers. In particular, a coordinate speed and a massive rest-clock frequency can respond differently even in a conformal metric. A test of local velocity in such a metric also needs a local length standard.

Run `sh replay.sh` to recalculate modal forecasts and scores. Run `sh direct_replay.sh` to recompute the nonlinear control with C++17. The copied R248 current data are in transport.json. R248 provides a separate replay for those records.
