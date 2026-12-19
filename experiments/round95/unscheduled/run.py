from array import array
from math import sqrt,pi,tau
from statistics import fmean
from cmath import phase
from pathlib import Path
import json,sys
def err(f,low):
 e=[];rays=[]
 for j in (1,2,3):
  h=.2*sqrt(j)
  ray=[]
  for i in range(1,121):
   r=h*i
   if low-1e-9<=r<=1.5*low+1e-9:
    k=(j-1)*122+i
    x=(f[k-1]-f[k+1])*4*pi*1.01*r*r/(2*h)-1
    ray.append(x*x)
  e+=ray
  rays.append(sqrt(fmean(ray)))
 return dict(rms=sqrt(fmean(e)),rays=rays)
def detector(state,gate=True):
 z=sum(complex(state[k],state[k+1])**2 for k in range(366,488,2))/61
 p=phase(z)*5/tau
 return 3*round(p)%5 if abs(z)>(4e-8)**2 and (not gate or abs(p-round(p))<.25) else None
def receive(record):
 previous=None
 for t in range(7,81):
  label=detector(record[t*488:(t+1)*488])
  if label is not None and label==previous:
   return t,label
  previous=label
 return None,None
def errors(record,t):
 if t is None:return None
 samples=[fmean(record[(t-j)*488+k] for j in range(8)) for k in range(366)]
 return [err(samples,low)['rms'] for low in (8,16)]
def study(n):
 flags=[list(map(int,l.split()[1:])) for l in Path(f'{n}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(flags)==288
 rows=[]
 with open(f'{n}.bin','rb') as f:
  for i in range(288):
   record=array('d')
   record.fromfile(f,81*488)
   if sys.byteorder!='little':record.byteswap()
   t,pred=receive(record)
   e=errors(record,t)
   off,a,b,start,flag=flags[i]
   assert flag==0 and off=={400:0,500:1000,600:-1000}[n] and a==(i//6)%6-1 and b==i%6-1 and start%8==i//36
   lag=t-start-1 if t is not None else None
   ft=start+41
   fixed=detector(record[ft*488:(ft+1)*488],False)
   fe=errors(record,ft)
   ok=(pred==a*b%5 and 1<=lag<=48) if min(a,b)>=0 else pred is None
   joint=ok and (e is None or max(e)<.02)
   fok=(fixed==a*b%5 and max(fe)<.02) if min(a,b)>=0 else fixed is None
   rows.append(dict(n=n,ppm=off,a=a,b=b,start=start,measured=t,label=pred,lag=lag,bands=e,ok=ok,joint=joint,fixed=fixed,fixed_bands=fe,fixed_ok=fok))
  assert not f.read()
 for phase_id in list(range(8))+[None]:
  trials=[r for r in rows if phase_id is None or r['start']%8==phase_id]
  products=[r for r in trials if min(r['a'],r['b'])>=0]
  ctr=[r for r in trials if min(r['a'],r['b'])<0]
  delays=[r['lag'] for r in products if r['lag'] is not None]
  worst=max((max(r['bands']) for r in products if r['bands']),default=None)
  print(n,phase_id,'active correct,joint,fixed',*[sum(r[k] for r in products) for k in ('ok','joint','fixed_ok')],'control failures',*[sum(not r[k] for r in ctr) for k in ('ok','fixed_ok')],'lag',min(delays,default=None),max(delays,default=None),'peak',worst)
 return rows
if __name__=='__main__':
 rows=[]
 for n in map(int,sys.argv[1:] or (400,500,600)):rows+=study(n)
 Path('results.json').write_text(json.dumps(rows,indent=1))
