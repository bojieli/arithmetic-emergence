# When do locally measured cycles imply multiplication?

A square can advance the counter by one or retreat by one. Measuring its cycle lengths alone cannot distinguish the directions. If these signs alternate by column, adjacent squares cancel. A two-by-one rectangle then leaves every label fixed even though every square has the same cycle sizes as in the uniform rule.

## A one-tick measurement of relative label transport

Reset the field and its past to zero. At two different unit neighbors of a receiver, prepare opposite pulses with the local counter mean removed, ±.1(eᵢ−1/m). Both launches have zero mean, so the smoothed neutral field and its charged coupling vanish at that tick. Any newly sourced neutral term cancels at readout. The squared counter fluctuation at the receiver is exactly

    0                                      if the two labels arrive together
    2(.04 × .1 × .20890894205034952/n²)²   otherwise.

Scan the two labels. Even without known gain the minimum in each row identifies the corresponding label across the other edge. The local counter basis at the receiver is never observed. Taking one neighbor as reference gives the transport between any pair of neighbors through that common site. This needs three m-by-m scans per site on a square grid. Each reading is local. The full network test requires coordinated access throughout the region, a controlled reset, known adjacency and synchronized tick timing.

## Why the square test is enough

Compose two measured two-step transports to obtain the ordered loop permutation for each square. At a given corner compare the four adjoining squares starting at that corner and traversed counterclockwise. Require their permutations to agree as actual maps on the same labels. Denote the common permutation by C at that corner.

The loop of a shared square based at the next corner is conjugate to the first loop by the connecting edge. Therefore transporting C across any unit edge gives the next corner's C. Transporting any unit face back to the starting corner now gives the same map, independent of the chosen path. Tile an a-by-b rectangle by faces. Adding a face cancels the shared internal edges and multiplies the boundary loop by that face transported to the start. Induction gives C raised to ab. Conversely, if every oriented rectangle from every corner obeys this rule with one C per base point, taking unit rectangles gives the corner condition. This is an exact local criterion on the tested square connection. It does not fix global transport around a periodic direction or a unique addition law on all labels.

## Numerical test

With independent random permutations of labels at every site, 29 affine systems of order 5, 9 and 15 passed. Their measured square maps predicted all 270,656 directed rectangles in the panel, counting repeated and overlapping cases. Three alternating systems passed the test of cycle sizes and failed the corner condition. Direct edge products contradicted the area law on 15,888 of 21,184 rectangles there. Three random connections failed both tests.

Errors below half the mismatch signal cannot invert a row minimum. At 40% seeded uniform errors all 58,692 relative maps were correct. At 60% there were 43,057 incorrect maps out of 58,692. Each noisy sweep drew new frames and receiver gains. The mismatch signal before gain is 1.397 × 10⁻⁶ at n=1 and 2.131 × 10⁻¹¹ at n=16. This precision limit remains even with perfect synchronization.

experiment.py evaluates the exact local reading as a coincidence indicator with a random positive scale. check.py builds a separate full real-field check from the neighboring echo solver. Each of 18 detector rows had exactly one null and every reading agreed with the analytic levels within 10⁻¹³ of the mismatch signal. The follow-up front study tests an actual wave prediction beyond calibration. Run sh replay.sh.
