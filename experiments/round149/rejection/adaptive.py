from pathlib import Path
exec(Path('score.py').read_text().split('res=[]')[0])
U,V=[field([0]+list(map(float,row.split())))for row in Path('templates.txt').read_text().splitlines()]
eta=1+.04*(.2*math.log(84.79318771573914)-.8);G=[1,eta,eta,1]
def transfer(q):
 K=.20890894205034952;lam=2-2*math.cos(delta);k=delta+q
 mu=K*(lam+2-2*math.cos(k))+(1+K-K/64)*64*(2-2*math.cos(5*k))
 z=1;v=0
 for n in range(1176):
  v-=.025*G[n%4]**2*(1 if n else .5)*mu*z
  z+=.025*v/(G[n%4]*G[(n+1)%4])
 return z
def template(q,a,n):
 return sum(h*j**n*x.conjugate()*cmath.exp(1j*q*j)for h,j,x in zip(H,range(-36,37),a))
def reject(r):
 X,Y=map(lambda x:intensity(field(x)),r)
 i0=project(X);i1=project([j*x for j,x in zip(range(-36,37),X)])
 q=0
 if abs(i0)>1e-11*sum(a*b for a,b in zip(H,X)):
  for t in range(3):
   v,u,z=[template(q,U,n)for n in [0,1,2]]
   q=max(-.04,min(.04,q+(i1/i0-u/v).imag/(z/v-(u/v)**2).real))
 I=project(Y)-i0*transfer(q)*template(q,V,0)/template(q,U,0)
 return I/sum(a*b for a,b in zip(H,Y)),q
assert abs(transfer(0)-T)<1e-13
for fname in ['local','held']:
 c=0
 for line in Path(fname+'.jsonl').read_text().splitlines():
  j,r=json.loads(line)
  val,q=reject(r)
  a,b,g,k,p=j
  w=a*b%5 if a>=0 and b>=0 and g else 5
  z=classify(val,1.,1e-12*(1024 if g==.032 else 1))
  c+=z==w
  print(fname,j,w,z,q*4800/math.tau,abs(val))
 print('correct',fname,c)
