from pathlib import Path
import json,sys
q=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'results.json').read_text())
old=json.loads(Path('launches.json').read_text())
scores=[]
for d,v in q.items():
 assert max(v['checks'].values())<1.e-10
 for label in ('rest','moving'):
  row=v[label]
  p=row['positive']['mean']-row['negative']['mean']
  assert abs(p-old[d][label][-1]['patch'])<1.e-14
  for k in ('phase','point'):
   for i in range(2):
    vals=[a-b for a,b in zip(row['positive'][k][i],row['negative'][k][i])]
    mean=sum(vals)/5
    assert abs(mean-row[k]['average'][i])<1.e-14
    if k=='phase':scores.append((mean*p<0,abs(mean)>1.e-6,abs(mean/p+1)<.2))
print([sum(c) for c in zip(*scores)],sum(all(r) for r in scores))
