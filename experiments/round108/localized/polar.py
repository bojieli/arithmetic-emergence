from base import *
def omega(r,q,phi):
 l=design(r,q)['base']+lam(q)
 eta=1+fp(A)/D
 g=[2/(1+eta),2*eta/(1+eta)]
 d,e=solve(C-fp(A),C-fp(B)-2*D,.1*g[0]**2/A,.1*g[1]**2/B)
 def step(u,p,v,w):
  for f0,z,t in zip(U,[d,e,-e,-d],g+g[::-1]):
   t1=f0+phi**2*z
   a,b=fp(t1+phi*t),fp(t1-phi*t)
   a,b=(a+b)*.5,(a-b)*.5
   u,p,v,w=(2+.04*(a-l))*u-p+.04*b*v,u,(2+.04*(a-C+l))*v-w+.04*b*u,v
  return u,p,-v,-w
 m=[step(*[int(i==j) for i in range(4)]) for j in range(4)]
 tr=sum(m[j][j] for j in range(4))
 tr2=sum(m[i][j]*m[j][i] for i in range(4) for j in range(4))
 y=tr*.5
 z=sqrt(.5*(tr2+4)-y*y)
 x=min([(y+z)*.5,(y-z)*.5],key=lambda x:abs(x-cos(angle(l))))
 return acos(x)/.8
def coefficient(r,q):
 return (omega(r,q,.02)-omega(r,q,0))/.02**2
def xy(r,p):
 a=[1.+0j]*5
 for _ in range(300):
  b=[(4+2*cos(tau*r*i/5))*a[i]+cmath.exp(1j*p*h)*a[(i+1)%5]+cmath.exp(-1j*p*h)*a[(i-1)%5] for i in range(5)]
  z=sqrt(sum(abs(t)**2 for t in b))
  a=[t/z for t in b]
 return K*(8-z)+4*sin(p*.5)**2
def metrics(r,q):
 l=design(r,q)['base']+lam(q)
 g=(angle(l+1e-5)-angle(l-1e-5))/(1.6e-5)
 curv=2*(xy(r,.001)-xy(r,0))/.001**2*g
 return coefficient(r,q),curv
def point(r,q):
 v=design(r,q)['speed'];beta,d=metrics(r,q)
 f=[];pot=[]
 for i in range(41):
  t=i*1.6
  b=12.;L=100.;R=hypot(b,t*v-24)
  c2=1+.04*K
  p=(1/(4*pi*R)-.225785/L+R**2/(6*L**3))/c2
  grad=b*(1/(4*pi*R**3)-1/(3*L**3))/c2
  f.append(-2*d*beta*p*grad)
  pot.append(beta*p*p)
 return sum(f)*1.6,sum(pot)*1.6
if __name__=='__main__':
 for r in [1,2]:
  print(r,[(omega(r,.16,p)-omega(r,.16,0))/p**2 for p in [.01,.02,.04,.08]],metrics(r,.16),point(r,.16))

def constant(a):
 # Unit cubic cell, compensated point source. Truncate Ewald sums at six.
 out=-a/(2*pi**1.5)-1/(4*a*a)
 for i in range(-6,7):
  for j in range(-6,7):
   for k in range(-6,7):
    r=hypot(i,j,k)
    if r:out+=erfc(a*r)/(4*pi*r)+exp(-(pi*r/a)**2)/(2*pi*r)**2
 return out
C0=constant(2.)
assert abs(C0-constant(2.5))<1e-13
def pot(r,L):
 s=1.6
 return (erf(r/(sqrt(2)*s))/(4*pi*r)+C0/L+(r*r+3*s*s)/(6*L**3))/(1+.04*K)
def response(r,b,L,step=.1):
 q=.16;v=design(r,q)['speed'];beta,Dx=metrics(r,q)
 def w(p):return angle(design(r,q)['base']+lam(q+h*p))/.8
 Dw=(w(.001)+w(-.001)-2*w(0))*1e6
 grid=[(i+.5)*step for i in range(round(85/step))]
 kernel=[(z,z*pot(z,L)**2*step/sqrt(pi)) for z in grid]
 def convolve(R,s):
  return sum(c*(exp(-((z-R)/s)**2)-exp(-((z+R)/s)**2)) for z,c in kernel)/(R*s)
 def calc(t,kind):
  R=hypot(b,v*t-24);s=9.5
  if kind=='broadened':s=hypot(s,t*sqrt((2*Dx**2+Dw**2)/3)/s)
  def intensity(r):return pot(r,L)**2 if kind=='point' else convolve(r,s)
  delta=.001
  ax=Dx*beta*(b/R)*(intensity(R+delta)-intensity(R-delta))/(2*delta)
  return ax,beta*intensity(R)
 out=dict(beta=beta,Dx=Dx,Dw=Dw,speed=v)
 for kind in ['point','rigid','broadened']:
  f,p=zip(*(calc(i*1.6,kind) for i in range(41)))
  def integrate(t):return list(accumulate((.8*(x+y) for x,y in zip(t,t[1:])),initial=0))
  pos=integrate(integrate(f))
  out[kind]=dict(phase=integrate(p)[-1],bend=slope(pos[-11:])-slope(pos[:11]),end=pos[-1])
 return out
def compare():
 out={}
 for name,r,b,L in [('r1',1,12,100),('r2',2,12,100),('near',1,8,100),('mid',1,18,100),('far',1,24,100),('larger',1,12,120)]:
  v=response(r,b,L)
  out[name]=v
  print(name,[f"{v[k]['bend']:.5g}" for k in ['point','rigid','broadened']],v['broadened']['phase'])
 d=json.loads(Path('results.json').read_text())
 errs=[]
 for r in d['runs']:
  if not r['case']['j']:continue
  v=load(r['i'])
  val=[pot(hypot(12,z[10]-24),100) for z in v]
  errs.append(rms(x/y/r['case']['j']-1 for x,y in zip(r['series']['phi'],val)))
 out['potential_relative_rms_max']=max(errs)
 print('relative RMS maximum',max(errs))
 out['C0']=C0
 out['quadrature_check']=response(1,12,100,.05)
 Path('polar.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':compare()
