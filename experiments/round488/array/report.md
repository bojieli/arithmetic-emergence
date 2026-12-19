# R488 • 12-card original-rule clock test

All 12 initial simulations launched and progressing. cloudml4 cards 0–3 carry the y=1 perturbation and 4–7 the y=2 control. cloudml5 cards 0–3 repeat y=1 at half timestep. Each group orders frequencies .38798, .3894, .394591845 and .407. The three comparisons use 125 fields with w held uniform. Half seed, larger volume and finer spacing follow each initial run. See driver.sh. Time resolution differs between hosts, so compare the replicated R487 main trajectory on cloudml3 when checking machine sensitivity.

First archived sample at t=3600 on cloudml4 shows .38798 y rms rising from 2.94e−6 to 6.18e−5 vs 2.39e−6 for the y=2 control. Both have E50/E0=.99331 at the same time. At .407 both show redistribution outside 50, so attribution to transverse growth would be premature. The initial cube is small relative to the weak object. Calibration at t<1000 may include a preparation transient. R487 at .394591845 has a vector phase error 3.63 radians through 15000 with min relative norm .920 and E50/E0=.987 at t=16000. This is a pilot result and does not establish a universal clock after reconfiguration.

All remote access is through the configured SSH aliases with mier-connect ssh. Drivers on both hosts run in /public-tools/r488 with the R410 Python dependencies copied from cloudml3. Do not rerun launch.sh for an existing queue. sh refresh.sh reads summaries from the two new hosts. sh archive.sh takes local snapshots including R487, followed by independent local scoring. See cloudml4.local, cloudml5.local and cloudml3.local. The .npy files are atomically replaced each 1000 simulation units. The light records extend farther. Each readout uses the last complete clock sample for timing. The energy diagnostic uses its own last full record.

## Queue retirement

All eight main and control initial records finished through 30000. The eight half-seed follow-ups were interrupted. Four half-step initial logs reached 25500 before retirement. Use only the common completed sample times for comparisons. No wide or fine follow-ups are pending here. All 12 cards moved to R494.
