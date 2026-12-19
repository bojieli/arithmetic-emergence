set -eu
cd "$(dirname "$0")"
python3 -B echo.py
python3 -B - <<'PY'
import csv
x=list(csv.DictReader(open('traces.csv')))
assert len(x)==24001
for k,a in [('S3',0),('RP3',1),('Poincare',1),('Prism',1)]:assert abs(float(x[12000][k])-a)<1e-9
for k,t in [('Poincare',2400),('Prism',400)]:
 assert abs(float(x[t][k]))>.00001
PY
