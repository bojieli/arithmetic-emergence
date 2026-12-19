from controls import *
from scipy.integrate import cumulative_trapezoid
def variant(D,tag,h=1.,dt=.125,clock='direct'):
 q=estimate(D,tag,h,dt)
 x=q['x'];d=D/c
 w=np.load(f'{tag}_{h}_{dt}.npz')
 r=np.arange(w['phase'].shape[1])*h
 arg=np.maximum(1.e-5,x)
 f=root/f'uniform_{tag[0]}w{D}_.04_1080_2'
 z=np.load(str(f)+'.npy').mean(2)
 dm=np.loadtxt(str(f)+'.txt').reshape(-1,2,3,10)[:,0,1,9]*c
 scale=1+q['b']
 if clock=='direct':tau=t+cumulative_trapezoid(q['b'],initial=0)
 elif clock=='point':
  u,y,*_=run(D,tag)
  tau=t+cumulative_trapezoid(q['b'],initial=0)-CubicSpline(u,y.sum(0))(t)
 elif clock=='clock':tau=q['tau']
 elif clock=='unscaled':
  tau=q['tau']
  scale=np.ones_like(x)
 elif clock=='none':tau=t
 om=CubicSpline(t,phase(w['a']))(tau,1)
 p=arg*scale
 Q=charge('weak',d)
 dens=local(w['neutral'],r,tau,p)-local(w['neutral'],r,tau,t*0)
 delta=z[:,1]-z[:,0] +Q(t-d+x)/(d-x)-Q(t-d)/d
 dg=-scale**2*local(w['neutral'],r,tau,p,1)
 dz=-scale*dens
 def vertex(dz,dg):
  return -.5*arg**2*dg/(dz-arg*dg+1.e-18)
 center=vertex(delta,dm-q['bx'])-vertex(dz,dg)+arg
 curv=local(w['phase'],r,tau,p)
 v=(q['ov']-curv)/(om*p)
 q['center']=center;q['vel']=v
 q['slope']=(delta-dz)/(scale**2*local(w['neutral'],r,tau,p,1)+1.e-18)+arg
 return q
def spectrum(y):
 f=np.fft.rfftfreq(len(y))
 p=abs(np.fft.rfft(np.hanning(len(y))*(y-y.mean())))**2
 i=p.argmax()
 return np.round([f[i]*2*np.pi,p[f>.04].sum()/p.sum(),p[f>.1].sum()/p.sum()],5)
if __name__=='__main__':
 for D in [200,240,300]:
  for u in [np.arange(720,901),np.arange(900,1073)]:
   for h,dt,clock in [(1.,.125,'clock'),(1.,.125,'direct'),(1.,.125,'point'),(.5,.0625,'direct'),(1.,.125,'none'),(1.,.125,'unscaled')]:
    a,b=[variant(D,k,h,dt,clock) for k in ['weak','mixed']]
    rms=lambda x:np.mean(x[u]**2)**.5
    kin=rate((kinetic(b,'vel')-kinetic(a,'vel'))*1e6,u)
    errs=[rms((b[k]-a[k])-(b['X']-a['X'])) for k in ['x','slope','center']]
    print('est',D,u[0],h,dt,clock,*np.round([kin,*errs,rms(b['vel']-b['V']),rms(a['vel']-a['V'])],7))
   if u[0]==900:
    for tag,q in zip(['W','M'],[a,b]):
     for k in ['x','amp']:
      print('spec',D,tag,k,spectrum((q[k]-q['X'])[700:1073]))
    for width in [11,21,31,51,91,121]:
     g=savgol_filter((b['x']-b['X'])-(a['x']-a['X']),width,3)
     print('smoothed M-W',D,width,rms(g),g[1072])
