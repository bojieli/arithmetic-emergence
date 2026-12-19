# Remote volume centers

fetch.py imports the exact R957 center function on the remote host through mier-connect ssh. It transfers complete time and vector records and three volume center trajectories per run. The complete volume files stay on their original hosts with local SHA256 records. Only finalized outputs with .txt are selected. The R1046 rest M local and remote centers agreed bitwise in value at all three apertures (verification (`verify.log`)). This function assumes the R957 volume sampling lattice.

Run fetch.py 1025 time cloudml4 cloudml5 or fetch.py 1032 radial cloudml4 here. From each result folder run ../../round408/clocks/.venv/bin/python ../../round1063/compact/check.py. This uses the respective frozen evaluate.py rate function, supplying precomputed centers if available. It explicitly scores signed residuals and removes the inherited extrapolation diagnostic.
