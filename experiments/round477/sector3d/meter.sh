set -eu
mier-connect ssh cloudml2 -- 'cd /tmp/r477 && python3 -' <<'PY' >snapshot.tmp
import json,glob
for p in sorted(glob.glob('runs/*.args.json')):
 a=json.load(open(p))
 rows=[]
 for l in open(a['out']+'.light.jsonl'):
    if not l.endswith('\n'):break
    r=json.loads(l)
    rows.append([r.get(k) for k in ['t','E','yvar','Ec25','Ec50','Em50','N1','N2','nl']])
 if rows:print(json.dumps([a,rows]))
PY
mv snapshot.tmp snapshot.jsonl
python3 score.py >results.txt
cat results.txt
