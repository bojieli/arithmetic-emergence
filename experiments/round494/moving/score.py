import numpy as np,glob
from scipy.interpolate import CubicSpline
def read(f):
 n,h,dt=f[:-4].split('_')[-3:];n=int(n);h=float(h)
 X=np.load(f).reshape(-1,25,5,n)
 W=np.einsum('tacx,c->tax',X,np.exp(4j*np.pi*np.arange(5)/5))/5
 I=(abs(W)**2).sum(1)
 t=np.arange(len(I))*.5;mask=t>=10
 j=I.argmax(1);i=np.arange(len(t));l,m,r=I[i,j-1],I[i,j],I[i,j+1]
 pos=(j-n//2+.5*(l-r)/(l-2*m+r))*h
 v,b=np.polyfit(t[mask],pos[mask],1)
 w=np.array([CubicSpline(np.arange(n),row,axis=-1)(p) for row,p in zip(W,(v*t+b)/h+n//2)])
 phase=np.r_[0,np.angle((w[1:]*w[:-1].conj()).sum(1)).cumsum()]
 return v,np.polyfit(t[mask],phase[mask],1)[0]
for f in sorted(glob.glob('runs/*_rest_*.npy')):
 v0,w0=read(f)
 for m in ('boost','kick','slow'):
  g=f.replace('rest',m)
  if not glob.glob(g):continue
  v,w=read(g)
  print(g, 'speed %.7f ratio %.8f residual %+.3g'%(v,w/w0,w/w0-np.sqrt(1-v*v)))
