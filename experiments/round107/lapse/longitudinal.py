from run import *
rows=json.loads(Path('results.json').read_text())
def run(z):
 r,v=z['r'],z['v']
 base=design(r,0)['base']
 p=z['q']/h
 def omega(p):return angle(base+lam(p*h))/.8
 def B(p):return slope(base+lam(p*h))
 def deriv(f,x,d=.0001):return (f(x-2*d)-8*f(x-d)+8*f(x+d)-f(x+2*d))/(12*d)
 def hess(f,x,d=.001):return (16*(f(x+d)+f(x-d))-30*f(x)-f(x-2*d)-f(x+2*d))/(12*d*d)
 coeff=(-hess(omega,p)*B(p)+v*deriv(B,p))/gamma
 def advance(gradient):
  # Ray in a weak uniform gradient, using the complete signed local branch.
  def H(x,t):return coupled(base+lam(h*t),x*gradient,gamma)
  def velocity(x,t):return deriv(lambda a:H(x,a),t,.001)
  x=0;t=p;dt=.125
  for j in range(8):
   dx=velocity(x,t)
   dp=-deriv(lambda a:H(a,t),x,.01)
   x,t=x+dt*velocity(x+dt*dx/2,t+dt*dp/2),t-dt*deriv(lambda a:H(a,t+dt*dp/2),x+dt*dx/2,.01)
  return velocity(x,t)
 g=.002
 measured=(advance(g)-advance(-g))/(2*g*gamma)
 dilation=z['moving']/(omega(0)*sqrt(1-v*v))
 redshift=-z['shift']*(1-v*v)/(gamma*z['moving'])
 print(r,v,z['branch'],*[round(x,6) for x in [coeff,1-2*v*v,measured,dilation,redshift]])
 return dict(**z,long=coeff,ray=measured,target=1-2*v*v,dilation=dilation,redshift=redshift)
out=list(map(run,rows))
for b in 'LH':
 a=[d for d in out if d['branch']==b]
 for name in ['long','dilation','redshift']:
  e=[abs(d[name]-(d['target'] if name=='long' else 1)) for d in a]
  print(b,name,max(e),sum(x<.01 for x in e),sum(x<.05 for x in e))
print('ray',max(abs(d['ray']-d['long']) for d in out))
Path('longitudinal.json').write_text(json.dumps(out,indent=1))
