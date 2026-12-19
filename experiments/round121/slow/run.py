from pathlib import Path
import math,cmath,tempfile,subprocess,json
from concurrent.futures import ThreadPoolExecutor
def job(d):
 cases=[(a,b,q,d,g,.1,0) for a in range(-1,5) for b in range(-1,5) if d<=32 or a in [-1,2] for q,g in [(1,.001),(-1,.001),(0,.001),(1,0)]]
 raw=subprocess.check_output([exe],input=''.join(' '.join(map(str,c))+'\n' for c in cases),text=True)
 it=iter(raw.splitlines());out=[]
 for a,b,q,_,g,amp,phase in cases:
  f=[]
  for j in [1,2,4,8,16]:
   t,peak,j1,j2,*values=map(float,next(it).split())
   assert int(t)==j*d and peak<1
   z=.4*sum(y*cmath.exp(-math.tau*1j*i/5) for i,y in enumerate(values))
   target=q*a*b%5 if min(a,b)>=0 and g else None
   guess=3*round(5*cmath.phase(z*z)/math.tau)%5 if abs(z)>1e-12 else None
   f.append([j,peak,j1,j2,z.real,z.imag,abs(z),guess,target,values])
  out.append([a,b,q,g,f])
 return out
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/tile'
 subprocess.run(['c++','-std=c++17','-O3','tile.cpp','-o',exe],check=True)
 with ThreadPoolExecutor(4) as pool:results=dict(zip([1,2,4,8,16,32,64,128],pool.map(job,[1,2,4,8,16,32,64,128])))
for d,rows in results.items():
 for j in [0,1,2,3,4]:
  active=[f[j] for a,b,q,g,f in rows if min(a,b)>=0 and g]
  null=[f[j] for a,b,q,g,f in rows if min(a,b)<0 or not g]
  print(d,j,len(active),sum(t[7]==t[8]for t in active),sum(t[6]>1e-10 and t[7]==t[8]for t in active),len(null),sum(t[7]!=None for t in null),min(t[6] for t in active),max(t[6]for t in null),max(t[1]for t in active))
Path('results.json').write_text(json.dumps(results))
