import sys
sys.path.insert(0,'../../round107/lapse')
import os,json
from pathlib import Path
os.chdir('../../round107/lapse')
from run import *
os.chdir('../../round108/curvature')
def f5(x):return x+x*x*(1-x/4)**2*(1-x/2)/12
def solve(r,rev):
 base=design(r,0)['base']
 def eig(p):
  x=4*sin(.5*p)**2
  return base+4*K*sin(.5*h*p)**2+(f5(x) if rev else x)
 def w(p):return angle(eig(p))/.8
 def B(p):return slope(eig(p))
 def deriv(f,x,d=.0001):return (f(x-2*d)-8*f(x-d)+8*f(x+d)-f(x+2*d))/(12*d)
 def vel(p):return deriv(w,p)
 def hess(x,d=.001):return (16*(w(x+d)+w(x-d))-30*w(x)-w(x-2*d)-w(x+2*d))/(12*d*d)
 def acc(p):return (-hess(p)*B(p)+vel(p)*deriv(B,p))/gamma
 def root(fun):
  x=0.
  for i in range(1,4001):
   y=.001*i
   if fun(y)>0:
    for _ in range(40):
     m=(x+y)/2
     if fun(m)>0:y=m
     else:x=m
    return (x+y)/2
   x=y
 pmax=root(lambda p:-hess(p));top=root(lambda p:-vel(p));flip=root(lambda p:-acc(p))
 out=dict(r=r,revised=rev,vmax=vel(pmax),flip=vel(flip),upper_acc=acc(top),upper_p=top,cases=[])
 for v in [0,.125,.25,.5,.68,.35,.55,.625,.65,.69,.70,.75,.8]:
  p=root(lambda p:vel(p)-v) if v else 0
  if p==None:out['cases'].append(dict(v=v));continue
  assert abs(vel(p)-v)<1e-6
  nu=w(p)-v*p
  out['cases'].append(dict(v=v,p=p,acc=acc(p),error=abs(acc(p)-(1-2*v*v)),clock=-B(p)*(1-v*v)/(gamma*nu),dilation=nu/w(0)/sqrt(1-v*v)))
 print(r,rev,out['vmax'],out['flip'],out['upper_acc'])
 for d in out['cases']:print(d['v'],*[round(d[k],6) for k in ('acc','error','clock','dilation') if k in d])
 return out
rows=[solve(r,rev) for r in [1,2] for rev in [False,True]]
Path('results.json').write_text(json.dumps(rows,indent=1))
