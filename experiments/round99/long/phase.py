from pathlib import Path
from cmath import exp
from math import atan2,sqrt
import json
def rephase(i):
 q={};slices={};det={}
 for l in Path(f'packet{i}.txt').read_text().splitlines():
  a=l.split();k,t=a[0],int(a[1])
  if k=='gradient':q[t]=atan2(float(a[3]),float(a[2]))
  if k=='slices':
   assert len(a)==384
   slices[t]=[complex(float(x),float(y)) for x,y in zip(a[2::2],a[3::2])]
  if k=='corr':
   r,g,b,c=map(float,a[-4:])
   det[t]=complex(r,g),b,c
 mid=min(det)
 assert sorted(det)==sorted(slices)==list(range(mid,2*mid+1,8))
 out=[]
 for t,z in slices.items():
  h,b,c=det[t];dq=q[t]-q[mid]
  e=sum(v*exp(-1j*dq*(j-95)) for j,v in enumerate(z))
  def row(x):return (abs(x)/sqrt(b*c),sqrt(max(0,(b+c-2*abs(x))/b)))
  x0,r0=row(h);x,r=row(e)
  out.append(dict(time=t*.2,dq=dq,uncorrected=x0,raw_residual=r0,corr=x,residual=r,error=abs(sum(z)-h)/sqrt(b*c)))
 late=out[mid//16:]
 err=max(a['error'] for a in out)
 assert err<1e-10
 return dict(samples=[out[0],late[0],late[-1]],crosscheck=err,min_corr=min(a['corr'] for a in late),max_residual=max(a['residual'] for a in late),passed=all(a['corr']>=.98 and a['residual']<=.2 for a in late))
if __name__=='__main__':
 out={i:rephase(i) for i in range(3) if Path(f'packet{i}.txt').exists()}
 for i,v in out.items():print(i,v['min_corr'],v['max_residual'],v['crosscheck'],v['passed'])
 Path('phase.json').write_text(json.dumps(out,indent=2)+'\n')
