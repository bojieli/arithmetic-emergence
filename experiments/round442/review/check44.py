import json
with open('j44.jsonl') as f:
    a=json.loads(next(f))
    assert a['rule']=='orig' and a['pin']==1 and a['ic']=='ball:sol1.2.npz'
    rows=[r for line in f if line.strip() and 'nl' in (r:=json.loads(line))]
assert [r['t'] for r in rows]==list(range(0,20001,100))
for group in [rows,rows[100:]]:
    hits=[r['t'] for r in group if r['nl']]
    print(len(hits),len(group),max(hits))
