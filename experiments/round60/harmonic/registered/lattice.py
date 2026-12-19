import math
def calc(w,v,d,a):
 n=2 if d==2 else 1
 dt=.2
 wgt=[(1.,1.),(.2,.25)]
 b=a/(4*1.01)
 rho=math.exp(-b*(v*dt)**2)
 def omega(k):
  arg=math.cos(w*dt)-dt**2*n*sum(g*math.exp(-b*h*h)*(1-math.cos(h*k/math.sqrt(n))) for h,g in wgt)
  return math.acos(arg/rho)/dt
 def velocity(k):
  num=math.sqrt(n)*sum(g*h*math.exp(-b*h*h)*math.sin(h*k/math.sqrt(n)) for h,g in wgt)
  return dt*num/(rho*math.sin(omega(k)*dt))
 lo,hi=0.,1.
 assert velocity(lo)<v<velocity(hi)
 for _ in range(60):
  k=(lo+hi)/2
  if velocity(k)>v:hi=k
  else:lo=k
 return omega(k)-k*v

def estimate(w,v,d):
 n=2 if d==2 else 1
 dt=.2;b=.1/(4*1.01);G=1/(1-v*v/1.01)
 time=math.exp(-b*G*(v*dt)**2)
 hops=[(h,g,math.exp(-b*h*h),math.exp(-b*h*h*(1+(G-1)/n))) for h,g in [(1,1),(.2,.25)]]
 def omega(k):
  a=math.cos(w*dt)-dt**2*n*sum(g*(f-u*math.cos(h*k/math.sqrt(n))) for h,g,f,u in hops)
  return math.acos(a/time)/dt
 def velocity(k):
  num=math.sqrt(n)*sum(g*h*u*math.sin(h*k/math.sqrt(n)) for h,g,f,u in hops)
  return dt*num/(time*math.sin(omega(k)*dt))
 lo,hi=0.,1.
 assert velocity(lo)<v<velocity(hi)
 for _ in range(60):
  k=(lo+hi)/2
  if velocity(k)>v:hi=k
  else:lo=k
 return omega(k)-k*v
