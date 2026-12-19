import sys,numpy as np
sys.path.insert(0,'../../round1132/speed')
from score import calc,phi,fit,pair,rc
C='../../round1124/overtone/compact/'
F='../../round1132/speed/compact/'
W=70/phi
def intervals(d,v):
 step=int(np.ceil(1000/np.sqrt(1-v*v)))
 total=sq=peak=0
 for i in range(2000,len(d)-step):
  e=(d[i+step:]-d[i])*(1e6/np.sqrt(1-v*v))/np.arange(step,len(d)-i)
  total+=len(e);sq+=np.dot(e,e)
  peak=max(peak,max(e.max(),-e.min()))
 return np.array([peak,np.sqrt(sq/total)])
def norm(d):
 x=d[2000:]-d[2000]
 return [abs(x).max(),np.sqrt(np.mean(x*x))]
def stats(a,b,v):
 y=intervals(a[2]-b[2],v)
 x=np.array([*y,*norm(a[0]-b[0]),*norm(a[1]-b[1]),abs(a[3]-b[3])])
 print('interval max rms ppm, rest increment max rms rad, moving increment max rms rad, delta slope ppm',x)
 return x
def obs(r,z,v):
 a=pair(r,z,v)
 return (r,z,a,1e6*(fit(z)/fit(r)/rc.s-1))
def extrap(a,b,f,v):
 return obs(*[(1+f)*a[i]-f*b[i] for i in [0,1]],v)
if __name__=='__main__':
 x=obs(calc(C+'coarserest',W),calc(C+'coarse',W),.3)
 y=obs(calc(C+'rest',W),calc(C+'axial',W),.3)
 print('forecast dt=.025')
 pred=extrap(y,x,.25,.3)
 if '--forecast' in sys.argv:sys.exit()
 z=obs(calc('compact/rest',W),calc('compact/axial',W),.3)
 print('order',np.log2(stats(x,y,.3)/stats(y,z,.3)))
 print('phase forecast error');stats(pred,z,.3)
 print('direct age forecast error max rms',intervals(1.25*y[2]-.25*x[2]-z[2],.3))
 print('Richardson')
 a=extrap(y,x,1/3,.3);b=extrap(z,y,1/3,.3);stats(a,b,.3)
 print('direct age Richardson residual max rms',intervals((5*y[2]-x[2]-4*z[2])/3,.3))
 if '--slow' not in sys.argv:
  print('v=.5')
  y=obs(y[0],calc(F+'scaled',W),.5);z=obs(z[0],calc('compact/fast',W),.5)
  stats(y,z,.5);print('conditional Richardson');extrap(z,y,1/3,.5)
