from pathlib import Path
from math import fsum,ceil,floor,sqrt,isfinite
import json
step=.2/16
g=.032
def load(tag):
 rows=list(zip(*(tuple(map(float,k.split())) for k in Path(tag+'.dat').read_text().splitlines())))
 assert rows[0]==tuple(range(4801)) and all(isfinite(k) for col in rows for k in col)
 return rows[1:]
def dot(x,y):
 return fsum(r*s for r,s in zip(x,y,strict=True))
def project(u):
 j=max(range(len(u)),key=u.__getitem__)
 peak=step*(j+.5*(u[j-1]-u[j+1])/(u[j-1]-2*u[j]+u[j+1]))
 ids=range(ceil((peak-5)/step),floor((peak+5)/step)+1)
 ref=[u[i] for i in ids]
 grad=[(u[i+1]-u[i-1])/(2*step) for i in ids]
 scale=dot(ref,grad)/dot(ref,ref)
 der=[r-scale*q for r,q in zip(grad,ref)]
 def norm(x):return sqrt(dot(x,x)*step)
 def score(x):
  val=[x[i] for i in ids]
  shift=-dot(val,der)/dot(der,der)
  gain=(dot(val,ref)+shift*dot(grad,ref))/dot(ref,ref)
  err=norm([r+shift*s-gain*t for r,s,t in zip(val,grad,ref)])
  return dict(delay=shift,gain=gain,norm=norm(val),timing_fraction=abs(shift)*norm(der)/norm(val),residual=err/norm(val))
 return peak,score
def setup(w):
 u,b,v,z,j=load('p'+str(w))
 return u,[[g*g*x for x in col] for col in (v,z,j)]
def trace(parts,k):
 return [x+y+k*z for x,y,z in zip(*parts)]
def predict():
 out={}
 for w in (3,2,4):
  u,parts=setup(w)
  _,score=project(u)
  a,b,c=[score(x)['delay'] for x in parts]
  if w==3:
   null=-(a+b)/c
   out['null']=null
  row=dict(components=[a,b,c])
  for key,k in [('tanh',2/3),('null',null),('base',1.)]:
   row[key]=score(trace(parts,k))
  print(w,null,*[row[x]['delay']*1e6 for x in ('tanh','null','base')])
  out[w]=row
 Path('forecast.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':predict()
