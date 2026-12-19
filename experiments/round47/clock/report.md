# How long do two clock readings remain meaningful?

The two rates agree closely early on. Later the tag grows away from the packet center, and its central signal can approach zero. By time 960 the apparent difference between clock rates depends strongly on how often the same trajectory is sampled. **The late fitted rate difference is unreliable as evidence against universal slowing.** The loss of spatial concentration is a separate, reproducible failure.

## Full field, matched rest and moving launches

Use the real-field model and launch of [the axial test](../../round44/axial/report.md). A site has coordinates x, y of period m, residue r of period 5, and axial position w on a circle of length L at spacing $h=1/s$. An X step increases x and a Y step increases y while adding x to r. With the corresponding inverse links define the transverse graph Laplacian in the negative-semidefinite convention. The centered second time difference equals

$$
\Delta_{XY}u+\Delta_{W,h}u-(1-a\log u^2)u,\qquad a=0.1.
$$

One tick is $0.2/s$. The logarithm uses a squared-amplitude floor of $10^{-100}$. No mode projection occurs. To prepare two frames set $B=2\pi/5$, $b=\sqrt{a^2+B^2/4}$, $F=\sqrt{1+2b+a}$, $\gamma=1/\sqrt{1-v^2}$, $W=\gamma(w-vt)$, $T=\gamma(t-vw)$ and $R^2=x^2+y^2$. Use

$$
u=e^{-a(R^2+W^2)/2} f(T)+\epsilon e^{-(bR^2+aW^2)/2}\cos(Br+FT-Bxy/2),
$$

where $f''=(a\log f^2-1.3)f$, $f(0)=1$ and $f'(0)=0$. Rest and moving launches use $v=0,0.4$ respectively. The main tag amplitude is 0.01.

At the circular energy centroid interpolate through four neighboring axial samples on the line $x=y=0$. The weight combines squared centered velocity, $(1.1-a\log u^2)u^2$, and one half the sum of squared differences to all six neighbors with axial weight $s^2$. Fit the unwrapped phase of the residue average of $u-i\dot u/\sqrt{1.3}$ and that of the first residue Fourier coefficient of u. Divide each moving slope by its stationary counterpart. Call the resulting ratios C and D. The differential is $D/C-1$. The common prediction P averages $\sqrt{1-v_j^2}$ using successive centroid speeds and unit continuum wave speed. No Lorentz relation is imposed during evolution.

## Early agreement, late loss of concentration

The tag weight is the sum of squared deviations of field and centered velocity from their respective residue means. This is a diagnostic, with no separate conservation law. Measure its fraction inside a sphere of radius five around the energy centroid. For $m=20,L=481,s=4$ the windows starting at zero give the following results.

| End time | Carrier error C/P−1 | Tag error D/P−1 | Differential | Minimum moving fraction | Minimum rest fraction |
|---:|---:|---:|---:|---:|---:|
| 120 | −0.0175% | −0.0286% | −0.0112% | 96.16% | 95.47% |
| 240 | −0.0220% | −0.0279% | −0.00587% | 96.16% | 95.33% |
| 480 | −0.0224% | −0.0268% | −0.00443% | 87.27% | 62.89% |
| 960 | −0.0255% | +4.19% | +4.21% | 18.76% | 16.45% |

The last row is a diagnostic of the failed readout. The local tag magnitude normalized to its launch value falls to about 0.063 in motion, and a wrapped phase increment exceeds three radians. With $m=20,L=241,s=4$ sampling every unit gives an apparent differential of +4.21% through 960. Sampling **the same histories** every 0.2 units gives +6.85%. Even that faster readout can pass near a zero and is not a reference truth.

At unit sampling intervals, first crossing below half the tag weight inside the sphere occurs at times 522 and 624 for rest and moving launches. Changing L from 481 to 961 leaves both onset times unchanged. Increasing m to 40 gives 514 and 626. Keeping m at 20 while changing s from 4 to 6 gives 503 and 617 at L 481. At s equal to 2 the times are 652 and 673. Thus the loss persists under these controls, although its onset is sensitive to resolution. The half-weight threshold is descriptive. Runs continue as far as 1920, with no assumption that a phase remains a useful clock after localization is lost.

## Where the tag goes

For $m=20,L=241,s=4$ at time 960 the instantaneous tag fractions inside the sphere are 18.30% at rest and 18.98% in motion. A slab spanning the same axial distance, $|w-X|\le5$, with no transverse cutoff contains 97.46% and 98.51%. The packet is spreading primarily in the transverse directions. At the same time total nonuniform weight relative to its initial value has risen by factors of about 520 and 391. A declining share in the sphere need not mean a declining absolute signal.

Project both real field and centered velocity onto the residue pairs ±1 and ±2. Their summed weights reproduce total nonuniform weight by Parseval. More than 99% of that weight is still in the original ±1 pair at time 960 in both launches. Removing the Y twist while keeping the initial field unchanged shifts the growth history substantially. At 480 the ±1 weight at rest is 1.68 times its initial value on the twisted graph and 145 times on the flat graph. The same initial pattern need not match the natural profiles of both graphs.

## Independent tangent test

Evolve the carrier alone and a separate linear perturbation about that evolving carrier. In the derivative equation replace the local coefficient $-1+a\log u^2$ by $-1+a\log u^2+2a$ above the floor and omit the derivative correction below it. Launch the perturbation with the tag pattern alone. Use only the integrated ±1 weight for this test. Its own centroid need not track the background.

For $m=20,L=241,s=4$ and time 960, the tangent amplification factors are 755.18 at rest and 462.58 in motion. The full nonlinear solution with $\epsilon=10^{-5}$ gives 755.14 and 462.57. At time 1200 the resting factors reach about 241,300 while the nonlinear launch with amplitude 0.01 has a factor of about 3,699. This supports a linearized origin for early amplification with later amplitude-dependent dynamics. It does not identify a Floquet instability or establish asymptotic exponential growth.

## Reproducing the tests

Run `python3 run.py` locally with C++17 for offline diagnostics and independent CPU checks. The four cases at L 121 and s of 1 and 2 were replayed through 120 with the earlier CPU solver. Maximum absolute difference across all eight recorded diagnostics was below $1.8\times10^{-11}$. This check does not certify long-time numerical accuracy.

The bundled raw histories allow offline analysis. To generate new histories using a configured SSH alias cloudml, GPU 1 and CUDA nvcc, run the following from this directory. The commands overwrite the named output files. Each script sends only source and cases into a temporary directory removed on exit. GPU reductions can differ at roundoff level.

```sh
bash launch.sh cases.txt > samples.txt
bash launch.sh long.txt > long_samples.txt
bash follow.sh follow.txt > follow_samples.txt
bash modes.sh modes.txt > mode_samples.txt
bash flat.sh modes.txt > flat_samples.txt
bash tangent.sh tangent.txt > tangent_samples.txt
python3 run.py
```

The first seven columns give m, L, s, duration, launch speed, tag amplitude and ticks per time unit. The next is the sample index, at five readings per unit in follow and one elsewhere. Then come centroid, tag centroid offset, energy diagnostic, sphere fraction, carrier phase and magnitude, tag phase and normalized magnitude. The faster run also records nonuniform weight and slab fraction. The last three solvers additionally record ±1, ±2 and total squared weight. The tangent run uses a perturbation-only field in the diagnostic. The scripts use double precision and disable fused multiply-add in CUDA.
