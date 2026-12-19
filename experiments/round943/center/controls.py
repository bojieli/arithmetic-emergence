from estimate import *
def features(D,tag,h=1.,dt=.125,scaled=True,cal=True):
 q=estimate(D,tag,h,dt,scaled,cal)
 x=q['x'];arg=np.maximum(x,1.e-5)
 d=D/c;Q=charge('weak',d)
 scale=1+q['b'] if scaled else 1.
 tau=q['tau']
 w=np.load(f'{tag}_{h}_{dt}.npz')
 r=np.arange(w['phase'].shape[1])*h
 f=root/f'uniform_{tag[0]}w{D}_.04_1080_2'
 a=np.load(str(f)+'.npy')
 fix,mov=mode(a[:,0]),mode(a[:,1])
 # Exact boosted phase on a rigid radial template. Determine speed by one correction from measured overlap.
 def rigid(v,ref):
  g=1/np.sqrt(1-v*v)
  p=scale*g*arg
  u=tau+v*p
  # Preserve the isolated clock's phase change and its small change of label orientation
  raw=w['a']
  shift=np.angle((CubicSpline(t,raw,axis=0)(u)*CubicSpline(t,raw,axis=0)(tau).conj()).sum(1))
  return ref+(q['ov']-local(w['phase'],r,u,p)-shift)/(q['om']*p)
 v=np.where(t>=600,q['v'],0.)
 for _ in range(2):v=rigid(v,v)
 q['rigid']=v
 z=a.mean(2)
 # Local neutral quadratic inferred from slope at launch and difference at centroid
 dm=np.loadtxt(str(f)+'.txt').reshape(-1,2,3,10)[:,0,1,9]*c
 bx=q['bx']
 dif=z[:,1]-z[:,0]+Q(t-d+x)/(d-x)-Q(t-d)/d
 k=(dif-x*(dm-bx))/arg**2
 q['vertex']=-(dm-bx)/(2*k+1.e-30)
 neutral=w['neutral']
 # remove the isolated departure from quadratic on the same detector interval
 dg=-scale**2*local(neutral,r,tau,arg*scale,1)
 dz=scale*(local(neutral,r,tau,0*t)-local(neutral,r,tau,arg*scale))
 kt=(dz-arg*dg)/arg**2
 q['corrected']=q['vertex']+arg+dg/(2*kt+1.e-30)
 # Reconstruct phase slope in the alternative neutral-center coordinate
 p0=q['md']
 curvature=local(w['phase'],r,tau,np.maximum(p0,0.)*scale)-local(w['phase'],r,tau,abs(p0-x)*scale)
 q['adjust']=(q['ov']-curvature)/(q['om']*arg*scale)
 return q
def kinetic(q,k):
 v=q[k]
 return (1+q['b'])*(1-np.sqrt(1-np.minimum(v*v,.99)))
if __name__=='__main__':
 for D in [200,240,300]:
  print('D, h,dt,scale,cal window velocity terms V v rigid adjusted raw')
  for args in [(1.,.125,True,True),(2.,.125,True,True),(1.,.0625,True,True),(.5,.0625,True,True),(1.,.125,False,True),(1.,.125,True,False)]:
   a,b=[features(D,k,*args) for k in ['weak','mixed']]
   for lo,hi in [(720,900),(900,1072)]:
    u=np.arange(lo,hi+1)
    print('vel',D,*args,lo,*np.round([rate(1.e6*(kinetic(b,k)-kinetic(a,k)),u) for k in ['V','v','rigid','adjust','unc']],6))
   if args==(1.,.125,True,True):
    for lo,hi in [(720,900),(900,1072)]:
     u=np.arange(lo,hi+1)
     print('center',D,lo,'diff endpoint, mean, RMS residual of M−W vs point')
     for k in ['X','x','amp','neutral','md','vertex','corrected']:
      y=b[k]-a[k]
      print(k,*np.round([y[hi],y[u].mean(),np.mean((y[u]-b['X'][u]+a['X'][u])**2)**.5],6))
     for k in ['x','amp','neutral','md','vertex','corrected']:
      print('rms',D,lo,k,*np.round([np.mean((q[k][u]-q['X'][u])**2)**.5 for q in [a,b]],6))
