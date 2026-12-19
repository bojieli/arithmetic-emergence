from pathlib import Path
from cmath import phase
from math import fsum,log2,isfinite
import json
keys=('zero','uniform','mean','full')
gammas=(.016,.032,.064,.128,.256)
def avg(rows):return {q:fsum(v[q] for v in rows)/len(rows) for q in rows[0]}
def subtract(u,v,f=1.):return {k:(x-v[k])*f for k,x in u.items()}
def age(w,z):
 first,par,other,sat=z[:4]
 shift=lambda x:-x.imag/w
 log=shift(-.5*first**2)
 out=dict(first=shift(first),parallel=shift(par),orthogonal=shift(other),saturation=shift(sat),log=log,second=shift(par+other+sat)+log)
 for g,x in zip(gammas,z[4:]):out[str(g)]=-phase(1+g*g*x)/w
 return out
def study(d):
 data={}
 for line in Path(f'o{d}.dat').read_text().splitlines():
  m,r,l,j,*_=line.split()
  w,*v=map(float,_)
  assert len(v)==18 and all(isfinite(k) for k in v)
  z=[complex(x,y) for x,y in zip(v[::2],v[1::2])]
  data.setdefault((keys[int(m)],int(r),int(j)),[]).append((w,z))
 out={}
 ref=json.loads(Path('reference.json').read_text())
 for key in keys:
  report={}
  for leg,j in [('one',1),('two',2)]:
   stats={}
   for r in (1,2):
    mean=[]
    for i in (0,j):
     rows=data[key,r,i];n=len(rows);w=rows[0][0]
     phases=avg([age(omega,z) for omega,z in rows])
     amplitude=age(w,[sum(s)/n for s in zip(*(z for _,z in rows))])
     mean.append((phases,amplitude))
    stats[r]=[subtract(v,u,1./j) for u,v in zip(*mean)]
   item={}
   for choice,i in [('phase',0),('amplitude',1)]:
    a,b=stats[1][i],stats[2][i]
    diff=subtract(a,b)
    test={}
    for g in gammas:
     value=diff[str(g)]
     pred=diff['second']*g**4
     test[g]=dict(measured=value,predicted=pred,relative=abs(value/pred-1) if pred else None,
       order=log2(abs(value/diff[str(g/2)])) if value and g/2 in gammas and diff[str(g/2)] else None)
    item[choice]=dict(first=a,second=b,difference=diff,tests=test)
   target=ref[key]['stats'][leg]['mean']
   item['R208_delta']=.032**2*stats[1][0]['first']-target
   report[leg]=item
   x=item['phase'];o=x['difference'];t=x['tests'][.032]
   print(d,key,leg,*(f'{o[k]:.7g}' for k in ('first','parallel','orthogonal','saturation','second')),t['measured'],t['relative'],t['order'])
  out[key]=report
 return out
if __name__=='__main__':
 data={d:study(d) for d in [5,10,20]}
 Path('results.json').write_text(json.dumps(data,indent=1))
