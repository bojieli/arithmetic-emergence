# Can a weak run predict the sign-reversing response?

We saved forecasts (`forecast.sha256`) from the full model at one twentieth strength before running the three new [waveforms](wave.py) at target strength. For the odd part the [20% test](protocol.md) passed on both meshes. Using the same prediction for individual signs left large errors in two cases.

| History | Odd error | Pooled error for both signs | Worst rate error | Maximum age error |
|---|---:|---:|---:|---:|
| Long | 4.41% | 15.69% | 388 ppm | .10172 |
| Reversed | 3.89% | 72.93% | 617 ppm | .10090 |
| Train | 7.04% | 78.24% | 1056 ppm | .15769 |

The h=.5 results include two readings in the relative trajectory norm. The last two columns cover the whole record including differences between clocks. None passed the joint timing thresholds. Raw rows (`results.txt`) include both grids in table order after the history and spacing. Run sh replay.sh for saved data or sh replay.sh full for new runs. The [next test](../../round1266/quadratic/report.md) adds the part shared by opposite signs.
