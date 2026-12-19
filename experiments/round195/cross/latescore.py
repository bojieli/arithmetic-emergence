from late import latejobs
from score import decode,levels
import json,collections
from pathlib import Path
g=collections.defaultdict(list)
for (tag,j),r in zip(latejobs(),map(json.loads,open('late.jsonl')),strict=True):
 start,a,b,c,d,q,prep,m,nt,gam=j[:10]
 k=50 if start<=405 else 25 if start<=605 else 0
 name=(tag+str(k))if tag!='controls'else 'off' if gam==0 else 'omit'
 target=(a*b-c*d)%5 if tag=='main' else None
 ev=[]
 for i in range(0,len(r)-4,8):
  t,n=map(int,r[i:i+2])
  assert n==(100 if t-start>=792 else 50 if t-start>=392 else 25 if t-start>=192 else 0)
  z=decode(r[i+2:i+8])if n else dict(corrected=None,raw=None)
  ev.append(dict(t=t,n=n,**z))
 g[name].append([start,target,ev,r[-4:]])
for name,v in g.items():
 print(name,len(v),'triggers',sum(len(r[2]) for r in v),'time only797',sum([z['t']for z in r[2]]==[797]for r in v))
 for key in ['raw','corrected']:
  stats=collections.Counter(('quiet'if z[key]==None else 'false') if t==None else 'right'if z[key]==t else 'silent'if z[key]==None else 'wrong'for start,t,ev,last in v for z in ev)
  print(key,stats)
 print('worst error',max((abs(z['s']-levels[t])for start,t,ev,last in v for z in ev if t!=None and z['n']),default=None))
Path('lateresults.json').write_text(json.dumps(g,separators=(',',':')))
