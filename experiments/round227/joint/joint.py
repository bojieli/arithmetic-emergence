from blind import bank
import json,random,math
from pathlib import Path
from formula import k,C,J,D,eps,ell,terms as simple
from functools import cache
def shift(i,a,j,L):
 w,b=L
 v=list(i);v[a]+=j
 t,v[2]=divmod(v[2],w)
 v[0]=(v[0]+12*b*t)%24
 v[1]%=12
 return tuple(v)
s=Path('formula.py').read_text()
exec(s[s.index('O='):s.index('tables=')])
tables={(w,b):geometry((w,b))for w in (14,16,18,20,24,26,28,30)for b in range(2)}
exec(s[s.index('@cache'):s.index('def first')])
for m in range(1,13):
 for h in (4,7.5):
  u=J/C;mu=h/m
  f=(1+(u*mu)**2)**(-.5)
  removed=2*D*mu**2*u**3*.2*k*(f+.5*f**3)
  for c in tables:
   even=terms(c,m,h)[1];ref=simple(12,m,h)[1]
   assert abs(even-ref+(removed if c==(14,0)else 0))<1e-14*ref
def infer(x,h,sigma,noisegate):
 a,b=x[:2]
 odd=(a-b)/2-h*ell
 q=sorted((abs(odd-simple(12,m,h)[0]),m)for m in range(1,13))
 e,m=q[0];sep=q[1][0]-e
 u=[(y-z)/.08 for y,z in zip(x[2:122],x[122:])]
 d=sorted((max(abs(u[i]-v[i])for i in range(2,80)),case,v)for case,v in bank if m%case[0]==0)
 best,(r,w,f),v=d[0];gap=d[1][0]-best
 coeff=terms((w,f),m,h)[1];gamma=(a+b)/2/coeff
 t=sigma if noisegate else 0
 tol=max(1e-8,4*t/coeff)
 gate=e<max(1e-11,4*t) and sep>=3*t and -tol<=gamma<=.08+tol and best<1e-6 and gap>1e-6
 held=max(abs(v[i]-u[i])for i in range(80,120))
 return [m,r,w,f,gamma,gate,e,best,gap,held]
def main():
 rng=random.Random(4433)
 base=[json.loads(l)for l in open('blind.jsonl')]
 out={'original':[(0,[infer(x,4,0,False)for x in base])]}
 rec=[json.loads(l)for l in open('fresh.jsonl')]
 for h,j in [(4,0),(7.5,2)]:
  out[str(h)]=[(s,[infer([v+s*rng.gauss(0,1)for v in x[j:j+2]+x[4:]],h,s,j>0) for x in rec])for s in [0,1e-11,1e-10,1e-9,1e-8]]
 Path('joint.json').write_text(json.dumps(out))
if __name__=='__main__':main()
