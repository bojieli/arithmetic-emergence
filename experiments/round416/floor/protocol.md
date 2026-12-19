# Does the relativistic symmetry error keep falling as h^4, or hit a time-step floor?

Extends R398/boost by one spatial refinement. Same frozen R390 mean-subtracted profile, R=32, box 12 widths, seed 0,
massless rule (mu=0), measurements at t=0,2,4,8,16,32,64, peak over seven samples. The existing CuPy solver gpu.py on
cloudml2:/tmp/boost398.ebJkscJO is reused unchanged; only h and dt change.

Motivation. The published R398 peak nested-boost errors at dt=1/32 were 7.97385e-2, 6.99394e-3, 4.42153e-4, 2.81993e-5,
8.14070e-7 at h=1, 1/2, 1/4, 1/8, 1/16. The successive ratios are 11.4, 15.8, 15.7 and 34.6. The first three support
h^4. The last exceeds 16, which suggests either a subleading term or that two error sources are crossing. Since dt was
held at 1/32 throughout, the time-step error should eventually dominate and the sequence should flatten, not accelerate.

Predictions fixed before running.
- If spatial error still dominates at h=1/32 with dt=1/32, the peak error should be near 8.14e-7/16 = 5.1e-8.
- If a dt-limited floor has been reached at dt=1/32, the h=1/32 value should instead sit close to the h=1/16 value,
  and halving dt to 1/64 should drop it substantially.
- Decision rule: compare the two dt values at h=1/32. A ratio below 1.3 means the error is spatially limited and the
  h^4 reading stands. A ratio above 3 means the h=1/16 point was already time-step limited, so the quoted 0.000179%
  figure understates the true spatial convergence and the exponent must be refitted using only dt-converged points.

Scope. This measures one nested Poisson-bracket symmetry residual on a frozen profile. It is not a clock measurement,
not a force, and not a statement about bound objects. Grid n = 12290 per varying axis, five counter values, double
precision, about 5.6 GB per field array.

Replay: on cloudml2, cd /tmp/boost398.ebJkscJO && PYTHONPATH=lib13 CUDA_VISIBLE_DEVICES=<gpu> python3 gpu.py .03125 0 <dt> 12
