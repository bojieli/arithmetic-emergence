from transfer import *
from source_data import data
from delay import variant
from scipy.integrate import cumulative_trapezoid
def parts(D,tag,u,width=65):
 d=D/c;Q=charge('weak',d)
 target,ph=get(D,tag)
 x,v,_=demod(target,ph,width)
 raw,p,pv,a,av=data(D,tag[0],1)
 alt=variant(D,tag)['vel']
 X,V,A=point(D,tag)
 yy=[]; bounds=[]
 for m in range(6):
  xx=X[u] if m==0 else x[u]
  vel=[V,V,v,alt,v,alt][m][u]
  if m>=4:
   def pos(s):return CubicSpline(np.arange(721),p,extrapolate=False)(s)
   def speed(s):return CubicSpline(np.arange(721),pv,extrapolate=False)(s)
  else:
   def pos(s):return CubicSpline(np.arange(721),a,extrapolate=False)(s)
   def speed(s):return CubicSpline(np.arange(721),av,extrapolate=False)(s)
  if min(u-d)>460 and max(u-d+xx)<709:
   s=u-d+xx
   for _ in range(5):s=u-d+xx+pos(s)
   assert min(s)>450 and max(s)<720
   w=speed(s)
  else:
   if m>=4:break
   t0,_,a0,b0,_=run(D,tag)
   s=u-d+xx
   for _ in range(5):s=u-d+xx+CubicSpline(t0,a0[1])(s)
   w=CubicSpline(t0,b0[1])(s)
  b=-Q(s)*np.sqrt((1+w)/(1-w))/(u-s)
  r=1-Q(u-d)/d-(1+b)*np.sqrt(1-vel**2)
  yy.append(cumulative_trapezoid(r,u,initial=0)*1e6)
  bounds.append([s.min(),s.max()])
 return np.array(yy),bounds
for D in (200,240,300):
 for u in (np.arange(900,1073),np.arange(max(720,round(D/c)+470),min(round(D/c)+696,1073))):
  z,q=parts(D,'mixed',u);y,p=parts(D,'weak',u)
  print(D,u[0],u[-1],np.round(q[-1],3),'base, replace x, x/v, x/phase, prev two with source replaced',np.round(np.polyfit(u,(z-y).T,1)[0],6))
