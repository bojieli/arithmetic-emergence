# Projected power understates energy localization

The original 136 columns are identical in all four runs. The maximum global energy drift is .0093% across the five samples. All core values below are t=240 relative to launch in the moving aperture.

| W kick | R40 power | R40 energy | R65 energy | Fraction of global energy outside R65 at 240 |
|---|---:|---:|---:|---:|
| Rest | .99989 | .99993 | 1.00001 | .00450 |
| .25 | .92023 | .99744 | .99708 | .00706 |
| .40 | .83006 | .98716 | .98812 | .01554 |
| .48 | .78150 | .97729 | .98006 | .02330 |

At .48 the R40 kinetic contribution grows from 1.914 to 2.535 and the potential drops from 1.888 to 1.478. Even globally, projected intensity falls to .797 of its initial value. From 60 to 240 R40 energy retains .9930. The fraction outside R65 grows from .00353 to .02330. There is real redistribution and a small loss from the moving aperture. The original .90 projected power criterion still fails on .40 and .48.

The [quadrature](energy.cuh) uses the graph energy consistent with the simulated force, centered velocity and continuum radial gradients. It approximates the energy in a finite region and includes the neutral field. It cannot alone distinguish a moving bound object from slowly separating wave packets. [Protocol](protocol.md), scores (`latest.log`), [other profiles](../../round853/energy/protocol.md) and [longer flight](../../round854/flight/protocol.md).
