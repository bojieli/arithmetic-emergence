# Analysis scripts for rounds 439–441

Copied out of a session scratchpad (which gets cleared). All read
`/public-tools/r410/runs/<name>.light.jsonl` on **cloudml3** and run with `python3 -I`.

| script | purpose |
|---|---|
| `multiper.py` | **Run this first on any new run.** Autocorrelates the detrended N1+N2 series and lists every period with autocorr > 0.30. Without it you will mis-fit — see HANDOFF §3. |
| `period.py` | Single dominant period plus the "5 periods needed" check. |
| `fit5.py` | **Period-aware decay fit.** Requires ≥5 periods in the window, discards the transient first half. Edit the `PER` dict with periods from `multiper.py`. |
| `fit440.py`, `boxfit.py` | Earlier fitters, kept only for provenance — they lack the period gate and produced withdrawn numbers. **Prefer `fit5.py`.** |
| `objvchg.py` | Separates **object decay (F, nl) from charge non-conservation (N1+N2)**, with energy as the control. This is the script behind HANDOFF §4. |
| `masses.py` | Rebuilds the 25-cell twisted Laplacian and checks masses against closed forms. Confirms m2 = sqrt((5-sqrt5)/16) exactly; m1 matches no eigenvalue. |
| `predper.py` | Tests the beat prediction period = pi/|2w - m1 - m2| against measured peaks. |
| `m1fit.py` | **Inverts the beat relation per run to extract m1 independently**, then searches for a closed form. The round441 result. |
| `watchper.py` | Polls the two prediction runs and prints MATCH/MISMATCH once each has ≥10 predicted periods. **This is what to run to settle round441.** |
| `solvew.py` | `python3 -I solvew.py <src.npz> <w1,w2,...> "<outpattern%.6f.npz>"` — continues a radial profile to chosen omega on Grid(3,300,0.05) and writes a `ball:`-compatible npz. Used to make `solw0.388200.npz` and `solw0.391000.npz`. |

**Caution:** `watchper.py` has `M1=0.359201` hard-coded from the j38/j44 inversion. That is the quantity under test —
do not re-fit it from the new runs and then call the agreement a confirmation.
