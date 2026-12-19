import numpy as np,glob
from scipy.interpolate import CubicSpline
def read(f):
 X=np.load(f).reshape(201,25,5,352)[::2]
 W=np.einsum('tacx,c->tax',X,np.exp(4j*np.pi*np.arange(5)/5))/5
 I=(abs(W)**2).sum(1)
 t=np.arange(len(I))*1.
 j=I.argmax(1);i=np.arange(len(t));l,m,r=I[i,j-1],I[i,j],I[i,j+1]
 pos=j-176+.5*(l-r)/(l-2*m+r)
 alt=I@(np.arange(352)-176)/I.sum(1)
 rows=[]
 for lo in (10,50):
  mask=(t>=lo)&(t<=lo+50)
  for track in (pos,alt):
   v,b=np.polyfit(t[mask],track[mask],1)
   w=np.array([CubicSpline(np.arange(352),row,axis=-1)(p) for row,p in zip(W[mask],(v*t[mask]+b)+176)])
   phase=np.r_[0,np.angle((w[1:]*w[:-1].conj()).sum(1)).cumsum()]
   rows.append((v,np.polyfit(t[mask],phase,1)[0]))
 return np.array(rows).T
for f in sorted(glob.glob('long/*_rest_*.npy')):
 v0,w0=read(f)
 for mode in ('boost','kick','slow'):
  g=f.replace('rest',mode)
  if not glob.glob(g):continue
  v,w=read(g)
  print(g,'v',v.round(7),'residual_ppm',((w/w0-np.sqrt(1-v*v))*1e6).round(3))
