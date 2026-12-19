from generate import *
import csv
from scipy.signal import find_peaks
out=[]
def process(q,k,X,h):
 t=q[:,0];i=np.where((t>=1200)&(t<=3072))[0]
 y=.02*(q[:,[3,7]]-shift(t)[:,None])
 def at(lag):
  z=.5*(y[i]+y[i-lag])
  return np.c_[z,z[:,1]-z[:,0]]
 rms=np.array([np.sqrt(np.mean((y[i,0]+y[i-l,0])**2))/2 for l in range(1441)])
 local=find_peaks(-rms)[0]
 print(k,X,h,'best and local',rms.argmin()/2,local/2)
 L=int(np.argmin(rms))
 for label,lag in [('best',L),('integer',round(L/2)*2),('single',0),('fixed',720),('double',1440),('prior',round(720/k**2)),('previous',round(2*base))]:
  a=at(lag)
  r=np.sqrt(np.mean(a*a,0))
  peaks=np.max(abs(a[64:]-a[:-64]),0)*1e6/32
  out.append(dict(scale=k,X=X,h=h,label=label,lag=lag/2,rms=r[0],central=r[1],pair=r[2],ratio=r[0]/rms[0],ppm=peaks[0],ppmC=peaks[1],ppmPair=peaks[2],maxage=max(abs(a[:,0])),charge=.02*np.max(abs(q[:,[5,9]]))))
  if X==44 and h==.25:print(label,lag/2,*np.round(r,7),*np.round(peaks,2))
 return L/2
base=360
base=process(np.load('../../round1250/susceptibility/c_0.25_4_4096.npz')['y'],1,44,.25)
for path in sorted(Path('.').glob('resp_*.npz')):
 _,k,X,h=path.stem.split('_')
 process(np.load(path)['y'],float(k),int(X),float(h))
with open('predictions.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
