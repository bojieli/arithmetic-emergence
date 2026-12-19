from pathlib import Path
from math import fsum,sqrt,exp,isfinite
import sys,json
c=1.0995090485081085
target=(0,8,16,24)
def study(key):
 r=int(key[1]);K0=.20890894205034952;K=0
 c=sqrt(.04*(K+25*(1+K0-K)))
 cols=list(zip(*(tuple(map(float,l.split())) for l in Path(key+'.dat').read_text().splitlines())))
 t=cols[0];dt=t[1]
 assert len(cols)==133 and len(t)==int(48/dt)+1 and all(isfinite(x) for col in cols for x in col)
 rec={};errs=[]
 for i,w in enumerate((18,20,22)):
  offset=1+44*i
  u,v=cols[offset:offset+2]
  peak=(20+w)/c
  ids=[k for k,s in enumerate(t) if abs(s-peak)<5+dt]
  weight=[max(0,min(t[k]+.5*dt,peak+5)-max(t[k]-.5*dt,peak-5)) for k in ids]
  def dot(x,y):return fsum(a*b*d for a,b,d in zip(x,y,weight))
  y=[u[k] for k in ids]
  grad=[(u[k+1]-u[k-1])/(2*dt) for k in ids]
  mu=dot(y,grad)/dot(y,y)
  der=[q-mu*s for q,s in zip(grad,y)]
  phi=[exp(1-1/(1-((t[k]-peak)/5)**2)) if abs(t[k]-peak)<5 else 0 for k in ids]
  def score(h):
   x=[h[k] for k in ids]
   delay=-dot(der,x)/dot(der,der)
   gain=(dot(y,x)+delay*dot(grad,y))/dot(y,y)
   err=[r+s*delay-gain*z for r,s,z in zip(x,grad,y)]
   return dict(delay=delay,gain=gain,moment=dot(phi,x),norm=sqrt(dot(x,x)),
     timing=abs(delay)*sqrt(dot(der,der)/dot(x,x)) if dot(x,x) else 0,
     residual=sqrt(dot(err,err)/dot(x,x)) if dot(x,x) else 0)
  errs.append(max(abs(u[k]-v[k]) for k in ids))
  for b in range(0,28,2):
   z,j,v=cols[offset+2+3*b//2:offset+5+3*b//2]
   rec[w,b]={}
   for law,a,d,f in [('feedback',1,0,0),('legacy',0,1,0),('direct',0,0,1),('base',1,0,1)]:
    rec[w,b][law]=score([.032**2*(a*r+d*s+f*l) for r,s,l in zip(z,j,v)])
 out={}
 for b in target:
  row={}
  for law,item in rec[20,b].items():
   row[law]=dict(**item,theta=c*(rec[20,b+2][law]['delay']-rec[20,abs(b-2)][law]['delay'])/4,
     slow=(rec[22,b][law]['delay']-rec[18,b][law]['delay'])/4)
  ray=[float(v) for v in Path(key+'.ray').read_text().splitlines()]
  row['ray']=dict(delay=ray[b//2],theta=c*(ray[b//2+1]-ray[abs(b//2-1)])/4)
  print('ray',b,row['ray'])
  out[b]=row
  print(key,b,*[round(row[k][q]*1e6,7) for k,q in [('feedback','delay'),('legacy','delay'),('base','delay'),('direct','delay'),('base','theta'),('base','slow')]])
 return dict(fields=out,free=max(errs),profile={b:rec[20,b] for b in range(0,28,2)})

if __name__=='__main__':
 data={p:study(p) for r in (0,) for p in (f'r{r}-.2',f'r{r}-.1',f'r{r}-.05') if Path(p+'.dat').exists()}
 Path('prediction.json').write_text(json.dumps(data,indent=1))
