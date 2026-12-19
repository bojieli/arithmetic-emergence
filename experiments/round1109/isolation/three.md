# Untested .3 forecasts before any isolated GPU results

Use three.cpp and three.py to infer isolated outcomes from R1103 tr/tm/tmatch and R1107 ax3 with no change to the .2 predictor except speed, contracted axial width, and finite comparison geometry. The proxy uses h=8, dt=2. A future isolated .3 comparison should use R4800, z=±6000 or larger so that a wave from radius 600 cannot return from the wall before t=8000. The scalar proxy uses z=±5600, for which travel distance via the nearest endcap to the nominal track still exceeds 8,000 at speed one. Use the same inverse receiver and proper window lower threshold 1,000.

| Moving launch | Isolated slope ppm | Maximum inverse ppm |
|---|---:|---:|
| Original | −1,219 | 3,084 |
| Amplitude | +214 | 573 |
| Axial | +47 | 27 |

Allow ±20 ppm on slopes, ±75 on inverse maxima. Specifically predict that the amplitude adjustment at .3 fails the isolated ≤500 ppm maximum despite the 398 ppm finite-box pass. Axial should comfortably pass. These are conditional forecasts from finite data, not simulated isolated trajectories.
