# R1267 • Radial scaling and robustness

[Design](protocol.md) · [Time sensitivity](refine.md) · [CUDA solver](scale.cu) · [Scoring](score.py)

Four hosts run one worker per GPU in /dev/shm/ae1267. Only use mier-connect ssh and the four aliases in fetch.py. The user has reserved cloudml3 for training. The launch arguments to bash start.sh are 0 4 on cloudml, 4 8 on cloudml2, 12 8 on cloudml4 and 20 4 on cloudml5. Do not relaunch active jobs. Queue logs track each batch. Results in shared memory must be copied before shutdown. Run python3 fetch.py from this directory, then python3 score.py. Separate follow-up jobs use python3 refine.py with local GPU and global rank.

Each output row gives internal cycle size, observation time, step, seed, launch type (0 pure, 1 equal highest, 2–5 random with relative norm 10^-3 through 10^-12), amplitude index j and maximum fractional torque integral. A batch has 96 trajectories. Pure and highest-mode cases repeat deterministically across seeds. Do not count these as independent replications. Among stochastic launches the random direction is shared within each seed and size. The summary uses the ratio of median errors across seeds. Only terminal times enter the summary. Missing or underflow-prone ratios are marked with a dash.

The 100-unit, 1000-unit and 10000-unit stages contain 272, 544 and 80 batches respectively. Long-run timings are subject to numerical checks. No cloudml3 workload is included.

The additional 51 time-step checks run on the same devices. monitor.py copies completed batches every three minutes. Use python3 robust.py and python3 sensitivity.py for complete-group statistics and step checks. The CPU comparison python3 audit.py reuses the earlier double-precision CPU torque integrator with strict floating-point operations. It shares the analytic torque formula. It cannot verify that formula independently.
