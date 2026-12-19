set -eu
PY=../../round408/clocks/.venv/bin/python
mier-connect ssh cloudml 'cd /public-tools/r497; until grep -q "^traces wide 36" final.log; do sleep 10; done; tar -cf - cal.csv cal-traces.npz wide.csv wide-traces.npz calrun*.log final.log'|tar -xf -
$PY history.py cal wide ec >history.csv
python3 compare_history.py >hist_summary.txt
$PY summary.py mom cal wide >summary.txt
$PY verify.py mom cal wide ec >verification.txt
$PY filter.py >filter.txt
$PY chart.py
cat verification.txt
