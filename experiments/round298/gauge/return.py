from decimal import Decimal as D,getcontext
from collections import defaultdict
from pathlib import Path
from paths import closed
import json
getcontext().prec=72
K0=D('.20890894205034952')
def run(f,d,N):
 K=K0/d**2;H=1+K0-K
 p={};q={(0,0,0,0):D(1)};out=[]
 for t in range(8):
  r=defaultdict(D)
  a=2+D('.04')*(D('-.8')+D('.2')*D('35.209983648649875' if t%4 in (1,2) else '84.79318771573914').ln()-6*(1+K0))
  for key,u in q.items():
   x,y,w,z=key;r[key]+=a*u
   for j in (-5,-1,1,5):
    h=D('.04')*u*(K if abs(j)==1 else H)
    r[(x+j)%N,y,w,z]+=h
    r[x,(y+j)%N,w,(z+j*f[x%5])%5]+=h
    r[x,y,(w+j)%N,z]+=h
  for key,u in p.items():r[key]-=u
  q,p=r,q
  out.append(q[0,0,0,0])
 return out
def test():
 result={}
 for d in [1,2]:
  ref=(0,1,2,3,4);a=run(ref,d,15)
  for v in [(0,1,3,2,4),(0,3,1,2,4),(0,2,3,4,1)]:
   b=run(v,d,15)
   before=max(abs(x-y) for x,y in zip(a[:7],b[:7]))
   predicted=(D('.04')*K0/d**2)**8*(closed(ref)[-1]-closed(v)[-1])
   observed=a[7]-b[7]
   print(d,v,before,observed,predicted,flush=True)
   assert before<D('1.e-60') and abs(observed/predicted-1)<D('1.e-40')
   result[f'{d}/{v}']=dict(reference=str(a[7]),other=str(b[7]),diff=str(observed),pred=str(predicted))
 Path('returns.json').write_text(json.dumps(result,indent=1))
if __name__=='__main__':test()
