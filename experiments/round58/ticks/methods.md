# R58 measurement and replication

## Domain and intervention

We integrate the R52 real log wave in double precision on a periodic 500 × 150 × 500 base with five residues at each site. Physical spacing is 0.2. The centered step of 0.2 uses six short neighbor differences weighted 0.25, with a residue increment of x modulo five on each forward Y edge and its inverse on return. Six straight five-site differences carry unit weight. Onsite acceleration is −u + 0.1u log(max(u²,10⁻¹⁰⁰)). Each direction W, X, or their equal diagonal uses the same launch speed parameter 0.35. We perform a finite numerical test in simulation units.

At laboratory time 60, we prepare two opposite versions of an external binary input. A separately evolved pilot launched with harmonic amplitude 0.004 supplies the first residue harmonic. We add or subtract half of that harmonic inside a sphere centered on the neutral carrier's energy centroid, on both current and previous time slices. We vary radius 5 or 6 and rotation 0 or π/4. A matched blank receives the identical input on a zero field. The signs then evolve independently under the same rule. Every 0.2 units from the write through +120 inclusive, we score failure if either sign is wrong or yields zero. There are six settings per radius, 601 paired readings per setting, and 121 in the late window +96 through +120. Repeated readings are temporally correlated. There are no independent random trials.

## Transport and readout

We define contrast by summing squared differences of opposite runs in the field and its centered time derivative after removing the mean over residues at each site. This measures distinguishability. A moving sphere of radius five tracks the independently evolved neutral centroid. The two controls are identical spheres fixed at the write center and reflected across that center. Periodic separations must exceed the sum of radii for the moving detector versus initial support and both controls. On those eligible ticks the moving contrast must be at least 50% of the simultaneous total, at least 25% of initial total, more than twice the local blank contrast, and its share of total must exceed twice each of the stationary, reflected and matched moving blank shares. A joint pass requires all those tests, pilot magnitude at least 0.0004, and both signed projections 2s Re(D/P) above 0.25, with sign s, local harmonic D and phase-adjusted pilot P. The local harmonic uses a five-site magnetic cell in X and cubic interpolation in W at Y=0. The joint gate and the sign-only decisions answer separate questions.

The four primary readers are defined in protocol.md. The global readers use the whole-grid sum of the first harmonic, projected onto the forecast phase from the measured global carrier. The forecast uses the launch history, the independent R52 stationary coefficients, and optionally the known write rotation. Each sign run is decoded on its own. Raw sign decisions depend on neither the input magnitude nor a fitted detection threshold. A wrong run is a contiguous block of failed paired readings. Flips count changes across adjacent real-projection signs, summed across both runs. Coherence is the magnitude of the average unit complex projection separately for each sign. A constant phase bias can still yield unit coherence.

The secondary readers in filter-protocol.md sum up to 26 most recent demodulated complex measurements including the current one. They require the bit to be held fixed. W motivated the secondary analysis. X and the diagonal were held out when these readers were specified. The π/8 offset assumes the allowed two-phase codebook. It does not need the actual rotation. The spatial sums require simultaneous access to the whole grid.

## Files

Run from this directory with the two earlier sparse datasets present. The following uses Python 3 and its standard library.

```sh
shasum -a 256 -c protocol.sha256
shasum -a 256 -c filter.sha256
python3 run.py
python3 filtering.py
python3 tables.py
python3 ambiguity.py
python3 margins.py
```

To regenerate the raw data on an authorized CUDA host, launch.py uses SSH alias cloudml, GPU 0, nvcc and a unique temporary directory. Running it replaces the three local raw files upon each successful axis. Each file has 300 P lines containing pre-write tick and complex neutral phase reference, followed by eight blocks of 601 records. The 33 numeric columns give axis, extended flag, case, blank flag, radius, shift, zero flag, programmed rotation, tick, X and W center, complex pilot and plus and minus local harmonics, four pairs of residue-specific and neutral contrasts (whole, moving, fixed, reflected), then for each sign the complex global carrier and complex global harmonic.

Results in results.json include raw hashes, consistency checks, failed intervals, per-sign diagnostics and physical minima. The secondary readers appear in filter.json. The human-readable counts.md and totals.json combine the summaries. Blank physical gates are inapplicable because the blank serves as the comparator. The retrospective controls in ambiguity.json and margins.json examine initialization and measurement error.
