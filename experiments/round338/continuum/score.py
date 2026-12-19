import json,math
from pathlib import Path
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def moments(tag):
 s=Counter({(0,0,0):1});out=[]
 for m in range(8):
  p=[s[0,0,i] for i in range(5)]
  assert p[1]==p[4] and p[2]==p[3]
  out.append((2*p[0]-p[1]-p[2],p[1]-p[2]))
  v=Counter()
  for (x,y,l),w in s.items():
   v[x,y,l]+=4*w
   for h in (-1,1):
    v[(x+h)%5,y,l]-=w
    v[x,(y+h)%5,(l+h*int(tag[x]))%5]-=w
  s=v
 return out
def difference(pair):
 tag,sw=pair.split('/')
 for m,((a,b),(c,d)) in enumerate(zip(moments('01234'),moments(tag))):
  if sw=='1':d=-d
  if a!=c or b!=d:return m,abs((a-c+(b-d)*math.sqrt(5))/2)
 raise AssertionError(pair)
D=json.loads(Path('bounds.json').read_text())
checks=json.loads(Path('verify.json').read_text())
print('K first differences across assignments global lower upper witness curvature gradient max independent error')
for K,G in D.items():
 assert len(G)==168
 counts=Counter(difference(key)[0] for key in G)
 for key,z in G.items():
  assert sum(map(abs,z['w'].values()))<=1+1.e-11
  if 'p' not in z:continue
  p=z['p']
  assert abs(sum(p.values())-1)<1.e-12 and min(p.values())>=0
  assert max(map(int,p))/z['step']<=float(K)
  assert z['lower']<=z['grid']<=z['upper']
  q={int(l):x*x*(1+(l=='0')) for l,x in p.items()}
  assert abs(sum(x*(l/z['step'])**2 for l,x in q.items())/sum(q.values())-z['gradient'])<1.e-11
  assert abs(max(abs(x) for row in checks[K][key]['history'] for x in row)-z['grid'])<1.e-11
 key=min(G,key=lambda u:G[u].get('upper',math.inf))
 z=G[key]
 print(K,dict(sorted(counts.items())),min(v['lower'] for v in G.values()),z['upper'],key,z['curvature'],z['gradient'],max(v['discrepancy'] for v in checks[K].values()))
