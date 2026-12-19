# A product in a single evolution

**Question.** Can a receiver replace the series of differently prepared fields by simultaneous measurements of one field? Yes in the periodic slab. The apparatus exchanges repeated preparations for a known transverse spatial period and five detector lines.

## Design

The field uses the original scalar update with x and z period 5 and y period 25. The long y hops now contribute. The longitudinal carrier is the R57 slab with nominal speed 0.35. The first input has pattern cos(2π(z−by)/5). Two ticks later the second has pattern cos(2π(ax/5+y/25)). Both have the same truncated Gaussian profile along w centered at the launch point. The full kernel and initialization are in slab.cu. The receiver takes the cosine projection across z summed over x at y=5j for j=0,…,4. It takes the first Fourier coefficient across j with negative exponential, squares the complex result separately at each w, then sums within five units of the independently predicted neutral center. Its phase rounds to 2ab in fifths of a turn. Multiply by 3 modulo 5. The root magnitude cutoff is 10⁻¹². The five simultaneous measurements belong to the same evolving field and interact through the y hops.

The substitution x′=x−b, y′=y+5ab, z′=z−by leaves the rule unchanged and converts both inputs to the b=0 case. On the sampled lines z′=z. A translation of j by ab therefore multiplies the first coefficient by exp(2πiab/5). For b=0 simultaneous reversal of x and y is a symmetry. The coefficient there is real. Its sign is removed by squaring. The proof gives no lower bound on magnitude. The independent CPU study checks the proof for other odd periods.

## Outcome

All 25 products decoded at each of seven observations in each box, including without a carrier. Both single-input controls abstained throughout. With untwisted hops only the five a=0 pairs gave readings. The other 20 abstained at each observation. Empty-field recovery establishes a property of the two interacting inputs. It limits any inference about intrinsic memory.

The spatial criterion requires the moving window to contain a majority of the total projected intensity, beat the matched empty-field value and exceed twice each of the launch and reflected windows. At 180, 240, 300, 480, 540 and 600 ticks after the second write, the joint counts were 20, 25, 5, 5, 0 and 0 of 25 in both boxes. At the last time the large-box moving fraction ranged from 22.2% to 39.6%. The first observation at one tick had overlapping windows and was excluded from spatial scoring.

The 6,250-site box excludes overlap of periodic copies of the injected disturbance by finite propagation speed along w. This controls one boundary effect. The transverse periods and shared y origin are essential ingredients of this derivation. The counts enumerate cases sharing a symmetry and repeated samples, so independent-trial error bars would be inappropriate.

Run python3 run.py with samples.txt to reconstruct results.json. The raw columns give box length, condition (0 ordinary, 1 blank, 2 untwisted, 3 B only, 4 A only), elapsed ticks, a, b, launch and predicted centers, complex sum of squares as two columns, and total, moving, launch and reflected intensities. The first launch failed before output as recorded in protocol.md. The corrected launch.sh reproduces the simulation on the configured GPU host.
