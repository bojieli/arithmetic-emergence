# How much of the readout delay can be removed?

The [raw relay](../../round96/routing/report.md) delivers all observations by tick 3618. Most are unnecessary for a decision. We can deliver the entire first frame, infer the period centrally, then combine all subsequent frames locally before transmitting them. This schedule preserves the first-frame estimator, but changes the final Fourier aperture to the central period. All times exclude local computation. The tree, measurement electronics, timing and buffers are external.

## Communication

A transverse tree of depth D=17 sends partial sums. One transmitted scalar occupies r words. For r=1 the tick-one sums are ready at D+1. For r=2 the tree serializes the value into two words and the upper bound is 2D+1. Later fields are supplied at intervals of r ticks via buffering.

Forward the 600 first-frame values on the longer W arm in order of distance from the receiver. Each link has one word per tick. A record at distance j begins forwarding after a wait of (r−1)(j−1) ticks, so adjacent arrivals at every shared link are r ticks apart. Both sides finish by

    T = 1 + r(D + 600).

The receiver sends the inferred period L outward in one word. On each side the most distant selected site starts a reduction as soon as this word arrives. There are two complex coefficients per later frame and five frames, or 20 real values. Each intermediate site adds its own weighted contribution before sending each partial sum. The longer side has L/2 sites. Its last value arrives by

    T + (1+r)L/2 + 19r.

The one-word case gives 637 + L ticks. The two-word case gives 1273 + 3L/2 ticks. Neither bound assumes an optimal schedule. The code checks the timing inequalities, and computes the numerical payloads by dependency order. A receiver that accepts an answer before all five frames arrive could finish earlier.

## Results

Eight new periods from 60 through 576 gave 200 correct first decisions and 88 silent controls with one binary64 word per message. Seven further periods repeated the earlier test, giving 175 correct and 77 silent controls. One binary32 word lost every active case at the fixed thresholds. Sending the nearest binary32 value and then its residual rounded to binary32 restored all 375 active decisions, with all 165 omissions silent. Nodes add in binary64.

The original and revised one-word schedules both assume 64 bits of capacity per directed edge per tick. In that comparison the complete data deadline falls from 3618 to 697–1213 ticks. The two-word implementation uses a 32-bit link and needs 1363–2137 ticks. No equivalence between equal word counts at different bit widths is assumed. In the two-word implementation even the reader's local record uses the rounded representation.

The [protocol](protocol.md) names the previously tested control periods. The eight primary periods are new to this routing test. Several appeared in other observational tests. Run python3 run.py from this folder with a C++17 compiler, the R96 routing code, R91 period estimator and R89 collision source in place. The local instrument requires the orientation, a shared clock and the harmonic relation. No timing cost has been derived for an observer made of the field itself.
