# One frame per tick using dedicated communication paths

An added observer network on the same graph can compute the 125-site mean-deviation readout with a fixed 16-tick delivery delay. This test assumes one signed 40-bit word per directed edge per tick, synchronized frames, local memory and no processing delay. The field equation does not implement the communication protocol.

## How to send the values

Use relative coordinates with the receiver at (0,0,0) in the plane w = 50. At each x and j in {−4,−2,0,2,4}, the reference site at (x,5j) has four other counter copies. The route search finds loops in the spatial coordinates that carry each of the four values to this reference. In the full graph the paths end at a different counter label. Write X and Y for the positive nearest-neighbor generators and x and y for their inverses in this list alone.

* One loop is X y x Y and another is Y x y X.
* Two longer loops are x x Y X X y and x y X X Y x.

The code checks the graph step at every hop, the final counter coordinate, and all directed edge conflicts across all 25 positions. Shorter paths wait for the longer ones. At tick six the reference has all five values for one frame. Only this set enters the permutation-invariant local measurement.

If the raw fixed-point integers are vᵢ, compute the sum over i of |5 vᵢ − sum(v)|. Dividing by 25 and restoring the fixed-point scale gives mean absolute deviation. Send each local sum one hop along the w direction to a layer assigned to that row. Combine the values toward x = 0 in four ticks using nearest x links. Each row is then ready at tick 11.

The two outer rows approach the center through the w offset +1, switching to the original plane at y = ±5. The inner rows use offsets −1 and +5, and the middle row uses +1. These paths employ existing five-site y links. Delivery times for the five sums are 16, 14, 12, 14 and 16 ticks. Since each directed edge belongs to only one stream, this fixed schedule admits a new full frame every tick. A proof of minimal delay is outside this calculation.

## Measurements and costs

There are 582 directed links used per frame, or 47,142 transmissions for an 81-frame record. All 81 frames arrive by tick 97 counting the first measurement at tick one. In the three R96 conditions, 600 active records produced the correct class and 264 controls remained silent. Central availability was 18–35 ticks after A, including the collection delay. The central comparison with [R99](../../round99/unlabeled/report.md) was exact.

The amplitude word bound is conservative. The absolute-deviation numerator for five signed 30-bit values is at most 12 times the span of their allowed interval. Summing over five x positions remains below 2³⁶. The largest observed row magnitude was 50,853,444. The final phase-axis weights use real arithmetic at the receiver. These counts cover arithmetic only. The gradient detector would require its own transport and synchronization.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The verifier checks the symbolic paths and replays the field readings with the R100/receiver reduction. It needs R96/aperture raw records, R99/unlabeled results.json and R100/receiver/run.py.
