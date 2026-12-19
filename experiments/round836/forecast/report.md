# Third distance validates the transient

At D300 the clock difference changed from −8.56 ppm over the first 100 units after nominal arrival to +18.25 ppm over 200–280. The frozen empirical prediction was −7.34 and +18.87. Centering on arrival, the time-shifted prediction gives RMS 255 microtime units versus 2085 for simultaneous comparison. All three detector radii pass the [protocol](protocol.md). Results (`latest.log`)

The independently frozen R843 scalar prediction (`../../round843/response/pred.txt`) gives −8.33 and +17.99 ppm with RMS 113. There is a detectable integrated discrepancy. At 280 the measured differential age since arrival is 675 microtime units versus 916 predicted. Comparison (`comparison.log`) and waveforms (`arrival.svg`). This supports an internal transient driven by the arriving scalar field. It cannot exclude a persistent response on longer intervals.
