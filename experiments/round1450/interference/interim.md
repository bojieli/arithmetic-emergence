# First held-out diagonal phases

The frozen learned-direction predictions on h=1, dt=.125 correctly classified all four unforced diagonal angles at 7500. Only 225° crossed .001, with peak .00103007 versus .00102672 predicted. Always predicting pass scores three of four. The odd relative history error was .00592 at 7500 and .23502 at 15000. Both met the prespecified cutoffs on this grid. All four angles failed at 15000, so a constant failure rule also scored four of four. With the .006 probe the odd errors were .00558 and .23620.

Sections 3 and 7 motivate testing signed histories. The later odd error is close to .25 even though all decisions still match. Opposite injections remove even powers but can leave higher odd harmonics. Wait for the orthogonal direction and refinements before generalizing. No forecasts were changed.

The first grid's unforced orthogonal direction now also has all four angles. All four passed at 7500 and failed by 15000. Odd relative errors were .02731 and .22304 respectively. With the .006 probe they were .02839 and .22647. Every coarse decision matched, but the constant rules also match these orthogonal cases. The signed interpolation comparison in R1493 and R1494 tests whether adding the third harmonic reduces the late error on new angles.
