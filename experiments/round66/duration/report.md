# Common retention intervals

We searched the finest R66 mesh data for the longest consecutive sequence of observations where all 25 pairs meet the spatial test. All products had decoded at all sampled times. The rate checks passed over the longer fit interval. The fixed 240–300 window remains the primary test.

At .25 there were 163 individual observations passing for all pairs. The longest block was indices 265–350 inclusive, or 86 readings separated by .20 units, spanning 17 time units. At .35 only 18 observations passed, the longest block 235–241. At .45 none did. The search was retrospective. A selected interval cannot serve as an independent confirmation. Blocks of passing observations do not rule out errors between samples.

Run python3 run.py on the R66 mesh records. The output includes a per-pair sequence of every pass and failure.
