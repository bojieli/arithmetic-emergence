from choose import *
from fractions import Fraction as F
def series(tag):
 f=list(map(int,tag));v=[1]+[0]*124
 I=lambda x,y,z:25*(x%5)+5*(y%5)+z%5
 adj=[(I(x+1,y,z),I(x-1,y,z),I(x,y+1,z+f[x]),I(x,y-1,z-f[x])) for x,y,z in itertools.product(range(5),repeat=3)]
 M=[]
 for k in range(32):
  assert v[1]==v[4] and v[2]==v[3]
  M.append([v[0],v[1],v[2],sum(v[:5])])
  v=[4*x-v[a]-v[b]-v[c]-v[d] for x,(a,b,c,d) in zip(v,adj)]
 return list(zip(*M))
def mul(A,B):
 a,b=A;c,d=B
 return (a*c+b*d,a*d+b*c-b*d)
def conv(x,y,k):
 z=[mul(x[j],y[k-j]) for j in range(k+1)]
 return tuple(sum(math.comb(k,j)*u[i] for j,u in enumerate(z)) for i in range(2))
def first(x,y):
 return next((j for j,(a,b) in enumerate(zip(x,y)) if a!=b),None)
def modes(tag):
 a,b,c,n=series(tag)
 return [[(v,0) for v in n],[(x-z,y-z) for x,y,z in zip(a,b,c)],[(x-y,z-y) for x,y,z in zip(a,b,c)]]
orig=modes(r['ref'])
results={}
for tag in tags:
 row=modes(tag);assert row[0]==orig[0]
 gap=[[first(row[j],orig[k]) for k in (1,2)]for j in (1,2)]
 neutral=[next((i for i in range(32) if conv(row[1],orig[k],i)!=conv(row[2],orig[3-k],i)),None) for k in (2,1)]
 if tag!=r['ref']:assert all(v is not None for s in gap for v in s)
 results[tag]=dict(gap=gap,no_neutral=neutral)
from collections import Counter
print('gaps',Counter(v for t in results.values() for s in t['gap'] for v in s))
print('no neutral',Counter(v for t in results.values() for v in t['no_neutral']))
print([tag for tag,t in results.items() if None in t['no_neutral']])
Path('exact.json').write_text(json.dumps(results,indent=1))
