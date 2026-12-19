import numpy as np,glob
from scipy.interpolate import CubicSpline
def read(f):
 d=np.load(f);z=d['z'];W=d['W'];h=z[1]-z[0]
 I=(abs(W)**2).sum(1)
 j=I.argmax(1);t=np.arange(len(j));l,m,r=I[t,j-1],I[t,j],I[t,j+1]
 pos=z[j]+.5*h*(l-r)/(l-2*m+r)
 alt=I@z/I.sum(1)
 windows=[(10,60),(50,100)]+[(i,i+100) for i in range(100,len(t)-100,100)]
 out=[]
 for lo,hi in windows:
  i=np.arange(lo,hi+1)
  for track in (pos,alt):
   v,b=np.polyfit(i,track[i],1)
   coords=v*i+b
   w=[]
   for p,row in zip(coords,W[i]):
    k=np.searchsorted(z,p)
    w.append(CubicSpline(z[k-6:k+6],row[:,k-6:k+6],axis=-1)(p))
   w=np.asarray(w)
   inner=(w[1:]*w[:-1].conj()).sum(1)
   phase=np.r_[0,np.angle(inner).cumsum()]
   amp=np.linalg.norm(w,axis=1)
   out.append((lo,v,np.polyfit(i,phase,1)[0],amp.min(),(abs(inner)/amp[1:]/amp[:-1]).min(),np.std(track[i]-coords)))
 return np.array(out).T
for f in sorted(glob.glob('*_rest_*.npz')):
 lo,_,w0,a0,*_=read(f)
 for mode in ('boost','kick','slow'):
  g=f.replace('rest',mode)
  if not glob.glob(g): continue
  lo,v,w,a,coh,rms=read(g)
  for i in range(len(lo)):
   print(g,int(lo[i]),'centroid' if i%2 else 'peak','speed %.7f ppm %+.3f amp %.5f coherence %.8f track_rms %.5f'%(v[i],1e6*(w[i]/w0[i]-np.sqrt(1-v[i]**2)),a[i]/a0[i],coh[i],rms[i]))
