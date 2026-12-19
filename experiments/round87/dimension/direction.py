from pathlib import Path
from math import fsum,comb
from functools import cache
import json
@cache
def kernel(m,N):
 c=[comb(2*m,m+j)/4**m for j in range(N+1)]
 def mul(x):
  return [(x[j] if j<len(x) else 0)-.5*(x[abs(j-1)]+(x[j+1] if j+1<len(x) else 0)) for j in range(len(x)+1)]
 return c,mul(c),mul(mul(c)),(4**m-2*sum(comb(2*m,m+j) for j in range(1,N+1))-comb(2*m,m))/4**m
def dot(k,v):return fsum((2 if j else 1)*a*b for j,(a,b) in enumerate(zip(k,v)))
def score(records,k,m,n):
 p,q,r=records[k+'_0'],records[k+'_1'],records[k+'_2']
 a,c,e,tail=kernel(m,n)
 B,C,D,E=dot(a,q),dot(a,r),dot(c,p),dot(e,p)
 ratio=C*D*D/(B*B*E)
 return dict(m=m,n=n,tail=tail,B=B,C=C,D=D,E=E,ratio=ratio,estimate=min([2,3,4],key=lambda d:abs(ratio-3*d/(d+2))))
def load():
 data={}
 for line in Path('direction.txt').read_text().splitlines():
  k,*v=line.split();data[k]=list(map(float,v))
 return data
if __name__=='__main__':
 data=load()
 from dircases import graph
 rows=[]
 for k,v in graph().items():
  for m in [300,600]:
   r=score(data,k,m,208)
   rows.append(dict(r,id=k,**v))
   if m==600:print(k,v['d'],v['mode'],*[f'{r[x]:.5g}' for x in ['C','E','ratio']],r['estimate'])
 Path('direction.json').write_text(json.dumps(rows,indent=1)+'\n')
