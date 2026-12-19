# R1429 analysis corrections

The original files are in original/. The GPU runs use the original equations and inputs. No protocol, pass threshold or choice of spectral band changed.

Before scoring the first output, the local summary review found references to parOdd, parEven and residuals absent from this experiment. The loop also repeated aggregate counts for every row. The corrected local score.py reports each noise level once per mesh, checks all three arms per decision and saves paired.csv. test_summary.py exercises a failed negative sign with the actual field names on a synthetic fixture. The monitor now expects 1920 numerical comparisons from 24 batches × 8 controls × 10 quantities.

On cloudml GPU 0, seed 3201 completed simulation and failed during JSON serialization. The observer graph had overwritten the perpendicular Fourier vector named g. The analyzer now stores that vector as perp_fft. repair.py checked the old hashes, backed up the old analyzer and manifest, installed the two-line correction and verified the new hashes on all four hosts. This is the only trajectory already saved when the correction was installed. Its .out was recovered by rerunning only the analyzer on the existing raw file. The zero-byte .part and traceback are from the failed analysis. The GPU advanced independently to R1434.

Use freeze.sha256 locally and remote.sha256 for the worker directories, where the local-only scorer is unused and remains the original. audit.py independently evaluates all bins in the specified frequency range by direct Fourier summation with a least-squares trend. On seed 3201 it verifies the raw hash, agrees on .01130973355 and reproduces the perpendicular-to-full ratio .08646405213 within 3.1×10⁻¹³. The 80 numerical control comparisons matched exactly.
