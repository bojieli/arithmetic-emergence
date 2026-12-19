from itertools import combinations,product
from pathlib import Path
import json
def make_rot(d,i):
 m=[(j,1) for j in range(d)]
 if i<0:m[0]=(0,-1)
 else:m[i],m[i+1]=(i+1,1),(i,-1)
 return m
def wedge(rot,pairs):
 out=[]
 for a,b in pairs:
  i,s=rot[a];j,t=rot[b]
  out.append((pairs.index(tuple(sorted((i,j)))),s*t*(1 if i<j else -1)))
 return out
def null(d,p,kind,mirror):
 pairs=list(combinations(range(d),2))
 m={'scalar':1,'vector':d,'plane':len(pairs)}[kind]
 piv={}
 for r in range(-int(mirror),d-1):
  rot=make_rot(d,r)
  wh=wedge(rot,pairs)
  target={'scalar':[(0,1)],'vector':rot,'plane':wh}[kind]
  for j,(l,t) in enumerate(wh):
   for i,(k,s) in enumerate(target):
    # covariance C[R i, (wedge R) j] = s*t C[i,j]
    v={l*m+k:1};v[j*m+i]=(v.get(j*m+i,0)-s*t)%p
    v={a:b for a,b in v.items() if b}
    while v:
     a=min(v);b=v[a]
     if a not in piv:
      piv[a]={u:w*pow(b,-1,p)%p for u,w in v.items()};break
     for u,w in piv[a].items():
      v[u]=(v.get(u,0)-b*w)%p
      if v[u]==0:del v[u]
 return m*len(pairs)-len(piv)
rows=[]
for d,p,mirror in product(range(2,9),[3,5,7],[False,True]):
 a,b,c=[null(d,p,k,mirror) for k in ('scalar','vector','plane')]
 assert a==int(d==2 and not mirror) and b==int(d==3 and not mirror) and c>=1
 rows.append(dict(d=d,p=p,mirror=mirror,scalar=a,vector=b,plane=c))
p=5;space=list(product(range(p),repeat=3))
def cross(a,b):
 return tuple((a[i-2]*b[i-1]-a[i-1]*b[i-2])%p for i in range(3))
def dot(a,b):return sum(x*y for x,y in zip(a,b))%p
units=[(1,0,0),(0,1,0),(0,0,1)]
kernels=[[x for x in space if all(dot(c,cross(x,y))==0 for y in units)] for c in space[1:]]
assert all(len(k)==5 for k in kernels)
assert len(set.intersection(*map(set,kernels)))==1
out=dict(dimensions=rows,nonzero_forms=len(kernels),distinct_axes=len(set(map(tuple,kernels))),kernel_size=len(kernels[0]),joint_kernel_size=1)
Path('results.json').write_text(json.dumps(out,indent=1))
print(out['distinct_axes'],[r for r in rows if r['p']==5 and not r['mirror']])
