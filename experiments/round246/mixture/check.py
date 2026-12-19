import json,sys
from pathlib import Path
q=json.loads(Path('measured.json').read_text())
data=json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else q
assert len(q)==len(data)==24
for ref,row in zip(q,data):
 assert all(row[k]==ref[k] for k in ['r','d','speed','action'])
 assert max(abs(x-y) for x,y in zip(ref['threshold'],row['threshold']))<1.e-7
 assert all(abs(v['rate']/w['rate']-1)<1.e-7 for v,w in zip(row['scan'],ref['scan']))
 assert row['peak']<.1 and row['threshold'][1]-row['threshold'][0]<2.4e-8
 assert abs(row['coarse']-sum(row['threshold'])/2)<1.e-7 and abs(row['coarse']-row['angular'])<1.e-7
 assert (row['reference'] or 0)<1.e-7
for d in (8,32,64):
 for v in (.68,.9):
  a=[r for r in data if r['d']==d and r['speed']==v]
  print(d,v,min(x['threshold'][0] for x in a),min(x['threshold'][1] for x in a),min(x['max_gap'] for x in a))
