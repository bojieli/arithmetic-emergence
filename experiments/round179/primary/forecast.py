from config import *
from pathlib import Path
from math import cos,sin,sqrt,acos,pi
import json,subprocess,tempfile
def temporal(q):
 l,_,_,_,u=mode(1,0,1)
 l+=2*K*(1-cos(q))+2*(1-cos(5*q))
 a,b,c,d=1.,0.,0.,1.
 for k in range(4):
  g=2+.04*(fp(k)-l)
  a,b,c,d=g*a-c,g*b-d,a,b
 theta=acos(.5*(a+d))
 return theta/.8,(cos(theta)-a)/b,-sin(theta)/b
params=[(.03,8.,240,.067),(.05,14.,280,.042),(.075,10.,320,.054),(-.055,9.,248,.061)]
if __name__=='__main__':
 out=[]
 for q,width,T,amp in params:
  freq,r,i=temporal(q)
  out.append(dict(q=q,width=width,T=T,amp=amp,r=r,i=i,d=[-33,-27,-21,21,27,33]))
 Path('predictions.json').write_text(json.dumps(out,indent=2)+'\n')
