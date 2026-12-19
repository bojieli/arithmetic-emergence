# Radius-five sign readout at every integer time

All 726 paired readings gave the correct signs at integer times from writing through +120. Both diagonal phase settings dropped below the confidence margin at +100. This recovery used a supplied pilot phase and a known moving center. Four intermediate integration ticks between each observation were still unmeasured here. The follow-up in ../../round58/ticks addresses that gap.

## What was tested

Repeat the six R5 preparations from ../../round56/window, with motion along W, X and the equal X–W diagonal, and phase rotations 0 and π/4. The writing operation adds or subtracts half the first harmonic of an independently evolved pilot inside radius five on two successive slices of an already moving neutral carrier. A matched empty control receives exactly the same perturbation. The reader measures the central first residue harmonic D. A positive pilot supplies the reference P with the programmed phase rotation. The sign of Re(D/P) is the decision. Twice this projection multiplied by the true sign must exceed .25 for a strong reading.

The nine corresponding R4 tests had previously shown errors between sparse readings. These R5 tests were chosen after inspecting the earlier sparse findings. The joint decision also requires the nonuniform contrast of the two sign inputs to stay concentrated near the carrier and exceed that in the empty and spatial controls. See ../contiguous/protocol.md and protocol.md for the timing and criteria. Strict spatial scoring begins when the moving radius-five detector has separated from the original radius-five write support and the control balls.

| Time window | Paired reads | Wrong sign | Weak | Physical passes | Joint passes |
|---|---:|---:|---:|---:|---:|
| All integer samples | 726 | 0 | 2 | 534/542 | 532/542 |
| +96 to +120 | 150 | 0 | 2 | 150/150 | 148/150 |

The early physical failures occurred at +31 for W and X and at +30 and +31 for diagonal motion. At +100 the two diagonal margins were close to .134. The phase coherence, measured by the length of the circular average of sign-adjusted relative phases, ranged from .947 to .954 for the less favorable sign of each case. On the blank it ranged from .017 to .039. The blank produced 365 wrong paired readings out of 726. These are repeated measurements of the same six pairs of input signs, not independent communication trials.

All late samples retained at least 65.4% of sign-dependent internal contrast in the moving ball, with at least 62.4 times the absolute local value seen on blank. These physical passes coexist with two weak phase readings. The matched sparse data agree within 1.2 × 10⁻¹⁵.

## Reproduction

The raw fields match the column order in ../../round56/write/report.md with cases 0 and 1 denoting the two rotations. Per-sign blackout intervals and phase measurements are in results.json. Summary rows are in summary.md.

    shasum -a 256 -c protocol.sha256
    python3 analyze.py
    python3 summary.py

Run python3 launch.py first for new GPU 0 histories on the authorized cloudml host. The computation uses CUDA 13.1 and double precision.
