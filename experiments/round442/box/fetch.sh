set -eu
ssh cloudml3 'cd /public-tools/r410 && python3 -' <<'PY' >snapshot.tmp
import json
for name in ['r439_orig_j38','r441_box256','r441_box384','r441_box448','r440_ny5_orig']:
    p='runs/'+name
    a=json.load(open(p+'.args.json'))
    assert (a['rule'],a['ic'],a['dx'],a['dt'],a['pin'],a['NY'],a['T'])==('orig','ball:sol1.0.npz',2,.4,1,5 if 'ny5' in name else 1,20000)
    full={}
    for line in open(p+'.full.jsonl'):
        if line.endswith('\n'):
            r=json.loads(line)
            full[r['t']]=r['lumps']
    rows=[]
    for line in open(p+'.light.jsonl'):
        if not line.endswith('\n'): break
        r=json.loads(line)
        t=r['t']
        if 'F' in r and t not in full: break
        assert t==10*len(rows)
        rows.append([t,r['N1']+r['N2'],r['E'],r.get('F'),full.get(t)])
    print(json.dumps([a,rows]))
PY
mv snapshot.tmp snapshot.jsonl
python3 spectrum.py > results.tmp
mv results.tmp results.txt
cat results.txt
