"""Full real-field finite-difference check of the reduced sector."""
from plane import *
import math
def reference():
 n=32;q=tau/n;j=.04*lam(q)
 inputs=[design(r,x) for x in (0,q) for r in (1,2)]
 packed=[0,n,j]
 for z in inputs:packed.extend([z['base'],z['q'],*z['previous']])
 with tempfile.TemporaryDirectory() as p:
  exe=p+'/plane'
  subprocess.run(['c++','-O3','-std=c++17','plane.cpp','-o',exe],check=True)
  data=subprocess.run([exe],input=' '.join(map(str,packed))+'\n',text=True,capture_output=True,check=True)
 row=list(map(float,data.stdout.splitlines()[-1].split()))
 assert row[1]==8
 sites=[(w,y,x,k) for w in range(n) for y in range(10) for x in range(10) for k in range(5)]
 def index(w,y,x,k):return ((w%n*10+y%10)*10+x%10)*5+k%5
 near=[]
 for w,y,x,k in sites:
  l=[]
  for a in [1,-1,5,-5]:
   l.extend([index(w+a,y,x,k),index(w,y+a,x,k+x*a),index(w,y,x+a,k)])
  near.append(l)
 src=[j*cos(q*w) for w,y,x,k in sites]
 def step(u,p,level):
  z=[]
  for v,t,adj,drive in zip(u,p,near,src):
   l=K*sum(u[i]-v for i in adj[:6])+sum(u[i]-v for i in adj[6:])
   z.append(2*v-t+.04*(l+v*(-1+.1*log(v*v))+drive*level))
  return z,u
 u=p=[A*(-1)**(x+y+w) for w,y,x,k in sites]
 for t in range(80):u,p=step(u,p,.5-.5*cos(pi*t/64) if t<64 else 1.)
 def test(a,eps):
  field=[a['cell'][x%5]*cmath.exp(1j*(a['q']*w+tau*a['r']*k/5)) for w,y,x,k in sites]
  cur=[v+eps*z.real for v,z in zip(u,field)]
  prev=[v+eps*(z*complex(*a['previous'])).real for v,z in zip(p,field)]
  for _ in range(8):cur,prev=step(cur,prev,1.)
  def project(y):return .4*sum(cur[index(0,y,0,k)]*cmath.exp(-1j*tau*a['r']*k/5) for k in range(5))
  return .5*(project(0)+project(1)),.5*(project(0)-project(1))
 errors=[]
 for i,a in enumerate(inputs):
  f,g=complex(*row[2+i*4:4+i*4]),complex(*row[4+i*4:6+i*4])
  for eps in [.01,.001]:
   plus=test(a,eps);minus=test(a,-eps)
   x,y=[(v-w)/(.2e1*eps) for v,w in zip(plus,minus)]
   errors.append(dict(q=a['q'],r=a['r'],epsilon=eps,carrier_error=abs(x-f),partner_error=abs(y-g)))
 assert max(max(t['carrier_error'],t['partner_error']) for t in errors)<2.e-8
 return errors
if __name__=='__main__':
 rows=reference()
 print(rows)
 Path('check_plane.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
