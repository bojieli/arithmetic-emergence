from settings import *
import subprocess,sys
def acquire():
 code=Path('force.cu').read_text()
 source=code.split('__global__ void accumulate_field')[0]+Path('check.inc').read_text()
 driver=launch.remote.replace(code,source)
 with Path('kernel.txt').open('w') as out:
  subprocess.run(['ssh','-o','BatchMode=yes','-T','cloudml',driver],text=True,stdout=out,check=True)
def check_kernel():
 m=20
 def index(x,y,w,k):return 5*((w%m*m+y%m)*m+x%m)+k%5
 u=[];links=[]
 for w in range(m):
  for y in range(m):
   for x in range(m):
    for k in range(5):
     t=(13*x*y+17*w*x+29*y*w+7*x+11*y+9*w+71*k+5*k*x+3*k*y*w)%251
     u.append((-1)**(x+y+w)*84+(t-125)/32)
     assert index(x,y,w,k)==len(u)-1
     links.append([q for j in (-1,1,-5,5) for q in (index(x+j,y,w,k),index(x,y+j,w,k+j*x),index(x,y,w+j,k))])
 def P(x):return [v for j in range(0,len(x),5) for v in [sum(x[j:j+5])*.2]*5]
 def Q(x):return [a-b for a,b in zip(x,P(x))]
 def L(x):return [K*sum(v-x[i] for i in n[:6])+sum(v-x[i] for i in n[6:]) for v,n in zip(x,links)]
 def D(x):return [v-t/C for v,t in zip(x,L(x))]
 def dot(x,y):return [v*w for v,w in zip(x,y)]
 def energy(z):
  w=Q(z);S=D(P(z))
  return -fsum(dot(S,dot(w,L(w))))
 w=Q(u);S=D(P(u));l=L(w);b=P(dot(w,l))
 proj=Q([a+c for a,c in zip(dot(S,l),L(dot(S,w)))])
 grad=[a+c for a,c in zip(D(b),proj)]
 data=[list(map(float,x.split())) for x in Path('kernel.txt').read_text().splitlines()]
 assert len(data)==m**3 and all(len(d)==7 and d[0]==i for i,d in enumerate(data))
 measured=[x for d in data for x in d[2:]]
 mu=max(abs(x-y) for x,y in zip(grad,measured));scale=max(map(abs,grad))
 a=[sin(i*.731)+.4*cos(i*.13) for i in range(len(u))]
 derivative=-fsum(dot(a,measured))
 def fd(h):return (energy([x+h*y for x,y in zip(u,a)])-energy([x-h*y for x,y in zip(u,a)]))/(2*h)
 richardson=(4*fd(.005)-fd(.01))/3
 out=dict(n=m,force_abs=mu,relative_max=mu/scale,source_abs=max(abs(y[1]-b[i*5]) for i,y in enumerate(data)),total_relative=abs(sum(measured)/sum(b)-1),gradient_contraction=derivative,energy_derivative=richardson,derivative_error=abs(derivative/richardson-1))
 assert out['relative_max']<1.e-9 and out['derivative_error']<1.e-7 and out['total_relative']<1e-10
 return out
if __name__=='__main__':
 verify()
 if '--generate' in sys.argv:acquire()
 a=check_kernel()
 print(a)
 Path('kernel.json').write_text(json.dumps(a,indent=2,allow_nan=False)+'\n')
