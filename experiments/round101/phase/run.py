from pathlib import Path
import math,cmath,random,subprocess,json,tempfile,sys
from array import array
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
R=random.Random(10101);tau=math.tau
@lru_cache(None)
def mode(n,j):return [cmath.exp(-1j*tau*j*i/n) for i in range(n)]
def read(x):
 z,p,m,b=[2*sum(a*v for a,v in zip(x,mode(len(x),j)))/len(x) for j in [1,13,-11,2]]
 phi=cmath.phase(z*z*(p*m).conjugate())
 old=cmath.phase(z*z*b.conjugate())
 return (round(5*phi/tau)%5 if min(abs(z),abs(p),abs(m))>1e-11 else None,phi,3*round(5*old/tau)%5 if min(abs(z),abs(b))>1e-11 else None,[abs(v) for v in (z,p,m,b)])
def assign():
 settings=[]
 for n,name in [(n,'primary') for n in [60,84,132,216]]+[(60,k) for k in ['reverse','flat','omit','slip','scramble']]:
  q={'reverse':-1,'flat':0}.get(name,1)
  config=[]
  for a in range(-1,5):
   for b in range(-1,5):
    x,y=R.random()*tau,R.random()*tau
    u,v=x,x
    if name=='slip':u+=tau/5
    if name=='scramble':u,v=R.random()*tau,R.random()*tau
    config.append([x,y,u,v,R.randrange(n*5),int(name!='omit')])
  settings.append((n,name,q,config))
 return settings
def calc(case):
 n,name,q,configs=case
 path=Path(f'{n}-{name}.bin')
 if acquire:
  inp=''.join(' '.join(map(str,c))+'\n' for c in configs)
  b=subprocess.check_output([exe,str(n),str(q)],input=inp.encode())
  path.write_bytes(b)
 raw=array('d',path.read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 assert len(raw)==n*7*36
 out=[]
 for i,c in enumerate(configs):
  a,b=divmod(i,6);a-=1;b-=1
  frames=[read(raw[j*n:(j+1)*n]) for j in range(7*i,7*i+7)]
  first=next((j for j,d in enumerate(frames) if d[0]!=None),None)
  on=min(a,b)>=0
  t=next(s for s in range(1,6) if 2*s%5==b)+1 if on else None
  target=(q*a*b-2*(name=='slip'))%5 if on else None
  want=on and name!='omit'
  err=abs(cmath.phase(cmath.exp(1j*(frames[t][1]-tau*target/5)))) if want else None
  good=(first==t and frames[first][0]==target) if want else first==None
  out.append(dict(a=a,b=b,config=c,first=first,t=t,target=target,correct=good,err=err,old=frames[t][2] if on else None,frames=frames))
 print(n,name,sum(x['correct'] for x in out if x['t']),sum(x['correct'] for x in out if not x['t']),max(x['err'] or 0 for x in out),sum(x['old']==x['target'] for x in out if x['t']),flush=True)
 return dict(N=n,name=name,q=q,runs=out)
if __name__=='__main__':
 acquire='--fresh' in sys.argv
 with tempfile.TemporaryDirectory() as d:
  exe=d+'/sim'
  if acquire:subprocess.run(['c++','-O3','-std=c++17','meet.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(4) as pool:result=list(pool.map(calc,assign()))
 Path('results.json').write_text(json.dumps(result,indent=1))
