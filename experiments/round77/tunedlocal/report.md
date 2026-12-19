# Localizing both operands changes what can be read at a distance

At a detector completely outside the two input regions, the original receiver recovered only the nine zero products out of 25 and falsely responded to all five B-only controls. This happened for both source signs. A second run supplying the B-only response restored all 25 products. A calibrated receiver could also select the necessary reference from a stored library without receiving the operand value. That last test was retrospective and sensitive to input shape.

## What changed

The R75 tuned real wave uses a 300³ periodic spatial box here, five counter values per position, spatial step 0.2, time step 0.2, short-link coefficient 0.20890894205034952 and unit weight for the axial five-step links. A forward Y step adds x to the counter modulo five. The initial field alternates sign across neighboring positions, with magnitude 84.79318771573914. A Gaussian source of width 1.6, truncated at radius eight, ramps toward strength +2 or −2 over 32 steps. We also tested zero source. The checkerboard itself still fills the entire domain.

The first write adds 0.01 cos(2π(z−by)/5) to the current field. Two steps later the second adds 0.01 times the checkerboard sign times cos(2π(ax/5+y/25)). We multiplied both writes by a centered spherical mask of radius 12. A secondary version tapered smoothly between radii ten and twelve. A third comparator preserved the extended R75 writes.

We retained the R75 detector. On a fixed W plane it takes the first cosine counter coefficient at X sites 0 through 9 and Y sites 5j for j=−5 through 4, then demodulates at frequency 1/5 in j. The normalization is 1/500. Call the resulting complex number D. For each detector window the statistic Q is the mean of D² over W. If √|Q| exceeds 2 × 10⁻¹⁰, we round the phase to the nearest fifth-root angle and divide that residue by two modulo five. The primary observation is 20 steps after A. Every complete pass requires 25 correct products and rejection of all 11 null cases.

## The detached detector

W positions 67 through 75 are 13.4 to 15 physical units from the central plane. Every site of the detector lies beyond both inputs. At tick +20 the extended writes gave 25 direct successes there. The localized writes gave 9/25, with 0/16 nonzero products. None of the 30 postwrite ticks passed there directly. The direct reading also failed in the interior W=30–40. At the center W=0–8 the hard cutoff allowed complete direct passes at ticks +6, +7 and +8, then the first-input response overwhelmed the arithmetic component.

The hard-cutoff direct root amplitudes outside at +20 ranged from 2.37 × 10⁻⁴ to 2.52 × 10⁻⁴. B alone reached 2.52 × 10⁻⁴. Subtracting an independent B-only vector position by position before squaring revealed root amplitudes from 1.99 × 10⁻⁹ to 2.25 × 10⁻⁸. The corrected receiver passed on all ticks +16 through +27. At +20 it retained all cases even at the stricter 10⁻⁹ threshold. Subtracting the full combination of both solitary responses and restoring the no-input baseline gave the same decisions. Null rejection after this subtraction is largely built into the procedure.

With the smooth taper the reference-assisted test passed on ticks +20 through +29. Its smallest +20 root amplitude was only 2.78 × 10⁻¹⁰. Raising the threshold to 10⁻⁹ reduced the score to 15. All these outside outcomes held for the two physical source signs and zero drive. This experiment does not show that the physical source produces or sustains the arithmetic response.

## How much calibration does subtraction require?

After examining the primary data we tested small perturbations of the B-only reference. If the measured B-only vector is D and the subtracted vector is (1+ε)D, the residual root amplitude is |ε| times the original. For the hard cutoff, avoiding false B-only activations at +20 therefore requires |ε| ≤ 7.94 × 10⁻⁷ approximately. A gain change of 10⁻⁶ preserved all 25 product decisions but activated all five B-only controls. A gain change of 10⁻⁵ reduced the score to 17. Averaging the five possible B templates gave only nine correct. The signed source mattered less. The appropriate B-only reference from the opposite source sign or from the zero-source trial worked in all 25 cases.

We then froze a supplementary detector that uses a library of six zero-source templates at each tick, one per B input and one with no arithmetic input. It subtracts the closest complex vector in Euclidean distance without using its numerical label. With the correct envelope, both signed drives passed at +20. The closest two hard-cutoff templates were 1.02 × 10⁻⁵ apart and the greatest distance to the correct template was 6.77 × 10⁻⁸. Since twice this distance was smaller than the template separation, nearest selection was unambiguous on all 36 records. Using the other envelope's templates gave 9/25 with five false activations. The library makes this a single observed trajectory with external calibration. It does not establish generalization to unseen input shapes or timing errors.

## Causal and numerical checks

The largest axial step of the scalar rule is five sites per tick. At W=75 the closest periodic image of a radius-60-site write is at least 300−75−60=165 sites away. The entire experiment ends after 32 updates, with reach at most 160. This excludes periodic copies of the inputs or the smaller physical source from all observed windows. The localized edge itself can affect the readings.

For both source signs the extended run matched all 317,952 shared scalar values from the R75 archive exactly. All comparisons in the guaranteed common interior, before either input could arrive and before A could affect the B-only measurement were also exact. The check uses the finite update stencil, without assuming a continuum signal speed. We did not test long-time source equilibration, independent retention of the result, or operation without the extended checkerboard.

## Files and replay

See [detector counts](counts.md), [primary protocol](protocol.md) and [secondary library protocol](bank-protocol.md). Run sh replay.sh with the R75/transfer archive available. For fresh calculations on the authorized cloudml host run sh replay.sh --gpu. Each binary file contains the real and imaginary D values and on-axis mean field at every W from 0 to 75, 32 ticks for all 36 input or control cases. The first filename integer selects extended, hard or tapered inputs and the second gives the sign of the drive. pooled.csv includes the full unrounded complex Q and root amplitudes for all pooled observations. results.json contains all thresholds and causal checks. templates.json and bank.json record the supplemental reference tests.
