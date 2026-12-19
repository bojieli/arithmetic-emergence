# Spatial controls for the mixed clock

All six histories are complete and verified. The [protocol](protocol.md) compares the same .01 time step with two distinct grid refinements. The late second-half excess survived each refinement.

For a freely propagating plane in a fixed axial region extending 100 length units on each side of launch, the time integral after t=450 of the largest absolute field error at grid points falls as follows, in μtime.

| Width | h=.04 | h=.02 |
|---|---:|---:|
| 80 | 21.681 | 5.023 |
| 120 | 6.875 | 1.582 |
| 200 | 1.762 | .403 |

Halving the axial spacing reduces the width-80 control below the nominal coarse M excess of 15.54 μtime. The refined width-80 result is 15.424 μtime, above 5.023 and within .035 of the same-step baseline. These estimates cover the sampled free plane and omit interpolation, receiver dynamics and self-field errors. The monitor reproduces the archived .02 step second excesses at all three widths and verifies the simulation sources on each host.

Use sh plane.sh >plane.log and ../../round408/clocks/.venv/bin/python check.py fetch from this directory. Omit fetch to use only local pairs. The script checks remote hashes and all array shapes before installation. See control output (`plane.log`) and progress (`latest.log`).

## Matched histories

At fixed dt=.01 the axial refinement changed the second excess by −.034, +.009 and +.025 μtime at widths 80, 120 and 200, respectively. The latter two refined values are 58.150 and 55.308. Independently refining the radial spacing at width 120 gave 58.265, a change of +.125. All four tests passed the [predefined limits](protocol.md). At widths 120 and 200 the lower and upper bounds on a single correction coefficient are inconsistent. The width-80 case alone still allows a coefficient. These are single refinement checks on a prescribed incident plane.
