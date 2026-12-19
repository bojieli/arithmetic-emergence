import numpy as np
from scipy.signal import savgol_filter, find_peaks
from scipy.interpolate import CubicSpline
def phase(q,c):
 return -np.unwrap(np.angle(q[:,c]+1j*q[:,c+1]))
for r,k in [(1,115),(2,150)]:
 b,a=[np.loadtxt(f'data/r{r}_12_250_{v}.dat') for v in [0,k]]
 t=np.arange(len(b));x=a[:,60]/a[:,31]
 tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(savgol_filter(x,31,2))**2))]
 at=lambda v:CubicSpline(t,v)(tau)
 def profile(q):
    w=np.sqrt(q[:,42]/q[:,31]-((q[:,58:61]/q[:,31,None])**2).sum(axis=1))
    return np.vstack([w/w[0],q[:,75],q[:,68]/q[0,11],np.abs(q[:,69]+1j*q[:,70])/np.abs(q[0,69]+1j*q[0,70])])
 B,A=profile(b),profile(a)
 for i in range(4):
    for h,name in [(B,'rest'),(A,'move')]:
        H=savgol_filter(h[i],31,2)
        p=find_peaks(H,distance=30,prominence=.02)[0]
        u=find_peaks(-H,distance=30,prominence=.02)[0]
        times=t if name=='rest' else tau
        print(r,name,i,'peak, trough in proper time',np.round(times[p],2),np.round(times[u],2))
    print(r,'std diff',i,np.std(A[i]-at(B[i])))
 for c in [69,71,73]:
    phi=phase(a,c)-at(phase(b,c))
    print(r,c,'phase mismatch 0,105,210,315,420',phi[::105])
 for i in [0,105,210,315,420]:
    print('t tau',i,tau[i], 'rel rms S E mag',A[:,i], 'rest', [at(u)[i] for u in B])
 for w in [15,31,61]:
    vel=np.diff(savgol_filter(x,w,2))
    # At first order in an arbitrary launch delay, re-aligning the rest series could absorb a trend.
    tau=np.r_[0,np.cumsum(np.sqrt(1-vel**2))]
    slopes=[]
    for dt in [-10,-5,0,5,10]:
        P=phase(a,69);B=phase(b,69);late=t>=210
        assert (tau[late]+dt).max()<=420
        err=P[late]-CubicSpline(t,B)(tau[late]+dt)
        resid=np.polyfit(t[late],err,1)[0]/np.polyfit(t[late],B[late],1)[0]
        slopes.append(resid)
    print('rest delay sensitivity',r,w,slopes)
