from array import array
from pathlib import Path
import math,cmath,subprocess,tempfile,json
src=Path('../../round107/arithmetic')
def solve(L,q,data):
 d=array('d',data)
 assert len(d)==36*4*L
 z={};p={};correct=blank=shift=0
 for i in range(36):
  a=i//6-1;b=i%6-1
  v=d[(4*i+3)*L:(4*i+4)*L]
  z[a,b]=math.fsum(v)/L
  y=2/L*sum(x*cmath.exp(-1j*math.tau*j/L) for j,x in enumerate(v))
  p[a,b]=abs(y)
  if min(a,b)<0:blank+=abs(y)<1e-10
  else:
   correct+=abs(y)>1e-10 and round(cmath.phase(y)*5/math.tau)%5==q*a*b%5
   if L==60:shift+=round(cmath.phase(y*cmath.exp(1j*math.tau/5))*5/math.tau)%5==q*a*b%5
 active=[(a,b) for a in range(5) for b in range(5)]
 v=[z[i] for i in active]
 miss=max(abs((z[a,b]-z[a,-1]-z[-1,b]+z[-1,-1])/z[a,b]) for a,b in active)
 return [L,q,correct,blank,shift,miss,min(v),max(v),min(p[i] for i in active),max(x for i,x in p.items() if min(i)<0)]
out=[]
for i in range(12):
 out.append(solve((12,24,36,60)[i//3],(1,-1,0)[i%3],(src/f'{i}.bin').read_bytes()))
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/field'
 subprocess.run(['c++','-O3','-std=c++17',str(src/'solve.cpp'),'-o',exe],check=True)
 for L in [48,72]:
  for q in [-2,2]:out.append(solve(L,q,subprocess.check_output([exe,str(L),str(q),'10','.001'])))
for r in out:print(*r)
Path('results.json').write_text(json.dumps(out,indent=1))
