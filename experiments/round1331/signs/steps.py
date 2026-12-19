from pathlib import Path
from collections import defaultdict
from statistics import median
import csv
traces=defaultdict(dict)
for f in Path('../../round1312/crossover/results').glob('*/*.out'):
 for line in f.read_text().splitlines():
  n,t,d,s,m,e,j,k,p,y,q=map(float,line.split())
  if m==2 and e==6:
   traces[int(n),int(s),int(j)][d,k,t]=y
rows=[]
for (n,s,j),z in sorted(traces.items()):
 if len(z)<40:continue
 assert len(z)==40
 for label,sign in [('even',1),('odd',-1),('positive',0),('negative',None)]:
  def values(d):
   return [(z[d,1,t]+sign*z[d,-1,t])/(2 if sign else 1) if sign is not None else z[d,-1,t] for t in range(100,1001,100)]
  f,c=values(.0125),values(.025)
  peak=lambda a:max(map(abs,a))
  rows.append(dict(n=n,seed=s,j=j,label=label,history=peak([x-y for x,y in zip(f,c)])/peak(f),amplitude=abs(peak(c)/peak(f)-1)))
with open('steps.csv','w') as out:
 w=csv.DictWriter(out,rows[0]);w.writeheader();w.writerows(rows)
for n in [25,51,101]:
 for label in ['even','odd','positive','negative']:
  a=[r for r in rows if r['n']==n and r['label']==label and r['seed']!=1 and r['j']>=8]
  if a:print(n,label,len(a),'relative history median,max and peak median,max',*[v for k in ['history','amplitude'] for v in [median(x[k] for x in a),max(x[k] for x in a)]])
