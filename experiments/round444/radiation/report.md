# R444 • Radial escape under the original interaction

**Resolved net outward energy transfer, with substantial energy still localized.** These are 25-component spherical evolutions of the R406 revised-rule rotating starts. No pin, box return, noise or charge threshold is used to define energy. Results apply to this specific preparation, including its nonlinear readjustment. The two starts are not stationary orig solutions.

## Initial decision and controls

From t=1000 to 4000, the orig J44 start transferred 3.22% of initial grid energy outward through r=100 on the fine mesh (h=.25, dt=.05). It passes the 1% criterion. J38 transferred 0.422%, below the protocol cutoff. For J44 at h=.5, dt=.1 the result was 3.61%, changing to 3.22% on time refinement alone. The analogous J38 pair was 0.483% and 0.422%. All matched rev magnitudes are below 0.0001%. Signed integrated flux and the energy decrease inside r=100 agree to better than 0.002% of initial grid energy. See results.txt.

A calibrated layer damps velocity with coefficient 0.5[(r−edge)/200]³ beyond the edge. Damping is split symmetrically around velocity Verlet. The outer two fixed points retain the initial scalar 1/r tail. R406 radial fields are u=r(X−1), v=∂tu. Signed outward flux is −4π〈v(∂ru−u/r)〉, integrated by trapezoids every step. Simpson integration includes kinetic, physical gradient and potential. Global energy plus cumulative damping work is checked separately.

Free Gaussian packet tests with m=0,.36 and k=.15,.7 used the same layer. Peak E100 recovery from its running minimum after 500 through 1200 was ≤2.2×10⁻⁶ of initial E100, versus 11.5–100% for reflecting controls. For the slowest massive packet the 5000-time recovery was 6.3×10⁻⁶ versus 37.3% reflecting. A dispersive slow tail remained. These checks do not calibrate arbitrary evanescent fields or every near-threshold wave.

## Extended observation through t=20000

Signed integrated flux from t=1000 through 20000 divided by initial energy inside the simulation domain, in percent.

| rule | h | dt | edge | J38 | J44 |
|---|---:|---:|---:|---:|---:|
| orig | .5 | .05 | 200 | 1.833 | 16.451 |
| orig | .25 | .05 | 200 | 1.833 | 16.451 |
| orig | .5 | .025 | 200 | 1.771 | 16.234 |
| orig | .5 | .05 | 400 | 1.733 | 17.408 |
| orig | .5 | .05 | 800 | 1.738 | 17.373 |
| rev | .5 | .05 | 200 | −0.0000063 | −0.0000043 |

At edge 800 the mean E25 over 1000–2000 and 19000–20000 changed from 10.507 to 10.251 for J38 and 12.727 to 8.850 for J44. The corresponding E100 changed from 15.539 to 15.298 and 17.709 to 14.815. Windows are descriptive. The two starts show quite different energy transfer even though both remain concentrated. The integrated flux quantifies energy outside one radius and can include changing exterior binding energy. A lifetime or eventual dissolution cannot be deduced here.

## Independent test of R447

With V=Vrev+ε(Vorig−Vrev), project v and ∂ru−u/r at a fixed radius onto √2 cos(2πz/5), √2 sin(2πz/5), and Fourier analyze each quadrature at 2ω. Use a Hann taper, normalize by summed weights, and take twice the real part of the negative cross power with 4π/5 times the sum over x. This isolates coherent power in the first pair. Frequencies are fixed by the initial profiles.

| ε=.01 | R447 predicted P₂/ε² coefficient | r=100, h=.25 dt=.05, t=1000–4000 | r=200, h=.5 dt=.025, t=1000–8000 |
|---|---:|---:|---:|
| J38 | 1.7934×10⁻⁷ | 1.9999×10⁻⁷ | 1.79016×10⁻⁷ |
| J44 | 4.70794×10⁻⁵ | 4.7105×10⁻⁵ | 4.69557×10⁻⁵ |

Both distant results agree within 0.3%. The short-window J38 discrepancy motivated the larger check. Several parameters changed together there. The result tests the perturbative coefficient only. At full breaking the branch response is nonlinear.

## Replay

The local data/runs.tar.gz holds all T≤20000 and probe/calibration logs plus the two profiles. Extract into a scratch directory and run score.py there with NumPy. For evolution on cloudml3 in /public-tools/r444 run sh job.sh, sh extra.sh and sh challenge.sh sequentially, then python3 score.py. The challenge changes grid extent in the initialization files. Restart from job.sh to rerun the short sequence. R406/lift/evolve.cpp is the original force and stencil. Extra T=100000 runs use python3 late.py after challenge.

## 100000-unit follow-up

All eight orig continuations completed, from the same initial conditions. See late_results.txt for the five successive 20000-unit intervals, data/late.tar.gz for source logs, and late_score.py. With h=.5, dt in {.025,.05} and edge in {400,800}, J38's final mean E25 lies in 8.717–8.754 and J44's in 6.621–7.528. Both remain highly concentrated. The net flux from t=80000 to 100000 is 0.467–0.660% of initial E for J38. J44's flux ranges from −0.103% to 1.183%, changing sign under refinement. Neither passes the predeclared plateau criterion. The positive J38 result excludes a constant settled E100 at this sensitivity and duration. J44's late rate is unresolved. Cumulative energy through 100 over all 100000 units is roughly 8% for J38 and 25–29% for J44. These quantities are distinct from charge violation.

R458 identified a small free-control origin mismatch because the Gaussian at r=0 was tiny but nonzero. The nonlinear runs always used u(0)=0. Repeating the free checks with exact u(0)=0 reproduces the stated reflection bounds (recal.sh, recal.txt).
