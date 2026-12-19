from config import *
from pathlib import Path
from math import cos,sin,sqrt,acos
import json,subprocess,tempfile
def scan(ref,row):
 k=K/ref**2;w=1+K-k;c=sqrt(.04*(25*w+k))
 F=row[-3:]
 def temporal(q):
  l=mode(1,0,ref)[0]+2*k*(1-cos(q))+2*w*(1-cos(5*q))
  a,b,c0,d=1.,0.,0.,1.
  for i in range(4):
   g=2+.04*(fp(i)-l)
   a,b,c0,d=g*a-c0,g*b-d,a,b
  t=acos(.5*(a+d))
  return t/.8*ref,(cos(t)-a)/b,-sin(t)/b
 def vel(q):
  d=2.e-6/ref
  return .2/ref*(temporal(q+d)[0]-temporal(q-d)[0])/(2*d)
 out=[]
 for frac in (0.,.20,.40,.60):
  lo=0;hi=.12/ref
  assert vel(hi)>.60*c
  for _ in range(45):
   m=(lo+hi)/2
   if vel(m)<frac*c:lo=m
   else:hi=m
  q=(lo+hi)/2 if frac else 0.
  freq,r,i=temporal(q);v=vel(q)
  g,h,j=[2*(1-cos(q*d))*x for d,x in zip((1,4,5),F)]
  A=row[1]
  E0=row[2]+A*(k*g+w*j)
  J=row[3]+A*k*(.8*g+.2*h)
  E=.5*(E0+A*(25*((1-r)**2+i*i)-fp(0)))
  f=.6422419439333076*ref/E
  vinit=.04*(k*F[0]*sin(q)+5*w*F[2]*sin(5*q))/i
  out.append(dict(ref=ref,q=q,r=r,i=i,frequency=freq,v=v,vinit=vinit,c=c,fraction=frac,amp=sqrt(f),energy=f*E,full=f*E0,blend=f*J,bond=J/E0*row[2]/row[3],clock=1-(v/c)**2,constant=1.,moments=F))
 return out
def forecast():
 args=[]
 for ref in [1,2]:
  _,_,r,i,c=mode(1,0,ref)
  args.append(' '.join(map(str,[12*ref,ref,r,i,fp(0),*c])))
 with tempfile.TemporaryDirectory() as t:
  cmd=t+'/sums'
  subprocess.run(['c++','-O3','-std=c++17','sums.cpp','-o',cmd],check=True)
  rows=[list(map(float,l.split())) for l in subprocess.check_output([cmd],input='\n'.join(args)+'\n',text=True).splitlines()]
 return scan(1,rows[0])+scan(2,rows[1])
if __name__=='__main__':
 a=forecast();Path('predictions.json').write_text(json.dumps(a,indent=2)+'\n')
 for x in a:print(x['ref'],x['q'],x['amp'],x['v'],x['vinit'],x['bond'],x['clock'])
