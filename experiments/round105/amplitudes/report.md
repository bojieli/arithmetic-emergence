# Two similar final signals can have different causes

We repeat the undamped [round 103](../../round103/periodic/report.md) packet at initial amplitudes 50, 60, 70, 80 and 100. All have width 9.5 and axial phase increment .16 per site. The same 500×500×1000 periodic grid with five counters evolves for T=2892.8. The [protocol](protocol.md) asks separately whether a stronger launch makes the second harmonic appear sooner, raises its final contrast, and reduces the final first-harmonic action in the moving core.

## Action balance

The moving cylinder of radius and half-length 19 contains 97.71% of initial total first-harmonic action at launch. At the last observation amplitudes 50 and 80 have remarkably similar enclosed action, 13.85% and 14.08% of the initial total. The [exact signed action balance](../../round96/core/methods.md) gives very different histories.

* At amplitude 50, net transport out of the cylinder accounts for 83.08% of initial action and the nonlinear term removes 0.79%.
* At amplitude 80, net outward transport accounts for 31.27% and the nonlinear term removes 52.36%.

![First-harmonic action remaining, transported and removed by the nonlinear source](amplitude.svg)

Amplitude 60 leaves 69.79% in the core, more than any of the other sampled amplitudes. This does not establish an optimum. At T=2892.8 its central signal is only 58.27% of launch. Its RMS transverse and axial widths are 2.09 and 3.60 times their launch values. Its final-quarter speed is .17068 compared with a weak prediction of .21112. Updating the weak dispersion formula with the measured phase gradient gives .17141.

The [phase correction](../../round99/long/phase.md) was applied retrospectively to all five amplitudes. None passes both .98 minimum correlation and .20 maximum fixed-scale residual over the final quarter. The amplitude-60 packet comes closest with .97925 and .20666. A near miss of these arbitrary tolerances should be distinguished from an exact statement of stability.

## Three orderings

A sustained second-harmonic crossing requires 32 consecutive observations with contrast above 5% of the initial total. No such crossing occurred for 50 or 60. Among the remaining three, launch 70 crossed at T=2416, 80 at T=1971.2 and 100 at T=2070.4. The last reversal exceeds the protocol's 51.2-unit closeness interval. Earlier onset with increasing amplitude fails as a general rule on this grid.

The final second-harmonic fractions rise in order from .00086 to .00347, .13938, .18308 and .20039. This ordering holds in the five samples, although the first difference is smaller than .01. The final first-harmonic core fractions are .13845, .69787, .39723, .14077 and .18661, so their proposed ordering also fails. In the final quarter of the amplitude-80 run both counter harmonics' nonlinear action sources are negative. A large final second-harmonic contrast is compatible with ongoing loss from both signed actions.

The results distinguish concentration, transport and internal changes. [Round 104](../../round104/volume/report.md) demonstrates material dependence on box size at amplitude 70. A new grid can move a crossing time or change the ordering. No critical amplitude or infinite-volume particle lifetime follows from these five observations.

Run sh replay.sh with Python 3 and shasum to check all inputs and recompute the analysis, phase correction and figure. The amplitude-70 data are the held reference in round 103.
