import math,cmath,json,sys
from pathlib import Path
partial='--partial' in sys.argv
path=Path('samples.part' if partial else 'samples.txt')
d={}
for line in path.read_text().splitlines():
 v=line.split()
 if partial and len(v)<1900:continue
 key=tuple(map(int,v[:5]))
 assert key not in d
 d[key]=list(map(float,v[5:]))
if not partial:assert len(d)==2268
out=[]
for blank in (0,1):
 for t in range(180,301,15):
  for a in range(5):
   for b in range(5):
    def read(x,y,j=0):return d[blank,x,y,j,t]
    if partial and (blank,a,b,3,t) not in d:continue
    data=[read(a,b,j) for j in range(4)]+[read(a,-1,j) for j in range(4)]+[read(-1,b),read(-1,-1)]
    assert len(set(map(len,data)))==1
    vals=[0j]*5;powers=[0.]*5
    for l in zip(*data):
     x,y,n,m,X,Y,N,M,s,r=l
     raw=complex(x,-y);bs=complex(s,-s);ref=complex(X,-Y);null=complex(r,-r)
     anti=complex(x-n,m-y)*.5;co=complex(X-N,M-Y)*.5
     for i,z in enumerate([raw,raw-bs,raw-bs-ref+null,anti,anti-co]):
      vals[i]+=z*z;powers[i]+=abs(z)**2
    def decode(q):return round(cmath.phase(q)*5/(2*math.pi))*3%5 if abs(q)>1e-24 else None
    answer=list(map(decode,vals))
    out.append(dict(blank=blank,t=t/5,a=a,b=b,pred=answer,power=powers,correct=[int(v==a*b%5) for v in answer]))
for blank in (0,1):
 for nonzero in (0,1):
  r=[u['correct'] for u in out if u['blank']==blank and (not nonzero or u['a']*u['b'])]
  print(blank,nonzero,len(r),list(map(sum,zip(*r))))
if not partial:
 assert len(out)==450
 Path('results.json').write_text(json.dumps(out,indent=1))
