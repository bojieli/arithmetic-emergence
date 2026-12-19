# Continued emission accounts for the lost probe signal

The original R131/refined neutral-projection test exceeded its 5% threshold in three fine-grid cases. A separate continuation containing only the charged source at injection recovered the missing changes.

For each primary preparation let V be the velocity change of the charged probe. We tested V(charged) ≈ V(intact) − V(neutral) + V(no source). The correction for the probe alone avoids counting its own field twice. All four source histories use the same probe. No coefficient was fitted.

For the full coupling the charged-only fraction was 3.689% and 4.820% for lower and upper probes at ε=1, increasing to 4.544% and 5.998% at ε=.5. For the positive blend the corresponding fractions were 4.635% and 4.568%, increasing to 5.939% and 5.710%. Across all eight cases the largest discrepancy relative to the lost velocity change was 3.15 × 10⁻⁷. Relative to the full signal, the largest displacement discrepancy was 9.54 × 10⁻⁸, the gradient discrepancy was 1.46 × 10⁻¹⁰ and the velocity trace discrepancy in relative L² was 1.85 × 10⁻⁸.

The two charged harmonics remain distinct in this affine law. The charged source cannot generate the probe harmonic directly, but it continues to generate neutral field while the probe moves. The response is consistent with weak-field additivity over this short interval. The original neutral-only failures remain failures.

Run `sh replay.sh` here with Python 3. The original acquisition driver is preserved as archived.py. The active charged.py fixes a Python import collision between earlier analyses and loads the frozen forecast in the R131/refined directory. Launch arguments are unchanged. Reacquisition uses `sh launch.sh KEY` for full1, full2, blend1 and blend2.
