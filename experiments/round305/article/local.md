## 9. How could an observer discover multiplication?

Suppose every position uses its own names for the counter labels. A sender excites two of its labels with equal and opposite pulses. A receiver one step east and one step north measures a single number after two ticks, the sum of squared differences from its local counter mean.

Two routes reach the receiver. Call their label permutations A and B. The unit square is the operation P obtained by following B and reversing A. The receiver sees the combined effect of the two paths. For a pulse vector v its reading is proportional to

    ‖Av + Bv‖² = 2‖v‖² + 2 v·Pv.

By repeating this for every pair of labels we reconstructed the cycles of P in all 570 scans. The measurement leaves their orientation ambiguous. That limitation has a consequence.

![](art/corners.svg)

**A stronger test.** Two senders on different sides of one receiver send opposite pulses. The reading vanishes if they reach the same label. Scanning the pairs establishes the correspondence between the two senders. Coordinated measurements across the grid now let us compare neighboring square loops in the same local frame.

If the four squares touching every corner perform the same oriented operation there, each square transported back to a common origin acts by the same P. Tiling a rectangle cancels the interior edges. The remaining loop performs P exactly ab times.

Twenty-nine networks passed this condition and all 270,656 rectangle checks. Alternating the direction of the counter advance preserved the cycle lengths but failed three quarters of the rectangle checks. These experiments require controlled resets and access to the region under test.

## 10. Can the arithmetic predict a wave measurement?

Measure a cycle of length five. Launch a positive pulse on one label and a negative pulse on the next. Place another detector four steps east and one step north. Suppose the only shortest routes are five unit steps long and every square has the same oriented action.

There are five possible places to take the northward step. Each choice changes the action by one power of P. At the earliest arrival the free wave has equal weight on the five paths.

    (I + P + P² + P³ + P⁴)v = 0

![](art/paths.svg)

**Prediction.** The detector should see no counter contrast at that tick, even though the detector one site closer sees a pulse. A scan of one square determined the cycle length before the distant measurements. The cancellation held to numerical precision for cycles of three, five and seven. Alternating the directions broke it. Turning on the interaction left a small residual whose amplitude relative to the initial pulse fell fourfold when we halved the input.

**Why the link lengths matter.** With ten-step links the five shortest paths were exactly the ones counted above. With five-step links the pulse could move five east, one west and one north. It arrived after three ticks with a nonzero signal. The unit squares had exactly the same multiplication rule in both cases.

Arithmetic predicts which contributions cancel. The dynamics determine which contributions arrive together.

