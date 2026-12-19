set -eu
ssh cloudml3 'cd /public-tools/r452; python3 -' <<'PY' >fast.json
import json
a=json.load(open('runs/fast44.args.json'))
assert a['rule']=='orig' and a['dt']==a['light']==.4 and a['ic']=='ball:sol1.2.npz'
rows=[]
for line in open('runs/fast44.light.jsonl'):
    if not line.endswith('\n'):break
    r=json.loads(line)
    rows.append([r['t'],r['N1']+r['N2']])
print(json.dumps([a,rows]))
PY
