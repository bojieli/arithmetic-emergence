# Slower vacuum cycles help one preparation more than the other

**No tested duration restored 500 ppm timing after the return.** The two-mode ground candidate's maximum final age error dropped from .1233 to .0257 as the ramp increased from 24 to 224. Its peak rate error fell to 574 ppm at 192 and rose to 594 ppm at 224. For the Gaussian launch the best final age accuracy occurred near 96. Rate errors rose again on the slowest ramp. Both clocks remained visible and sufficiently concentrated.

## Controlled change

The [protocol](protocol.md) and checksums (`freeze.sha256`) freeze the duration sweep. Use [R1244](../../round1244/cycle/protocol.md)'s 25-component original smooth radial equations, B=.95, first radial site, half-unit records, h=1,.5,.25 and time step h/4. The [R1240](../../round1240/ground/protocol.md) profile approximates a ground state in a weak-field envelope calculation. The second launch has Gaussian width 16, amplitude .08 in each mode and its leading Poisson mean. Neither is assumed to be a stationary nonlinear solution. Each has its own undriven history to 928 on the same mesh.

For quintic smooth step S, set f(t)=S((t−112)/d)−S((t−368)/d). The free radial input produces central scalar 1+b f(t), b=±.02. Use the same incoming-wave Cauchy construction as [R1241](../../round1241/scalar/report.md), with no change inside radius 109. The ramp centers are separated by 256. Equivalently f is the convolution of a length-256 rectangle with a unit-integral transition derivative supported on [0,d]. Thus the ideal final offset is b×256=±5.12 for every d. Increasing d slows both edges, delays the center of the complete cycle and shortens the full-height plateau to 256−d. The phase of the evolving clock at each edge can change.

The two projections q are the complex ordinary and central mode coefficients. Use −arg q for the raw reading and −arg[(q+i q̇/m)/2] for the positive-frequency estimate, with fixed vacuum masses from R1244. Invert each matching rest phase by monotone interpolation. Compare with the prescribed empty scalar integral, and compare the two ages directly. All projection amplitudes exceeded .05 of launch and all sampled phase turns lay between zero and π. For each readout the pass criterion requires every individual and differential timing error ≤500 ppm on endpoint pairs separated by ≥32 predicted time units, each final age error ≤.05, and radius-24 energy fractions ≥.5 of both launch and current nonneutral energy.

Let R=368+d, the central return. The primary timing window is [R+16,R+304], with exactly the same time since return for all ramps. Ages are cumulative errors from launch at R+304. Runs extend through 896, so all durations can also be scored on common laboratory windows. Duration 96 in the primary window reproduces R1244's [480,768]. The driven projection, derivative, aperture and nonneutral energy columns through 768 agree with its archives within 1.1×10⁻¹². See replication (`replicate.txt`).

## Timing and cumulative age

Fine-grid maxima over both signs. Each entry is the largest absolute interval error including the pair in ppm, followed by the largest absolute individual endpoint age error in simulation time units.

| Ramp | Ground positive | Ground raw | Gaussian positive | Gaussian raw |
|---:|---:|---:|---:|---:|
| 24 | 776 / .1233 | 1200 / .1241 | 752 / .0250 | 1286 / .0268 |
| 48 | 758 / .1059 | 1078 / .1117 | 641 / .0178 | 1220 / .0143 |
| 96 | 675 / .0885 | 1027 / .0923 | 638 / .0157 | 1096 / .0173 |
| 144 | 601 / .0632 | 955 / .0661 | 650 / .0185 | 1045 / .0176 |
| 192 | 574 / .0342 | 901 / .0344 | 633 / .0227 | 1159 / .0252 |
| 224 | 594 / .0257 | 833 / .0252 | 733 / .0338 | 1649 / .0421 |

Among all 72 driven cases even the smallest positive readout peak was 548.12 ppm for the ground candidate or 557.83 ppm for the Gaussian. Every case also failed the complete launch-to-R+304 rate test. The smallest retention fractions across all those records were .520 and .752 respectively, with matched rest minima .540 and .777. Retention passes .5 throughout. The full scores (`scores.csv`) include every sign, grid, projection, window and energy fraction.

The worst ground positive error on the 224 ramp comes from the central mode. For positive and negative cycles respectively, the two peaks are 338/594 and 397/591 ppm and the pair peaks are 404 and 419 ppm. For the Gaussian the pair errors are 724 and 733 ppm, higher than either individual peak for both signs. Improving one mode alone cannot guarantee a transferable dual clock. At the two finest spacings ground positive peaks for d=192 are 577.47 and 574.19 ppm and for d=224 they are 593.85 and 593.79 ppm. Gaussian positive peaks at d=224 are 735.50 and 732.69. The failure remains under refinement. Summary (`summary.txt`) includes coarse results.

## Why the choice of comparison matters

At the instant of return ground positive worst age errors are only .0110 at d=24 and .0121 at d=224. Most of the endpoint improvement concerns what happens **after** return. Taking half the difference of positive and negative cycle residuals at R+304, the maximum over modes drops from .1166 to .0186 while the sign-even part changes from .0067 to .0072. The two readings can drift together even after the incident scalar is back at baseline. An early pass is also possible. Gaussian d=144 has a worst 456 ppm over [R+16,R+160] but 627 ppm in the next 144 units.

On common laboratory times [608,896] the ground positive peak drops from 672 to 594 ppm and the Gaussian rises from 584 to 733 ppm between durations 24 and 224. At **fixed time 896**, Gaussian positive endpoint error drops from .0616 to .0338, reversing the equal-elapsed comparison. It also drops from .0241 to .0154 at fixed time 768. The ground improvement survives either convention. Additional diagnostic (`compare.txt`) lists worst absolute errors at R, R+16, R+304, 768 and 896 followed by cycle-odd and cycle-even components at R+304. These checks identify sensitivity to the observation window and internal evolution. They do not separate mode conversion from phase sampling or radiation.

A slow single ramp and a complete cycle are different tests. [R1241](../../round1241/scalar/report.md) scored a stationary plateau, whereas the present change includes the second edge and extended subsequent evolution. An adiabatic limit with both ramps arbitrarily slow would require increasing their separation as well. The present fixed-area sweep cannot establish that limit.

## Replay

Run sh replay.sh in this directory to regenerate the scoring and checks from saved records. This passed locally. Add full to run [all 78 evolutions](generate.py) via the unmodified R1244 C++ solver. Python uses NumPy and SciPy in the project environment. The temporary executable and inputs are deleted automatically. The experiment occupies about 22 MB.
