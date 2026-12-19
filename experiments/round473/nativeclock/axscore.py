from ax import *
from scipy.optimize import minimize_scalar
from scipy.signal import savgol_filter
def slope(t,y):return np.polyfit(t,y,1)[0]
def evaljob(job):
 N,v,h,dt=job
 d=np.load('axis_'+'_'.join(map(str,job))+'.npz')
 z,W=d['z'],d['W']
 P=(abs(W)**2).sum(axis=2)
 t=np.arange(len(P))*.5
 hist=np.memmap('hist%d.bin'%N,dtype='float64',mode='r',shape=(401,2,462,25))
 # radial center extrapolation (r=0 symmetry)
 rest=(4*hist[:,0,1,:5]/.5-hist[:,0,2,:5])/3@np.exp(4j*np.pi*np.arange(5)/5)
 ph=CubicSpline(np.arange(401)*.5,np.unwrap(np.angle(rest)))
 x=[]
 for p in P:
  k=np.argmax(p)
  if k<4 or k>len(p)-5:raise RuntimeError('peak near boundary')
  curve=CubicSpline(z[k-4:k+5],-p[k-4:k+5])
  x.append(minimize_scalar(curve,bounds=(z[k-1],z[k+1]),method='bounded').x)
 x=np.array(x)
 pred=v*t
 print(*job,'peak speed, max offset',slope(t,x),max(abs(x-pred)))
 for label,track in [('nominal',pred),('peak',savgol_filter(x,17,3)),('fast',savgol_filter(x,7,3)),('slow',savgol_filter(x,33,3)),('line',np.polyval(np.polyfit(t,x,1),t))]:
    y=np.array([CubicSpline(z,row[:,0])(pt) for row,pt in zip(W,track)])
    phi=np.unwrap(np.angle(y))
    V=2*np.diff(track)
    if max(abs(V))>=1:
        print(label,'fails velocity');continue
    tau=100+np.r_[0,.5*np.sqrt(1-V*V).cumsum()]
    delta=phi-phi[0]-ph(tau)+ph(100)
    print(label,'resid, absolute, peak rad, amp, vSD',slope(t,delta)/.394591845,slope(t,phi-ph(t+100))/.394591845,max(abs(delta)),min(abs(y/y[0])),np.std(V))
if __name__=='__main__':
 for job in jobs():evaljob(job)
