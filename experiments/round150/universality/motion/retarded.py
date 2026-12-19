from forecast import *
from functools import lru_cache
from statistics import fmean
def predict_field(key,N):
 n,d,g,t,a,_=params(key)
 k=K/d**2;h=1+K-k;c=sqrt(.04*(k+25*h))
 l=design(1,False)[0]/d**2
 re,im,_=wave(0,d,1,False)
 x,x0=1.,complex(re,im);m=[]
 for j in range(4):
  m.append(abs(x)**2)
  x,x0=(2+.04*(fp(j)-l))*x-x0,x
 beta=.2*c*c*fmean(m)/(d*im)
 distance=36 if key=='other' else 30
 J=strength(d,a,g)
 L=.2*n/d
 @lru_cache(None)
 def phi(r2):
  r=sqrt(r2);u=0.
  for j in range(N):
   tau=(j+.5)*t/N;w=sqrt(12**2+5**2+(beta*tau/12)**2)
   v=c*(t-tau)
   u+=(exp(-((r-v)/w)**2)-exp(-((r+v)/w)**2))/w
  return J*t*u/(4*pi**1.5*c*r*N)
 def field(r):
  vals=(-1,0,1)
  return sum(phi((x*x+y*y)*L**2+(r+w*L)**2) for x in vals for y in vals for w in vals)
 point=J/(4*pi*c*c*distance)
 return dict(J=J,B=field(distance),G=.5*d*(field(distance+1/d)-field(distance-1/d)),B0=point,G0=-point/distance)
if __name__=='__main__':
 out={}
 for key in keys:
  if key=='off':continue
  v=predict_field(key,1024);u=predict_field(key,512)
  v['quadrature']=max(abs((v[k]-u[k])/v[k+'0']) for k in ('B','G'))
  print(key,v)
  out[key]=v
 Path('retarded.json').write_text(json.dumps(out,indent=1))
