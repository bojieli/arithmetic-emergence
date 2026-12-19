set -eu
tar cf - measure.py summary.py standscore.py standing_windows.py|ssh cloudml3 'cd /public-tools/r481 && tar xf - && export OPENBLAS_NUM_THREADS=1 && python3 measure.py *_12000.npz *_50000.npz >features.txt && python3 summary.py >summary.txt && python3 standscore.py >standing.txt && python3 standing_windows.py >windows.txt'
ssh cloudml3 'cd /public-tools/r481; tar czf - summary.txt standing.txt windows.txt standing_*.npz features.txt feature_*.npz energy_*.npz *.log' | tar xzf -
