# A readable product can occupy a tiny fraction of the interaction

A detector following the moving carrier recovered all 25 products at both late measurements along W, X and the diagonal when it used the norm of the local interaction. **It recovered all 25 equally well with the carrier removed.** With a carrier the detector contained only 0.0014% to 0.0047% of the total squared interaction. None of the six direction and decoder combinations passed the prospective moving-memory test.

## Separating interaction from its background

This is a location check on ../passage/report.md, which supplies the geometry and delayed inputs. The carrier is already moving at time 60 when A is injected. B enters one tick later. Five independently prepared probe residues per input pair yield five readouts. At every site and residue first form the connected field

    C = u_joint − u_A − u_B + u_background.

The earlier reader chooses the largest absolute value of the sum of C in the detector. A second reader chooses the largest L² norm, the square root of the sum of C². In each case require the winning channel to lead by more than 10⁻¹² and subtract the winner of the matched a=0 reference modulo five. The second reader needs pointwise access to four experimental histories. It avoids cancellation between positive and negative locations.

Repeat every operation with a blank background. This removes the carrier while keeping the operands, injection coordinates, time sequence and trajectory of the detector. Each of the three directions and two background choices uses 156 trajectories. All spatial readouts within one condition use the same histories.

## Three disjoint detectors

Place balls of radius 2.5 at the independently tracked center, the injection origin, and the reflection of the moving center through the origin. At times 20 and 24 after injection, the moving center is 6.68–8.07 physical units from the origin. All three balls are disjoint. Pool the sums of C² over all 25 ordered pairs and five probe settings, then divide by the corresponding total on the full periodic graph. This is an instantaneous field diagnostic. It excludes velocity and has no assumed conservation law.

| Direction | Elapsed | Moving share | Fixed share | Mirror share | Moving share with no carrier | Correct by absolute sum | Correct by L² |
|---|---:|---:|---:|---:|---:|---:|---:|
| W | 20 | .00468% | .0851% | 1.125% | .853% | 21 | 25 |
| W | 24 | .00232% | .0598% | .710% | .488% | 17 | 25 |
| X | 20 | .00413% | .0794% | 1.042% | .773% | 13 | 25 |
| X | 24 | .00223% | .0566% | .688% | .453% | 20 | 25 |
| Diagonal | 20 | .00393% | .0516% | 2.252% | 1.074% | 20 | 25 |
| Diagonal | 24 | .00140% | .0302% | 1.215% | .608% | 11 | 25 |

The last two columns use the moving detector with the carrier present. With the carrier removed, both readers got 25/25 in every moving and reflected late detector. The absolute pooled squared magnitude in the moving ball was 0.000138–0.000234 with a carrier and 0.172–0.247 without one. The small share is therefore accompanied by a small absolute response. A secondary per-channel check also found that the largest moving share in any individual positive-input trial was under 0.0115% with the carrier present.

The moving-memory test required perfect decoding at both times, at least 10% of the squared connected field in the moving ball, and more than twice the share observed in each spatial control and the matched empty experiment. The readout success reflects information in a weak spatial response. These trials offer no evidence that the product remains concentrated on the moving carrier. The earlier 25/25 first-contact result concerns computation at the time of interaction.

## Reproduction and check

The supplementary radius-five detectors use the same three locations and the earlier detector fixed at the first measurement. The radius-five moving and earlier fixed sums agree with the previously saved responses within 3.7 × 10⁻¹² across times, directions and probe settings. The new fixed detector is centered exactly on the injection site. The first run's discrepancy is documented in ../passage/report.md.

The prospective record and hash are in protocol.md and protocol.sha256. Complete measurements are in outcomes.md and results.json. The column named Distance is the separation between the moving center and the injection site. The per-channel check is in individual.json. The raw wave and blank files contain direction, blank flag, a,b,k then six groups for ticks 3,5,25,50,100,120. Within each, eight triples give sum of C, sum of C² and sum of squared deviations from the residue mean of C. The region order is full grid, moving 5, fixed 5, mirror 5, earlier fixed 5, moving 2.5, fixed 2.5, mirror 2.5.

    shasum -a 256 -c protocol.sha256
    python3 run.py
    python3 summarize.py

Run python3 launch.py before those commands for fresh double-precision histories on authorized cloudml GPU 0 under CUDA 13.1. The temporary build and trajectory snapshots stay on that device during each sweep. The analysis uses stored R52 center positions and the first R55 results.
