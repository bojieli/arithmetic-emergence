# R1083 blinded erasure study

Fixed before generating comparisons or noisy observations. Prior native row multiplicities and gaps, R600/R614/R616/R627 alternatives and R628/R638 complete-coverage bounds known. Use B=N P/rank for rank 10 band at 125, and independently scrambled rank 10 and 16 bands at 625. The source is calibrated and kept. Remove a fixed count of other detectors uniformly without replacement per band, independently. Add independent uniform bounded errors ±e to all retained values, including the source. Each band is independently shuffled. Assume e and N are known. Use e = .00025, .001, .005, .015, .03, .06, covering through twice the R627 best reported competitor radius at 625. Retain ceil(f(N−1)) nonsource sites for f=1,.5,.1,.02 and one site, plus the source. Use 200 trials for each configuration per truth. Simulated projector errors only. No waveform acquisition claim.

Known template library per N
- native
- R600 abelian
- R614 exponent-25 carry into z
- R627 optimized carry (z at 125, w at 625)
- R614 nonsplit carry into w at 625 only.

Held-out controls
- exponent-25 carry by twice the same generator increment into z at 125 or w at 625
- same abstract native group, different first-band vector, by rotating the charge-one multiplicity vector by .03 radians toward its normalized orthogonal projection of a coordinate vector. Other eigenspaces rotate compatibly.

Classify an observation by the set of library templates allowing an injection of every retained reading into distinct original entries, within e + 1e−10 separately by band. Output native if native alone, alternative if only alternatives (report multiplicity), ambiguous if native plus alternatives, abstain if none. Multiple alternatives mean rejection of this native template, with no specific alternative assigned. This is a finite-library comparison, with no group inference from rejection alone. Report all rates per truth/noise/coverage. No training. Additional deterministic erasure threshold from maximum cardinality two-sorted matching with distance bound 2e. The common source matches itself. Compare worst-case vs random losses. Evaluate a separate unrestricted inverse-pair guarantee if possible. No post-score tuning.

Blindness procedure. Freeze generator, comparator and decoder along with protocol and hash input templates. Draw fresh system random seed for generation after freeze. Generate shuffled anonymous observed rows, exposing only N, counts and e. Score in a separate process without reading seed, class, trace metadata or truth files. Hash outputs before revealing key. Publish seed and replay script. This is computational self-blinding of a prespecified procedure. No human assessor or external experiments.
