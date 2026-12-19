from leading import *
from math import comb
def jets(tag,limit=10):
 s=Counter({(0,0,0):1});out={x:[] for x in sites}
 for m in range(limit+1):
  for x in sites:out[x].append([s[x%5,1,k] for k in range(5)])
  v=Counter()
  for (x,y,z),w in s.items():
   v[x,y,z]+=4*w
   for h in (-1,1):
    v[(x+h)%5,y,z]-=w
    v[x,(y+h)%5,(z+h*int(tag[x]))%5]-=w
  s=v
 return out
def gram(a,b):
 p=[sum(a[i]*b[(i-j)%5] for i in range(5)) for j in range(5)]
 return 4*p[0]-sum(p[1:]),p[1]+p[4]-p[2]-p[3]
A=jets(ref)
def detect(B,x):
 lo=abs(x)+1
 for k in range(2*lo,len(B[x])+lo):
  G=[]
  for m in range(lo,k-lo+1):
   h=gram(A[x][m],A[x][k-m]);q=gram(B[x][m],B[x][k-m])
   G.append(((h[0]-q[0])*comb(2*k,2*m),(h[1]-q[1])*comb(2*k,2*m)))
  if any(a or b for a,b in G):
   z=[sum(v) for v in zip(*G)]
   return k,z if any(z) else None
 return None
if __name__=='__main__':
 out={};counts=Counter()
 for tag in alts:
  B=jets(tag)
  v={x:detect(B,x) for x in sites}
  k=min([u[0] for u in v.values() if u is not None and u[1] is not None],default=0)
  counts[k]+=1;out[tag]=dict(k=k,jets=v)
 print(counts)
 for x in sites:print(x,Counter((v['jets'][x][0] if v['jets'][x] else None) for v in out.values()))
 print('unresolved', [q for q,item in out.items() if not item['k']][:20])
 print('two outer',Counter(min([v['jets'][i][0] for i in (-2,2) if v['jets'][i] and v['jets'][i][1]],default=0) for v in out.values()))
 Path('exact.json').write_text(json.dumps(out))
