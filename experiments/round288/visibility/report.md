# Three counter labels permit recovery, with a precision cost

Suppose a receiver measures the field at every spatial position but only some of its five counter labels. In the free magnetic rule, **any three labels suffice to recover the full state from six consecutive ticks**. Five ticks can fail to determine even the next visible sample. Two labels can miss a free mode for arbitrarily long records. This distinguishes the noncommuting rule from a control in which spatial moves leave all labels unchanged. In that commuting free control no temporal record reveals a missing label.

## Why six ticks suffice

Each Y move shifts the counter by X modulo five. Away from X divisible by five the two Y neighbors traverse a five-cycle on the labels. For any missing label, one of its visible neighbors has a visible label on its other side. The free update at this neighboring position is an equation with one unknown. Solving it recovers the missing sample. At X divisible by five, use the equation one X step away after the first substitution. Each substitution consumes one tick of history on each side. Starting with six measured slices leaves two complete middle slices. These determine the trajectory.

The sharpness proof, integer blind modes, bounds for nonlinear recovery and exact definitions are in proof.md. Every observation here covers the full spatial array at the chosen labels. The receiver knows the rule, coordinate system, tick phase and coupling. This calculation does not infer the rule or show how an internal laboratory acquires such data.

## What survives in the interacting model

For six full slices whose entries have magnitude at most 5×10⁻⁶/d⁴, the same substitutions with iterative correction are a contraction. Here d is the inverse relative spacing. The bound is uniform in box size. It establishes injectivity and stability on a specified small-amplitude set. Larger amplitudes may also be recoverable. The proof does not establish that.

For two visible labels the invisible linear modes obstruct a stable inverse near zero. In the nonlinear runs the difference between opposite signs of either mode decreased by factors 7.996 to 8.000 when the amplitude halved. Cubic sensitivity is consistent with linear invisibility. The nonlinear observations were distinct in these trials, so the result concerns conditioning. For one label R286 gives a stronger obstruction to exact prediction for any fixed number of ticks across growing boxes.

## Precision is consequential

Let κ=.04K₀/d². A full-state impulse exists whose largest visible response over six ticks is κ² times its input amplitude. Thus every exact reconstruction at these six ticks amplifies some measurement errors by at least κ⁻². The constructive upper bound has the same d⁴ scaling. These are bounds at a fixed count of updates. The corresponding physical duration decreases under refinement.

The direct test evolved all five real values at each site on a periodic 10³ lattice. It tested all ten masks of size three at d=1,2,4. For each resolution and amplitude, the masks share one pseudorandom input pair. The calculation used 24 iterations and held the middle full states back from the reconstruction. With clean nonlinear observations inside the certified radius, the largest errors divided by initial amplitude were 2.35×10⁻¹¹, 3.59×10⁻¹⁰ and 5.95×10⁻⁹. With componentwise perturbations up to 10⁻⁸ of initial amplitude, the corresponding worst errors were .173%, 2.73% and 41.6%. The largest RMS error over masks at d=4 was 4.24%. These are deterministic examples of loss of precision, not statistical bounds on a population of receivers.

At amplitudes outside the certificate, noiseless reconstructions also remained below 6.1×10⁻⁹ of the seed amplitude. At amplitude .001 and d=4 the 10⁻⁸ noise trial reached 46.0% maximum error. No claim is made about the efficacy of longer observation times from these trials.

Run sh replay.sh with Python 3 for the archived observations, integer identities and rational stability bounds. FULL=1 sh replay.sh also runs the real-space tests with Clang C++17. The exploratory NumPy scan identified candidate modes. The proof and replay do not require the scan.
