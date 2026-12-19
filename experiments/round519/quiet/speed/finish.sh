set -eu
mier-connect ssh cloudml 'cd /public-tools/r519; test "$(wc -l <check0242.log)" = 2 && test "$(wc -l <check0243.log)" = 2 && tar -cf - speed_*_0.024_*.npz check024?.log'|tar -xf -
py=../../../round408/clocks/.venv/bin/python
"$py" analyze.py >results.txt
"$py" intermediate.py >verify024.txt
"$py" chart.py
"$py" - <<'PY'
import csv,xml.etree.ElementTree as et
et.parse('speed.svg')
r=list(csv.DictReader(open('data.csv')))
assert len(r)==48
assert all(s['timing']=='True' for s in r)
assert all((s['reunion']=='False')==(s['profile'] in 'CD' and s['v']=='0.032') for s in r)
assert [s for s in open('verify024.txt') if 'forecast' in s]==list(open('prediction024.txt'))
PY
