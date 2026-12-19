"""Generate raw microscopic impulse supports and scrambled projected graph access."""
from math import gcd,lcm
from random import Random
from observer import recover,contract
from pathlib import Path
import json
def truth(m,s,q):
 g=gcd(m,q)
 a=gcd(m,q*s)
 h=gcd(m,q*s*s)
 return dict(s=s,b=h//a,d=a//g,N=s**3*h//g)
def permute(n,seed):
 p=list(range(n));Random(seed).shuffle(p)
 inv=[0]*n
 for i,u in enumerate(p):inv[u]=i
 return p,inv
def projected(m,s,q,seed,W=None,ordered=False):
 a=gcd(m,q*s);h=gcd(m,q*s*s)
 W=s if W is None else W
 perm,inv=permute(s*s*W*h,seed)
 def idx(x,y,w,c):return perm[(((x%s)*s+y%s)*W+w%W)*h+c%h]
 def neighbors(i):
  j,c=divmod(inv[i],h)
  j,w=divmod(j,W)
  x,y=divmod(j,s)
  out=[idx(x,y,w+1,c),idx(x,y,w-1,c)]
  for t in range(c%a,h,a):
   out.extend((idx(x+1,y,w,t),idx(x-1,y,w,t),idx(x,y+1,w,t+q*x),idx(x,y-1,w,t-q*x)))
  return tuple(out if ordered else sorted(out))
 return neighbors
def emit(m,s,q,seed,X=None,Y=None):
 n=m//gcd(m,q)
 l=lcm(n,s,2)
 X=X or l;Y=Y or l;W=2*s
 N=X*Y*W*m
 p,_=permute(N,seed)
 def edges(k):
  for i in range(N):
   j,z=divmod(i,m)
   j,w=divmod(j,W)
   x,y=divmod(j,Y)
   a=p[i]
   b=p[((((x+k)%X)*Y+y)*W+w)*m+z]
   c=p[((x*Y+(y+k)%Y)*W+w)*m+(z+q*x*k)%m]
   d=p[((x*Y+y)*W+(w+k)%W)*m+z]
   yield a,b
   yield a,c
   yield a,d
 return N,edges(s),edges(1)
def decode(fun):
 try:return recover(fun,0)
 except ValueError as t:return dict(rejected=str(t))
def direct(m,s,q,seed,X=None,Y=None):
 n,long,short=emit(m,s,q,seed,X,Y)
 graph,root=contract(n,long,short)
 try:result=recover(graph.__getitem__,root)
 except ValueError as t:result=dict(rejected=str(t))
 return dict(m=m,s=s,q=q,seed=seed,X=X,Y=Y,size=n,cells=len(graph),truth=truth(m,s,q),result=result)
def cases():
 anchor=[(3,3,0),(3,3,1),(6,3,1),(9,3,1),(9,3,-1),(9,3,3),(5,5,0),(5,5,1),(5,5,2),
   (25,5,1),(25,5,6),(25,5,-1),(25,5,5),(25,5,0),(7,7,1),(49,7,1),(15,5,3),
   (15,3,5),(11,3,2),(12,3,1),(27,9,1),(9,9,1),(3,9,1),(3,9,0),(7,7,2),(15,15,1)]
 return anchor
def main():
 rng=Random(125003)
 rows=[]
 for m,s,q in cases():
  for repeat in range(3):
   seed=rng.getrandbits(32)
   result=decode(projected(m,s,q,seed))
   assert result==truth(m,s,q),(m,s,q,result)
   rows.append(dict(m=m,s=s,q=q,seed=seed,result=result))
 print('small',len(rows),flush=True)
 for m,s,q in [(27,27,1),(2,81,1)]:
  seed=rng.getrandbits(32)
  result=decode(projected(m,s,q,seed))
  assert result==truth(m,s,q)
  rows.append(dict(m=m,s=s,q=q,seed=seed,result=result))
  print('large',result,flush=True)
 raw=[]
 for case in [(3,3,0),(3,3,1),(6,3,1),(9,3,1),(9,3,-1),(9,3,3),(5,5,0),(5,5,1),
              (5,5,2),(25,5,1),(25,5,6),(25,5,5),(7,7,1),(12,3,1)]:
  row=direct(*case,rng.getrandbits(32))
  print('raw',case,row['size'],row['result'],flush=True)
  assert row['result']==row['truth']
  raw.append(row)
 foreign=[]
 for m,s,q in [(5,5,1),(9,3,1),(7,7,1),(5,5,0)]:
  a=projected(m,s,q,rng.getrandbits(32))
  edge=a(0)[0]
  def bad(i):
   if i in (0,edge):return tuple(x for x in a(i) if x not in (0,edge))
   return a(i)
  # mismatched W is a deliberately stretched projected graph, not a cubic cell.
  foreign.append(dict(m=m,s=s,q=q,deleted=decode(bad),
                  stretched=decode(projected(m,s,q,rng.getrandbits(32),W=s+2))))
 for X,Y in [(50,40),(40,50),(42,50)]:
  foreign.append(direct(25,5,1,rng.getrandbits(32),X,Y))
 print('controls',foreign)
 Path('graph.json').write_text(json.dumps(dict(projected=rows,microscopic=raw,controls=foreign),indent=1)+'\n')
if __name__=='__main__':main()
