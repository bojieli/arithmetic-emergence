from config import *
from pathlib import Path
from math import *
from config import e
import subprocess,json,tempfile,functools
profiles=[(0,12),(0,7.5),(0,9),(0,15),(0,18),(1,9),(1,12),(1,15)]
modes=[(d,m) for d in (24,30,36) for m in (1,0,2)]
def strength(high,J):
 l,_,r,i,_=mode(1,high,1)
 u=1;p=complex(r,i);z=w=0
 for t in range(4):
  z+=e[t]*abs(u)**2;w+=abs(u)**2
  u,p=(2+.04*(fp(t)-l))*u-p,u
 return .032*J*z/sum(x*x for x in e),.04*(25+K)*.2*w/(4*i)
def window(high,width,d,panels=192,L=120,T=280,s=5):
 c=sqrt(.04*(25+K));_,beta=strength(high,1)
 from collections import Counter
 def value(d):
  radii=Counter(sqrt((x*x+y*y)*L**2+(d+z*L)**2) for x in (-1,0,1) for y in (-1,0,1) for z in (-1,0,1))
  return [(r,n) for r,n in radii.items() if r<c*(T+40)*.2+5*(width+s+1)]
 a=value(d-1);b=value(d+1)
 total=0
 for tick in range(T,T+40):
  t=.2*tick
  for j in range(panels):
   tau=(j+.5)*t/panels;h=c*(t-tau)
   w=sqrt(width**2+(beta*tau/width)**2+s**2)
   val=0
   for r,n in a:val+=n*(exp(-((r-h)/w)**2)-exp(-((r+h)/w)**2))/r
   for r,n in b:val-=n*(exp(-((r-h)/w)**2)-exp(-((r+h)/w)**2))/r
   total+=val/w*t
 return total*c/(panels*sqrt(pi)*80)
def sums():
 args=[]
 for high,w in profiles:
  _,_,r,i,u=mode(1,high,1)
  args.append(' '.join(map(str,[w,high,r,i,fp(0),*u])))
 with tempfile.TemporaryDirectory() as t:
  cmd=t+'/sums'
  subprocess.run(['c++','-std=c++17','-O3','sums.cpp','-o',cmd],check=True)
  out=subprocess.check_output([cmd],input='\n'.join(args)+'\n',text=True)
 return [list(map(float,l.split())) for l in out.splitlines()]
def build():
 rows=sums()
 target=.05**2*rows[0][0]
 data=[]
 for (high,w),r in zip(profiles,rows):
  a=sqrt(target/r[0])
  energy,mass,bare,bond,action=[x*a*a for x in r]
  J,beta=strength(high,bond)
  data.append(dict(high=high,width=w,amp=a,energy=energy,square=mass,bare=bare,bond=bond,action=action,J=J,beta=beta))
 return data
if __name__=='__main__':
 data=build()
 cal=json.loads(Path('reference.json').read_text())['lower']
 E0=data[0]['energy'];J0=data[0]['J'];A0=window(0,12,30)
 peak=0
 for p in data:
  p['calculations']={}
  for d,m in modes[::3]:
   a=window(p['high'],p['width'],d)
   b=window(p['high'],p['width'],d,96)
   peak=max(peak,abs(a/b-1))
   p['calculations'][d]=dict(point=(30/d)**2,energy=a/A0,source=a/A0*p['J']/J0,finite_gradient=a,
     forecasts={k:{w:t*cal[w] for w in ('dv','dx','gradient_ratio')} for k,t in [('point',(30/d)**2),('energy',a/A0),('source',a/A0*p['J']/J0)]})
  print(p['high'],p['width'],p['amp'],p['energy'],p['J']/J0,p['calculations'][30]['source'])
 assert peak<.001
 print('quadrature error',peak)
 Path('predictions.json').write_text(json.dumps(data,indent=2)+'\n')
