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
params=[(.043,11.,264,.05),(.051,13.,304,.046)]
if __name__=='__main__':
 out=[]
 for q,width,T,amp in params:
  freq,r,i=temporal(q)
  v=.2*(temporal(q+1e-6)[0]-temporal(q-1e-6)[0])/2e-6
  out.append(dict(q=q,width=width,T=T,amp=amp,r=r,i=i,v=v,guess=v*(.2*T+4)))
 Path('predictions.json').write_text(json.dumps(out,indent=2)+'\n')
