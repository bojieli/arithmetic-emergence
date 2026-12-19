set -eu
ssh cloudml3 'cd /public-tools/r468 && python3 -' <<'PY' >data.tmp
import glob,json
for p in sorted(glob.glob('runs/*.args.json')):
 a=json.load(open(p))
 assert a['rule']=='orig' and a['pin']==1
 rows=[]
 for line in open(a['out']+'.light.jsonl'):
    if not line.endswith('\n'):break
    r=json.loads(line)
    rows.append([r['t'],r['E'],r['N1']+r['N2'],r['N2']-4*r['N1'],r.get('Ec50'),r['Y0']])
 if rows:print(json.dumps([a,rows]))
PY
mv data.tmp data.jsonl
python3 score.py >results.txt
cat results.txt
