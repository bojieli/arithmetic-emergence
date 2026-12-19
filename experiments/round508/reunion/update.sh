set -eu
PY=../../round408/clocks/.venv/bin/python
mier-connect ssh cloudml 'cd /public-tools/r508; tar -cf - *.log *_0.75_0.025_900_840.npz *_1140.npz' |tar -xf -
$PY score.py >score.txt
$PY summarize.py >summary.txt
$PY control.py >control.txt
$PY chart.py
grep '^e150 ' summary.txt|head -11
