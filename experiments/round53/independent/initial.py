from run import *
import subprocess,tempfile,functools
B=math.tau/5
q=[1.]*5
for j in range(200):
 y=[(4+2*math.cos(B*i))*q[i]+q[(i+1)%5]+q[(i-1)%5] for i in range(5)]
 lam=8-y[0]
 q=[w/y[0] for w in y]
F=math.sqrt(1.1+.25*lam)
@functools.lru_cache(None)
def initial(v,count=1000):
 delta=25./count
 E=P=0
 kind=int(v//10)
 K=v%10
 for l in range(-count,count+1):
  u=delta*l
  A=math.exp(-.05*u*u)
  x=[]
  for i in range(25):
   p=B*(i%5)
   z=.01*q[i//5]
   if kind==0:
    U=1+z*math.cos(p)
    V=-z*F*math.sin(p)+K*.1*u
    D=0.
   elif kind==1:
    U=K*u+z*math.cos(p)
    V=-math.sqrt(1.2)-z*F*math.sin(p)
    D=K
   else:
    ang=-K*u
    U=math.cos(ang)+z*math.cos(p+ang)
    V=-math.sqrt(1.1)*math.sin(ang)-z*F*math.sin(p+ang)
    D=K*(math.sin(ang)+z*math.sin(p+ang))
   U,V,D=A*U,A*V,A*(D-.1*u*U)
   x.append(U)
   E+=.5*(V**2+D**2+U**2*(1.1-.1*math.log(max(1e-100,U*U))))
   P-=V*D
  for i in range(25):
   j=i//5
   E+=.125*((x[i]-x[(i+5)%25])**2+(x[i]-x[5*j+(i+j)%5])**2)
 return E*delta/25,P/E
def calculate(n,count=1000):
 verify('initial_plan')
 labels=['primary','static','mass_only','slow_only','null']
 cases=[];out=[]
 cfgs=sorted(set(float(line.split()[5]) for line in Path('initial.in').read_text().splitlines())-{0,10,20})
 for v in cfgs:
  E,b=initial(v,count)
  R=E/initial(v//10*10,count)[0]
  p=math.sqrt(1-b*b)
  out.append(dict(launch=v,E=E,beta=b,ratio=R,proper=p))
  for name,(rho,rate) in zip(labels,[(R*p,p),(R,1),(R*p,1),(1,p),(1,1)]):
   A=1.
   for _ in range(10):
    A-=(A*A*(1.2-.2*math.log(A))-1.2*rho)/(A*(2.2-.4*math.log(A)))
   cases.append(' '.join(map(str,[n,int(v//10==1),A,rho]+[i*.4*rate for i in range(601)])))
 with tempfile.TemporaryDirectory() as tmp:
  exe=str(Path(tmp)/'osc')
  subprocess.run(['c++','-O3','-ffp-contract=off','-std=c++17','predict.cpp','-o',exe],check=True)
  rows=iter(subprocess.check_output([exe],input='\n'.join(cases),text=True).splitlines())
 for row in out:
  for label in labels:
   values=[list(map(float,next(rows).split())) for j in range(601)]
   row[label]=[fit(phase([z[k] for z in values])) for k in [0,1]]
 return (json.dumps(out,indent=2)+'\n').encode()
if __name__=='__main__':
 n=1024
 name='initial_blind.json'
 data=calculate(n)
 with open(name,'xb') as f:f.write(data)
 digest=hashlib.sha256(data).hexdigest()
 Path('initial_blind.sha256').write_text(digest+'  '+name+'\n')
 print(digest)
