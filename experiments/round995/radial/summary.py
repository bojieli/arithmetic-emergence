from analysis import *
for tag in tags:
 for name,h,d in [('main',.5,.04),('main',.5,.02),('main',1.,.04),('trim',.5,.04),('loaded',.5,.04),('later',.5,.04)]:
  try:j,e=load(tag,h,d,name)
  except FileNotFoundError:continue
  print(tag,name,h,d)
  if name=='main' and d==.02:
   j0,e0=load(tag)
   j=(4*j-j0)/3
  print('global and cumulative by radius')
  for R in [9999,48,64,80,96,120,160,220]:
   print(R,*np.round(j[:,:cuts.index(R)+1,0].sum(axis=1),3))
  print('T1200 diff',np.round((load(tag,h,d,name)[0]-load(tag,h,d,name,T=1200)[0])[:,:,0].sum(axis=1),3))
  print('exterior energy at t=300,600,900,1200,1500 and avg outward current / energy t400–1200')
  for R in [80,96,120,160]:
   z=e[:,cuts.index(R)+1:].sum(axis=1)
   print(R,np.round(1e6*z[749::750,0],2),round(z[999:3000,1].sum()/z[999:3000,0].sum(),4))
  # Equal-time approximation using the nonuniform energy second moment
  t=.4*np.arange(1,len(e)+1)
  for R in [80,9999]:
   A=e[:,:cuts.index(R)+1,2].sum(axis=1)
   out=[]
   for w in [150,300,450,600]:
    u=(t-(525 if name=='later' else 225))/w
    # p'' has jumps at edges so spline the integral over the exact interval
    from scipy.interpolate import CubicSpline
    g=CubicSpline(u,A)
    v=np.linspace(0,1,3001)
    out.append(1e6*20/w**2*simpson(g(v)*(1-6*v+6*v*v),x=v))
   print('energy second moment',R,*np.round(out,2))
