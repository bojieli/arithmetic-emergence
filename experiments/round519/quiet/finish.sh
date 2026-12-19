set -eu
mier-connect ssh cloudml 'cd /public-tools/r519; while [ "$(wc -l <fourth2.log)" -lt 4 ] || [ "$(wc -l <fourth3.log)" -lt 4 ];do sleep 3;done'
sh inspect.sh >all_validation.txt
PY=../../round408/clocks/.venv/bin/python
$PY compare_quad.py >quad_trajectory.txt
$PY quad_chart.py
$PY check_runs.py >check_runs.txt
grep '^quad' all_validation.txt
cat quad_trajectory.txt check_runs.txt
