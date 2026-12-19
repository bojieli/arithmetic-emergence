# Replay and data guide

Use this directory as the working directory with Python 3, a C++17 compiler and a system LAPACK providing zheev. Run

    python3 build.py
    python3 free.py 0 1 2 3 4 5 7 8 9 10 11
    python3 analysis.py
    python3 counter.py
    python3 ball.py
    python3 run.py

The last command scores all archived direct runs and lists absent cases. The free modes use system LAPACK via Python ctypes. A tiny independent five-real-counter calculation is compared to the direct representation for phases 7 and 8. Its real-space ball is centered at zero, so only rest balls are compared in that check. A separate free-field test compares every observer sphere at T=30 for cases for which the four-step recurrence ends at that time. The copied R149.json is the matching anisotropic parameter row from R149/competition/held.json. The independent delay ratios and enclosure bounds are checked against it.

## New direct evolution

Use a fresh copy without direct .txt and .part output files. Only use GPU3 when reserved and free. The configured host is the SSH alias cloudml with /usr/local/cuda/bin/nvcc, and CUDA_VISIBLE_DEVICES is set to 3. The driver verifies available memory, compiles the kernel in its own remote temporary directory and removes it after exit. At 1200³ sites, the main arrays occupy 72 bytes per site and require about 116 GiB, plus scratch, allocation overhead and CUDA context. The host must also support the 1200³ grid. All calculations use double precision.

    bash pipeline.sh
    python3 gpu.py z2 z3 z4 z5
    python3 run.py
    python3 gpu.py a2 a3 a4 a5
    python3 run.py

The first script tests the tiny cases, the two primary free cases, their active comparisons, the anisotropic free cases and their active comparisons in order. The z prefix requests γ=0, a requests nonzero γ, b requests both. The archived timed handover script awaitgate.py belongs only to the original reservation. The optional positive branch has a separate launcher and is independent of these jobs. The spectral comparisons at d=8, L=120 are not supported by the full-volume CUDA executable.

## Labels and rows

In hJkKgG, J is the phase, integer K is 10 times the launch wave number on phases 0–8 and 1000 times on phases 9–11, and G is 1000γ. Each .json alongside a .txt contains the complete setup. The exact label table is in design.py. Phases 0,1 are d=2 and periods 90,120. Phases 2,3,4 use L=60 and d=1,2,4. Phase 5 is a narrower cutoff, d=2, L=120. Phase 6 is unused. Phases 7 and 8 are tiny checks. Phase 9 is the anisotropic pulse at d=2, L=120 and phases 10,11 the free references at d=8, cadence .4 and .1.

Rows following D in the direct .txt files have the following zero-based fields. A STOP record gives the first invalid tick if present.

| Index | Quantity |
|---|---|
| 0 | Tick |
| 1–4 | Spatial averages of canonical intensity I, signed charge Q, momentum norm squared P and the magnitude of the negative part of Q |
| 5–8 | Mean neutral deviation, its mean square, mean projected Q, mean two-slice action divided by δ |
| 9–10 | Peak unscaled sum of absolute neutral and charged amplitudes, peak absolute neutral deviation |
| 11–14 | Circular positions for Q and I, their normalized resultant magnitudes |
| 15–24 | Real and imaginary clock signals for nominal group path, metadata drift, Q center, I center and fixed origin |
| 25–40 | For the first four paths, ball sums I/I_total, Q/Q_total, P/P_total and negative magnitude/Q_total |
| 41–44 | Projected Q center, resultant and complex signal |
| 45–48 | Same four ball observables about projected Q center |

The spectral records .spec use tick, I, Q, P, the four position and resultant fields, the five complex signals, projected position, projected resultant, projected signal and projected Q. The sphere files .ball use JSON. See [method.md](method.md) for normalizations. See flux, branch, branch/shape and branch/shape/blend for additional free controls and replay instructions.
