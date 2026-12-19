# Local external write into a moving packet

This prospective positive control follows the failed moving-memory test with two impulse inputs. The goal is to test whether the long-hop real field can retain a deliberately prepared spatial perturbation after motion begins. The external apparatus knows the pilot mode, trajectory and timing. No arithmetic operation is part of this experiment.

## Inputs

Use R52 physical h=.2, p=5, coefficients 1 and .25, dt=.2, v=.35, original arithmetic graph, W, X and equal X–W diagonal. Evolve a neutral Gaussian carrier and an independent positive pilot with initial ε=.004 to T=60. At that checkpoint save the pilot's complex first residue harmonic at each micro-site for the present and previous time slices. For each slice take the real first harmonic, multiply by ±0.5 and add to the neutral carrier within radius R of the measured neutral centroid at the checkpoint. Use the same spherical mask on both time slices. Outside the mask alter nothing. This is a state write, with external control of both field and backward time difference. Compare each write to the same perturbations against exactly zero background.

Primary grid 300 × 120 × 300. Use R=2,4,8 and no phase rotation. Include an R=4 slice control replacing the written previous perturbation by the current perturbation, leaving the carrier unchanged. Measure every 12 units until +60. Validate R=4 in a 500 × 150 × 500 grid until +120 at the original phase and at a phase rotation of π/3 of the positive pilot's first harmonic. Also test π/3 with the entire writing mask and profile translated one physical unit along positive Y, with no detector adjustment. This shift commutes with the chosen coordinate labels for the X and W moves and the Y link is independent of y. Same signs, directions and blank controls throughout.

## Physical storage criterion

Propagate without further writes. For each sign pair form the difference of fields and centered velocities. Decompose the squared norm on every base site into residue mean and deviations. Use the independent untagged carrier's energy centroid for all detectors including the blank. At each readout compare radius-five balls about its current center, the stationary center at the write time and the reflected center. Verify that the three balls are disjoint at the decision times. The total residue-dependent norm can change and does not represent conserved energy.

Score the last three samples in each grid (+36, +48, +60 and +96, +108, +120). Require at all three samples that at least 50% of instantaneous nonuniform contrast lies in the moving ball, and that its absolute value there is at least 25% of initial whole-grid nonuniform contrast. The moving fraction must exceed twice each fraction in the two spatial controls and twice the matched moving fraction without the carrier. Report total gain, local gain and neutral contributions independently. No comparison is normalized by an optimally fitted width or detector location.

## Readable sign

On each separate record extract the complex first residue coefficient D from the same five-x-site central cell projection as R52. Use a matched phase reference R(t) from the independently evolved untruncated +.004 pilot at the same moving center, multiplied by the programmed phase factor. Decode by the sign of Re(D times conjugate R). Require both signs correct at all three decision times and a signed projection above 0.25 in units of half the reference amplitude, computed as twice the signed projection divided by squared reference magnitude. Reject a sample if the pilot central amplitude is below 0.0004 in the harmonic normalization 2/5. A combined storage pass requires both the physical and readable criteria. The detector is supplied with the phase history. Report blank decisions even if a dispersed tail decodes correctly.

This is a deterministic test with no measurement noise. The pilot and write intervention are supplied externally. A positive result need not extend to arbitrary perturbations or autonomous computation. Changes of box and horizon are assessed separately by comparing data through +60 in the two domains.
