# A common speed passes the joint test, with a measurable profile dependence

All 14 new histories and seven W controls were scored. With the independent neutral speed .713625356 at h=.02, all six comparisons pass the three criteria of the [protocol](protocol.md). The inputs still use a prescribed balanced arrangement, an approximate Lorentz boost, transverse speed .71276819, axial symmetry, a supplied tracker and imposed signed gradients. These measurements do not test gravitational sourcing.

| Profile | Launch | Rate error ×10⁶ | Acceleration error | Phase response error |
|---|---:|---:|---:|---:|
| W | .30 | −15.9 | −.207% | −1.277% |
| W | .50 | +104.0 | −.182% | −1.996% |
| M | .30 | +10.6 | +1.376% | −1.031% |
| M | .50 | +139.1 | +1.170% | −.553% |
| P | .30 | −13.9 | +1.265% | −1.017% |
| P | .50 | +22.1 | +.907% | −.618% |

The primary window is 40–200. The 60–180 window retains all six passes with larger maximum discrepancies .000712, 1.425% and 3.665%. At zero gradient the moving R40 projected power ratios at t=240 span .99989–1.00146. Full output (`latest.log`).

## How well is the speed identified?

Inverting the three individual tolerances leaves a simultaneous speed interval .711637–.718573 on 40–200 and .711792–.718478 on 60–180. These are deterministic tolerance intervals. They include both the axial prediction and the transverse input. Acceleration sets both bounds. The phase response alone has little resolving power. Inverting the central acceleration estimate at launch .30 gives .71295 for W against .71808 for M and .71772 for P. The signs and ordering persist in the narrower window. This systematic difference deserves a radial resolution and detector test before interpreting it as a physical effect. [Calculation](limits.py) and output (`limits.log`).
