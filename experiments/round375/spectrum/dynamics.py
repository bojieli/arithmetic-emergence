import numpy as np
from scipy.signal import find_peaks
# Launch five copies for each k, independent x impulses. Observe projected return trace.
n=5;x,y,z=np.indices((5,)*3).reshape(3,-1)
def ind(i,j,k):return ((i%5)*5+j%5)*5+k%5
def run(f,amp,dt):
 f=np.array(f);phase=2*np.pi*(np.arange(5)[:,None]*y+z)/5
 init=(np.cos(phase)[:,None,:]*(x==np.arange(5)[:,None])[None,:,:]).reshape(25,-1)
 neighbors=np.array([ind(x+1,y,z),ind(x-1,y,z),ind(x,y+1,z+f[x]),ind(x,y-1,z-f[x])])
 q=amp*init;v=q*0;hist=[]
 for i in range(round(1024/dt)):
  hist.append((q*init).sum(1).reshape(5,5).sum(1))
  u=q+.5*q*q
  a=-(1+q)*(4*u-sum(u[:,j] for j in neighbors))/8
  v+=a*(dt if i else dt/2);q+=v*dt
 ts=np.array(hist)
 w=np.fft.rfftfreq(len(ts)*8,dt)*2*np.pi
 spectrum=np.abs(np.fft.rfft(ts*np.hanning(len(ts))[:,None],len(ts)*8,axis=0))
 est=[]
 for s in spectrum.T:
  peaks=find_peaks(s,height=.12*s.max())[0]
  j=peaks[0];v=np.log(s[j-1:j+2]);delta=.5*(v[0]-v[2])/(v[0]+v[2]-2*v[1])
  est.append(2*np.sin((w[j]+delta*w[1])*dt/2)/dt)
 return np.array(est)
for f in [[0,1,2,3,4],[2,1,3,4,0],[0,1,3,2,4],[0,1,1,3,4]]:
 exact=np.array([float(r.split()[7+i]) for r in open('scan1.txt') if list(map(int,r.split()[:5]))==f for i in range(5)])
 for amp,dt in [(.0001,.2),(.00001,.2),(.00001,.1)]:
  obs=run(f,amp,dt)
  print(f,amp,dt,obs,np.max(abs(obs-exact)),np.ptp(obs)/max(obs),flush=True)
