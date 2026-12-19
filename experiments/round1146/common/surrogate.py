from common import *
from scipy.interpolate import PPoly
def interp(x,y,cubic):
 if cubic:return PchipInterpolator(x,y,extrapolate=False)
 return PPoly(np.array([np.diff(y)/np.diff(x),y[:-1]]),x,extrapolate=False)
def inv(f,x,y,t):
 lo=np.interp(t,y,x)
 for _ in range(4):lo=np.clip(lo-(f(lo)-t)/f(lo,1),x[0],x[-1])
 assert max(abs(f(lo)-t))<1e-8
 return lo
def run(cubic):
 curves={k:interp(*raw(k),cubic) for k in cases['joint']}
 f,g=curves['rest'],curves['wide']
 cap=g.x[-1]
 def M(p):
  fixed=np.minimum(p,cap)
  return f(p)+.5*(g(fixed)-f(fixed))
 p,t=raw('wide');d=np.diff(f(p[[2393,3548]]))[0];u=t[3548]-t[2393]
 print('cubic',cubic,'durations',d,u,'lower bound',1e6*(d-u)/(d+u))
 for name,tfun in curves.items():
  x,y=raw(name);T=np.linspace(y[2000],y[-1],24001)
  z=inv(tfun,x,y,T)
  print('quarter-grid',name,'mean',bound(M(z),T),end=' ')
  for tab in ['tight-f','strict']:
   a=np.load('tables/'+tab+'.npz')
   print(tab,bound(np.interp(z,a['x'],a['y']),T),end=' ')
  print()
  # H(p)=M(p)-T(p) is piecewise polynomial on union, with derivative extrema at cell boundaries and quadratic vertices.
  lo,hi=x[2000],x[-1]
  knots=np.unique(np.concatenate([q.x[(q.x>=lo)&(q.x<=hi)] for q in curves.values()]))
  if cubic:
   # reconstruct exact derivative quadratic via three interior Chebyshev-like sample nodes
   def derivative(p):
    return f(p,1)+np.where(p<cap,.5*(g(np.minimum(cap,p),1)-f(np.minimum(cap,p),1)),0)-tfun(p,1)
   def evalat(frac):return derivative(knots[:-1]+frac*np.diff(knots))
   L,C,R=[evalat(a) for a in [.25,.5,.75]]
   A=(L+R)/2-C;B=(R-L)/2
   vertex=np.divide(-B,2*A,out=np.full_like(A,np.inf),where=A!=0)
   maxder=np.maximum(abs(4*A-2*B+C),abs(4*A+2*B+C))
   x0=np.clip(vertex,-2,2)
   maxder=np.maximum(maxder,abs(A*x0*x0+B*x0+C))
  else:maxder=abs(np.diff(M(knots)-tfun(knots))/np.diff(knots))
  for level in [8,64]:
   p=(knots[:-1,None]+np.diff(knots)[:,None]*np.arange(level)/level).ravel()
   p=np.r_[p,knots[-1]]
   y=tfun(p);D=M(p)-y
   # upper end of later cell vs lower end of earlier cell extends any duration
   # for denominator use the smaller of permitted endpoint separations, clamped at 1000
   span=1.00000001*np.repeat(maxder,level)*np.diff(p)+1e-9
   # If error E>=0 holds for all adjacent left endpoints at tolerance E after compensating length, it holds throughout cells.
   a=np.searchsorted(y[:-1],y[1:]-1000+1e-9,'right')-1
   ok=a>=0
   def excess(ppm):
    e=ppm*1e-6
    return max(np.max((sign*D[:-1]+span-e*y[:-1])[ok]-np.minimum.accumulate(sign*D[:-1]-span-e*y[1:])[a[ok]]) for sign in (-1,1))
   l,h=0,1000
   assert excess(h)<0
   for it in range(20):
    if excess((l+h)*.5)>0:l=(l+h)*.5
    else:h=(l+h)*.5
   print('continuous upper',name,level,h)
if __name__=='__main__':run(True);run(False)
