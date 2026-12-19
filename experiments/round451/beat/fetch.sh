#!/bin/sh
set -eu
ssh cloudml3 'cd /public-tools/r410; python3 -' <<'PY' >data.tmp
import json
for name in ('r439_orig_j38','r439_orig_j44','r441_w0.391000','r441_w0.388200'):
    p='runs/'+name
    a=json.load(open(p+'.args.json'))
    assert (a['rule'],a['N'],a['dt'],a['dx'],a['NY'],a['pin'],a['light'])==('orig',256,.4,2,1,1,10)
    data=[]
    for line in open(p+'.light.jsonl'):
        if not line.endswith('\n'):break
        d=json.loads(line)
        assert d['t']==10*len(data)
        data.append({k:d[k] for k in ['t','N1','N2','Y0']})
    print(json.dumps([name,a,data]))
PY
mv data.tmp data.jsonl
