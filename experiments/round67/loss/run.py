from pathlib import Path
from itertools import islice
import json
def load(h):
 data={}
 for l in h:
  v,u,N,m,t,a,b,o,c,x,y,tot,local,fixed,mirror=map(float,l.split())
  if v and m<2 and 240<=t<=300:
   data.setdefault((v,m,a,b),[]).append((abs(c-o),tot,local,fixed,mirror))
 return data
with open('../../round66/mesh/samples.txt') as f: d=load(islice(f,180000,None))
with open('../transfer/samples.txt') as f: d.update(load(f))
out=[]
for v in sorted({k[0] for k in d}):
 rows=[]
 for a in range(5):
  for b in range(5):
   metrics=[(s/10,2*l/T,l/bl[2],l/(2*f),l/(2*g)) for (s,T,l,f,g),bl in zip(d[v,0,a,b],d[v,1,a,b])]
   assert len(metrics)==61
   ratios=[min(x) for x in zip(*metrics)]
   rows.append(dict(a=a,b=b,ratios=ratios,fail=[j for j,x in enumerate(ratios) if x<=1]))
 print(v,sum(not x['fail'] for x in rows),[sum(i in x['fail'] for x in rows) for i in range(5)],'shares',[round(x['ratios'][1]/2,3) for x in rows if x['b']==0])
 out.append(dict(v=v,rows=rows))
Path('results.json').write_text(json.dumps(out,indent=1))

rows=[y for r in out for y in r['rows']]
assert sum(bool(r['fail']) for r in rows)==120
assert [sum(i in r['fail'] for r in rows) for i in range(5)]==[0,110,0,120,10]
