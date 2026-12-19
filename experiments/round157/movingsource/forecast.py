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
def forecast():
 base=json.loads(Path('static.json').read_text())[0]
 _,_,_,_,cell=mode(1,0,1)
 with tempfile.TemporaryDirectory() as path:
  cmd=path+'/axial'
  subprocess.run(['c++','-std=c++17','-O3','axial.cpp','-o',cmd],check=True)
  F=list(map(float,subprocess.check_output([cmd],input=' '.join(map(str,cell))+'\n',text=True).split()))
 out=[]
 for q in (0.,.02,.04,.06,.09,-.04):
  freq,r,i=temporal(q)
  d=.000001;v=.2*(temporal(q+d)[0]-temporal(q-d)[0])/(2*d)
  c=sqrt(.04*(25+K))
  g,h,j=[2*(1-cos(q*d))*x for d,x in zip((1,4,5),F[1:])]
  A=base['square']
  E0=base['bare']+A*(K*g+j)
  J=base['bond']+A*K*(.8*g+.2*h)
  E=.5*(E0+A*(25*((1-r)**2+i*i)-fp(0)))
  f=base['energy']/E
  vinit=.04*(K*F[1]*sin(q)+5*F[3]*sin(5*q))/i
  out.append(dict(q=q,r=r,i=i,frequency=freq,v=v,vinit=vinit,c=c,amp=.05*sqrt(f),energy=f*E,full=f*E0,blend=f*J,bond=J/E0*base['bare']/base['bond'],clock=1-(v/c)**2,constant=1.,moments=F))
 return out
if __name__=='__main__':
 a=forecast()
 Path('predictions.json').write_text(json.dumps(a,indent=2)+'\n')
 for x in a:print(x['q'],x['amp'],x['v'],x['vinit'],x['bond'],x['clock'])
