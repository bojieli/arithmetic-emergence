from fractions import Fraction as F
import math,json
from pathlib import Path
# Units of fundamental amplitude H=.25 in v log|v|
def terms(K):
 for k in range(1,K+1):
  a=F(2*(-1)**(k+1),k*(k+1))
  for r,s in [(k+1,k),(k,k+1),(k+1,-k),(-k,k+1)]:
   if (r+2*s)%5==0:yield k,(4*r+3*s)//5,r,s,a
def table(K):
 bands=list(terms(K))
 mx=max(abs(z[1]) for z in bands)
 # Beyond mx+2 only the non-aliased indices can match.
 # At each k no more than two active terms remain.
 tail=F(4,K+1)
 out=[]
 for L in range(5,mx+4):
  def err(j):return sum(abs(a) for k,w,r,s,a in bands if k>1 and w%L in (j,L-j))+tail
  a,b=err(1),err(2)
  out.append(dict(L=L,e1=float(a),e2=float(b),angle=2*math.asin(float(a))+math.asin(float(b))))
 return out
if __name__=='__main__':
 out=table(500)
 print(sorted(out,key=lambda z:-z['angle'])[:6])
 print([r['L'] for r in out if r['angle']>=math.pi/5])
 Path('bound.json').write_text(json.dumps(out,indent=1))
