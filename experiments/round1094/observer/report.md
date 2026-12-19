# R1094 · Local observations distinguish laws without selecting the native one

**Every one of 192 systems passed the primary observer test.** That includes all 48 native systems shared with R1093, as well as all cyclic, random-graph and linear controls. With sufficient local measurement precision, the capability to infer a local update from these observations gives no selection pressure toward the native rule. The result depends strongly on how often and how precisely the observer samples.

## What information was available?

Each system combines one of the [48 R1093 media](../../round1093/compute/prepare.py) with one of four laws. The media have a 125-bond period. The laws use the native degree-four graph with quartic potential, a cyclic graph of 125 vertices with jumps ±1 and ±7, a random union of two Hamiltonian cycles without repeated edges, or the native graph with linearized forces. The cyclic and random graphs were held out from estimator construction. Their edges are inferred afresh. The same input disturbances, hidden channel permutation and exposure orders are paired across laws for each ID. The random graph is sampled separately per ID. The [protocol](protocol.md) fixes the primary criterion.

A system supplies 320 independent perturbation trials, each using six Fourier components per channel for initial displacement and velocity. The spatial domain is periodic of length 80, with h=.02 and dt=.01. We generated samples with the R1093 update on four GPUs. A single local observer sees only three adjacent sites, all 125 displacement channels relative to vacuum, at three times in random order. The primary readout uses steps 31,32,33, with independent uniform reading errors bounded by 10⁻⁷. The observer knows the site ordering, that the frames are equally spaced, their separation, the lattice spacing, the force hypotheses and the degree. Channel identities are scrambled consistently but matched across all observations in a system. No velocity, launch data, coordinate within the medium, law label, true graph, link values or source templates enter [the decoder](decode.py).

The first 256 trials determine the local rule. The final 64 test temporal ordering and acceleration prediction. The middle frame is the one closest to the mean of all three. A time reversal leaves this rule and the inferred acceleration unchanged. The observer fits the two spatial coefficients and four internal inputs per central channel. With u the deviation from vacuum the internal acceleration is

    g(uᵢ) [Σⱼ f(uⱼ) − 4 f(uᵢ)] / 8

where j runs over four unknown neighbors. The original law has g(u)=1+u and f(u)=u+u²/2. The linear control has g(u)=1 and f(u)=u. Dividing through by g and removing the known diagonal term yields a linear problem. Each of four greedy steps projects out the two spatial columns and picks the strongest remaining positive normalized correlation. The known interaction strength fixes the contribution of the chosen channel. The observer then fits both bond coefficients by least squares. The lower training error chooses between the two force classes. It never chooses a graph from a template library.

The speed target is the square root of the right-link coefficient for each local channel. The graph score is the fraction of rows whose entire four-neighbor set is correct. Both scores compare fitted parameters to hidden generator truth. Order and normalized acceleration error are measured on the 64 held-out trials. The joint pass requires at least 95% correct middles, at least 95% correct graph rows, at least 95% of link speeds within 1%, and the correct force class.

## Results

The primary observer recovered all 12,288 held-out middles, all 24,000 graph rows, all 192 force classes, and all right-link speeds within 1%. The largest relative speed error was .0176%. Median held-out acceleration RMS error normalized to the observed acceleration RMS was .0077%, and the maximum was .158%. Independent direct reconstruction of acceleration in 24 systems agreed within 2×10⁻¹². Reversing their clean frames kept every inferred neighbor set unchanged.

| Observation change | Native passes | Linear | Cyclic | Random |
|---|---:|---:|---:|---:|
| Primary | 48 | 48 | 48 | 48 |
| No reading errors | 48 | 48 | 48 | 48 |
| Errors up to 10⁻⁵ | 0 | 0 | 0 | 0 |
| 32 channels visible | 0 | 0 | 0 | 0 |
| 32 fitting trials | 8 | 12 | 10 | 12 |
| Four steps between frames | 16 | 16 | 16 | 16 |

All counts are out of 48. The reduced trial count is an additional diagnostic. The other observation changes follow the planned controls. Middle recovery remained perfect throughout. Increasing the error to 10⁻⁵ preserved 99.3–99.5% of local speed estimates within 1% while dropping exact graph recovery to .67–1.0%. At 32 visible channels many true neighbors are absent, and the forced fit of four visible inputs fails. This is not an impossibility proof for a latent-variable estimator.

With four steps between observations the same decoder passed every uniform and frozen case, failing every balanced, unbiased, slab and cycle case. Frozen media have different bond speeds between internal channels, constant along the line. Thus this test can prefer spatially constant rules while accepting large differences between channels. The input at the coarser cadence is steps 28,32,36. A three-site model of a one-step update omits propagation from farther sites over four steps. Interpret the failures as a mismatch between the supplied stencil and the observation interval. These results distinguish observer access from the existence of one universal speed. Only one spatial direction and one local patch per ID were observed.

## Limits and reproducibility

The observer is externally designed. Repetition, known timing and distance units, absolute vacuum calibration, common sensor identities and a short list of force hypotheses are supplied. One can infer adjacency up to labeling without identifying a unique underlying group operation. The middle determines temporal order only up to reversal. No inference of absolute time scale, spatial dimensionality, long-distance propagation speed or spontaneous observer formation follows.

Primary scores (`scores.csv`) contain one row per ID and law. All scores (`controls.csv`) include the primary and five other conditions. Summary (`results.log`) and checks (`verify.log`) give exact values. Run summarize.py and verify.py with the R408 Python environment to reproduce them offline. The 48 IDs match the R1093 media archive byte for byte. GPU generation uses launch.sh on the allocated cloudml2 GPU 0 and cloudml3 GPUs 0, 2 and 3. Each lane executes 48 small jobs sequentially with about 0.25 GiB of explicit device arrays. The remote /dev/shm/r1094 directory holds the simulated patches. After generation analyze.sh runs the decoder CPU-side and harvest.sh copies compact results. selftest.py performs the equation and reversal checks (`selftest.log`) on cloudml2. The first scoring attempt used incorrect array indices for the coarse control and stopped. The final run uses the outer pair of the five saved frames, and uses the last 64 trials for every test score.
