# The weak single-wave exponent reaches 299 at 301 sites

The [article, Section 3](../../manuscripts/04-x-article.md) asks how accurately a finite cycle can imitate continuous rotation. The first nonzero torque requires signed labels totaling a full cycle. With only the fundamental present it costs N inputs. Initial charge costs two. The ratio therefore has power N−2 in the weak limit at fixed time.

All 96 batches completed. At time 100 all 12 sizes passed the ±.1 test at both finest time steps. The largest departure was .00348 or less. Estimates below use step .003125. The columns give the exponent inferred by halving from A/64 and the logarithm of the initial member's peak fractional drift.

| Sites | Exponent | log₁₀ peak |
|---:|---:|---:|
| 101 | 98.9991 | −233.04 |
| 151 | 148.9979 | −343.90 |
| 201 | 198.9974 | −454.26 |
| 251 | 249.0016 | −564.37 |
| 301 | 299.0011 | −674.25 |

At 301 sites halving the step from .00625 to .003125 reduced the inferred peak by about 24% relative to the coarser value. The coarser value was 32% above the finer one. The two choices of Fourier rescaling agreed within 1.78 × 10⁻¹⁰ decades across all matched values. All 72 comparisons with unscaled controls agreed within 4.41 × 10⁻¹¹ decades. Both implementations integrate torque and share discretization errors. These are computed log magnitudes, far below direct charge subtraction precision.

Extending the sizes tests numerical reach. The more consequential assumption is the initial spectrum. [Paper 05](../../manuscripts/05-charge-scaling.md) allows intermediate labels to wrap even when the raw signed sum is zero. A finite-amplitude slope in a two-wave launch may therefore differ from the asymptotic one.

[Protocol and derivation](protocol.md) · Summary (`summary.csv`) · Checks (`snapshot.txt`)
