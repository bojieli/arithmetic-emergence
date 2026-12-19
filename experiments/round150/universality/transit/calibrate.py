from timing import *
def launch(dist,g,bias=0.):
 n=600;start=-5*dist//2;end=-start
 x=[(j-start+n//2)%n-n//2 for j in range(n)]
 def pulse(i):
  z=abs(i)/15
  return exp(-z*z/2)*(1 if z<=2.5 else .5*(1+cos(2*pi*(z-2.5))) if z<3 else 0.)
 u=[pulse(i) for i in x];v=u[:]
 out=[]
 for t in range(301):
  out.append(u[end]/e[t%4])
  b=bias*e[t%4];b=b/sqrt(1+b*b)
  a=K*(1-1.6*g*b);f=-.4*K*g*b
  u,v=[2*u[j]-v[j]+.04*(fp(t)*u[j]+a*(u[j-1]+u[(j+1)%n]-2*u[j])+f*(u[j-4]+u[(j+4)%n]-2*u[j])+u[j-5]+u[(j+5)%n]-2*u[j]) for j in range(n)],u
 return out
def analytic(d):
 kappa=4*K/(25+K)
 beta=2.1724051896365433
 J=.025032102347222043
 def phi(r,t):
  r=max(1e-6,abs(r))
  u=0.
  for i in range(300):
   tau=(i+.5)*t/300
   w=sqrt(12**2+(beta*tau/12)**2)
   z=c*(t-tau)
   u+=(exp(-((r-z)/w)**2)-exp(-((r+z)/w)**2))/w
  return J*t*u/(4*pi**1.5*c*r*300)
 vals=[phi(-d/2+d*(i+.5)/200,40+d*(i+.5)/200/c) for i in range(200)]
 return .032*kappa*d/c*sum(vals)/len(vals)
if __name__=='__main__':
 out={}
 for d in (32,40,48):
  z=launch(d,.032)
  out[d]=dict(bounds=envelope(d),free=timing(z,z,d),uniform=timing(launch(d,.032,.0001),z,d),negative=timing(launch(d,.032,-.0001),z,d),geometric=analytic(d))
  print(d,out[d])
 Path('prediction.json').write_text(json.dumps(out,indent=1))
