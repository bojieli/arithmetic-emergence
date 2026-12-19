from pathlib import Path
import random,json,cmath,math,tempfile,subprocess
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
from array import array
tau=math.tau
@lru_cache(None)
def kernel(n,k):return [cmath.exp(-1j*tau*k*i/n) for i in range(n)]
def dft(y,n,k):return 2*sum(a*b for a,b in zip(kernel(n,k),y))/n
def detect(frames):
 y=frames[1]
 for n in range(5,601):
  if abs(y[0]-y[n])>=1e-9:continue
  if all(abs(y[i]-y[n+i])<1e-9 for i in range(1,600)):break
 else:return None,None
 if abs(dft(y,n,3))<.0005 or abs(dft(y,n,4))<.00005:return n,None
 for t in range(2,7):
  z,w=[dft(frames[t],n,k) for k in (1,2)]
  if min(abs(z),abs(w))>1e-11 and .8<=abs(z)/abs(w)<=1.25:return n,(t,3*round(5*cmath.phase(z*z*w.conjugate())/tau)%5)
 return n,None
def score(L):
 raw=array('d',subprocess.check_output([exe,str(L),'1']))
 n=5*L
 offset=0
 out={}
 rng=random.Random(333+L)
 for a in range(-1,5):
  for b in range(-1,5):
   source=[raw[offset+i*n:offset+(i+1)*n] for i in range(7)];offset+=7*n
   for shift in (0,7,43,137,301):
    frames=[[y[(j+shift)%n] for j in range(1200)] for y in source]
    for code in (0,12,10,8,-12,-10):
     if code==0:x=frames
     elif code>0:x=[[round(v,code) for v in y] for y in frames]
     else:x=[[v+10.**code*(2*rng.random()-1) for v in y] for y in frames]
     est,pred=detect(x)
     s=0 if min(a,b)<0 else next(j for j in range(1,6) if 2*j%5==b)
     r=out.setdefault((code,s),[0]*5)
     r[0]+=1;r[1]+=s>0 and est!=L
     r[2]+=pred==((s+1,a*b%5) if s else None)
     r[3]+=pred==None;r[4]+=bool(pred and (not s or pred[1]!=a*b%5))
 print(L,sum(r[0]-r[2] for (k,s),r in out.items() if k==0),flush=True)
 return [dict(L=L,code=k,s=s,total=r[0],misperiod=r[1],correct=r[2],silent=r[3],wrong=r[4]) for (k,s),r in out.items()]
with tempfile.TemporaryDirectory() as d:
 exe=d+'/test'
 subprocess.run(['c++','-std=c++17','-O3','../../round89/collision/meet.cpp','-o',exe],check=True)
 with ThreadPoolExecutor(4) as pool:rows=sum(pool.map(score,[132,108,156,204,276,324,372,444,492,516,564]),[])
for k in [0,12,10,8,-12,-10]:
 print(k,*[sum(r[label] for r in rows if r['code']==k and r['s']) for label in ('total','correct','silent','wrong')],sum(r['wrong'] for r in rows if r['code']==k and not r['s']))
Path('results.json').write_text(json.dumps(rows,indent=1))
