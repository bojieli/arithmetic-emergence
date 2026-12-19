import math,random,cmath,sys,tempfile,subprocess,json
from pathlib import Path
from array import array
from concurrent.futures import ThreadPoolExecutor
src=Path('../../round101/phase')
sys.path.insert(0,str(src))
from run import read,mode
tau=math.tau
delta=tau/5
def F(x):return .004*x*math.log(max(1.e-100,x*x))
def calibration(x):
 z,u,v=[2*sum(a*b for a,b in zip(x,mode(len(x),m)))/len(x) for m in [4,34,-26]]
 return cmath.phase(z*z*(u*v).conjugate()),min(abs(z),abs(u),abs(v))
def decode(observations):
 cal,amp=calibration(observations[1])
 for t,x in enumerate(observations):
  old,phi,_,r=read(x)
  if max(r[:3])>1e-11:
   ok=min(r[:3])>.5*max(r[:3]) and amp>1e-5
   return [t,old,round((phi-.4*cal)/delta)%5 if ok else None,cal,amp,phi]
 return [None,None,None,cal,amp,None]
def reduced(n,a,b,c):
 A,B,U,V,o,_=c
 s=(3*b)%5 or 5
 v=[[0]*n for _ in range(7)]
 if a<0:return v
 for j in range(n):
  t=(o+j)*delta/n
  for m,x,p in [(4,a,A),(34,20,U),(-26,35,V)]:
   for z in range(5):
    f=m*t+delta*z+p
    v[1][j]+=.2*F(.25*math.cos(f))
    if b>=0:v[s+1][j]+=.2*F(.25*.04**s*(math.cos(f-delta*x*s)+math.cos(3*t+2*delta*(z+x*s)+B)))
 return v
def cases():
 R=random.Random(106134)
 for n in (60,84,132,216):
  for g in [0,.008,-.008,.010,-.010,None,.012,-.012,.015,-.015]:
   cols=[]
   for a in range(-1,5):
    for b in range(-1,5):
     p=R.random()*tau;h=g if g!=None else R.uniform(-.010,.010)
     cols.append(([p+h*a,R.random()*tau,p+h*20,p+h*35,R.randrange(n*5),1],h))
   yield n,g,cols
def run(job):
 n,g,cols=job
 if n==84:
  inp=''.join(' '.join(map(str,c))+'\n' for c,h in cols)
  raw=array('d',subprocess.check_output([exe,str(n),'1'],input=inp.encode()))
 scores=[]
 for i,(c,h) in enumerate(cols):
  a,b=divmod(i,6);a-=1;b-=1
  y=decode(reduced(n,a,b,c))
  if n==84:
   k=i*7*n
   real=decode([raw[j:j+n] for j in range(k,k+7*n,n)])
   if real[:3]!=y[:3]:print('difference',a,b,h,real,y)
   y=real
  t,old,new,cal,amp,phi=y
  if min(a,b)<0:
   scores.append([0,0,0,int(new!=None),0,0,0,0]);continue
  expected=(3*b)%5 or 5
  D=h*(2*a-55)
  scores.append([1,int(old==a*b%5),int(new==a*b%5),0,int(t!=expected+1),abs(math.remainder(cal-5*D,tau)),abs(math.remainder(phi-.4*cal-a*b*delta,tau)),int(new==round((a*b*delta+2*D-.4*math.remainder(5*D,tau))/delta)%5)])
 return [n,g,*[sum(x) if i not in (5,6) else max(x) for i,x in enumerate(zip(*scores))]]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/meet'
  subprocess.run(['c++','-O3','-std=c++17',str(src/'meet.cpp'),'-o',exe],check=True)
  with ThreadPoolExecutor(4) as pool:out=list(pool.map(run,cases()))
 for r in out:print(*r)
 Path('results.json').write_text(json.dumps(out,indent=1))
