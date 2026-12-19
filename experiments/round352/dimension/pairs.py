from study import *
data=load()
for d in range(2,6):
 for t in [0,1,2]:
  if t==2:hi=add([2*x for x in data[d,0,fine]],data[d,1,fine],-1)
  else:hi=data[d,t,fine]
  rates=[]
  for rho in [128,512,2048]:
   mode=response(d,t,hi,rho)
   x,th,eta,L,rate,G,re,gd=mode
   rates.append(rate)
   def dens(u):
    v=L*u;s=x+v
    y,z=G(s)
    den=-rho*(v*y+x*((y-re) if abs(v)>1e-6*x else v*gd))
    return z/(den*den+(rho*s*z)**2)*sin(angle(s))
   level=.5*dens(0)
   offsets=[]
   for sign in [-1,1]:
    lo=0.;up=3.
    assert dens(sign*up)<level
    for j in range(50):
     u=(lo+up)/2
     if dens(sign*u)>level:lo=u
     else:up=u
    v=L*sign*u
    offsets.append(2*asin(v/(4*sin((angle(x+v)+th)/2)))/rate)
   assert abs((offsets[1]-offsets[0])/2-1)<.01
   print('D type rho eta predictedWidth left/width right/width',d,t,rho,eta,rate,*offsets)
  print('slope',d,t,log(rates[-1]/rates[-2],4))
