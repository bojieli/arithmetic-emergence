from pairs import *
import cmath as cm
def poly(r,t):return t**5-10*t**3+coef(r)*t
def path(r,n,t):
 x=cm.acos(poly(r,t)/2)/5
 p=[x,.1*pi,.13];k=s.kap/n**2
 def l(x):
  P=[x,*p[1:]]
  a,b=s.ab(1/n);l,d,e=s.higher(1/n)
  z=[cm.sin(5*y)**2 for y in P]
  T=[4*cm.sin(2.5*y)**2 for y in P]
  return k*(6-2*cos(.13)-t)+(s.B-k)*sum(y*(1+a*z[i]-b*(sum(z)-z[i])+l*y*z[i]-d*(z[i-1]**2+z[i-2]**2)+e*z[i-1]*z[i-2])for i,y in enumerate(T))
 lam=l(x)
 Dx=(l(x+1e-6)-l(x-1e-6))/2e-6
 fx=-10*cm.sin(5*x)
 return zp(lam,lam)*Dx,-zp(lam,lam)*k*fx
print('n r critical_t fcrit abs_fxZk pole_ratio_1e-8_1e-10 weighted_ratio')
for n,r,a,b in product([1,4,16,64],[1,2],[-1,1],[-1,1]):
 t=b*sqrt(3+a*sqrt(9-coef(r)/5))
 _,res=path(r,n,t)
 assert abs(deriv(r,t))<1e-12 and abs(poly(r,t))>4 and abs(res)>1e-9
 vals=[]
 for dt in (1e-8,1e-10):
  A,B=path(r,n,t+dt);d=deriv(r,t+dt)
  # isolate remaining pole after subtracting central hopping
  vals.append([abs(B/d),abs(B*d)])
 ratios=[x/y for x,y in zip(vals[0],vals[1])]
 print(n,r,*['%.9g'%x for x in [t,poly(r,t),abs(res),*ratios]])
 assert abs(ratios[0]-.01)<1e-5 and abs(ratios[1]-100)<.1
