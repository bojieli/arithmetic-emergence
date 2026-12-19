# Time rescaling predicts drift better than waveform

Section 7 distinguishes history dependence from a change in rate. At h=1, dt=.125 all 32 reference checks matched exactly. Across seven nonreference widths, the median common peak error falls from 65.23% at fixed time to 5.83% at scaled time. All seven scaled errors fall below 10%. The scaled differential errors are larger on all seven, ranging from 101% to 217% of their own peaks. Small differential signals amplify this percentage.

A straight line based on the reference shift at 4800 has median common error 3.16%. After detrending, adding the reference waveform worsens the peak error on all seven. At 1.375 and 1.5 the within-width weak-pair common errors are only .0665% and .0405%, using the full histories. Interpolation and sign reconstruction reproduce synthetic linear histories with odd and even amplitude terms to below 1e−12 at widths 1.125, 1.25 and 1.5.

A stable average rate can explain much of the transfer. R1459 tests whether a short local calibration forecasts the remaining time. This first grid uses one direction. No physical gates change.
