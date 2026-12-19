import numpy as np,glob
from scipy.interpolate import CubicSpline
x,y=np.indices((5,5));idx=np.arange(25);opp=(5*((-x)%5)+(-y)%5).ravel()
lookup=np.searchsorted(idx[idx<=opp],np.minimum(idx,opp))
for f in glob.glob('raw*.npz'):
 d=np.load(f);r=d['r'];A=d['A'].copy();A[:,0]-=1
 cs=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([A[:3][::-1],A]))
 rr=np.arange(1601)*.25
 a=cs(rr); b=cs(rr,1)
 u=np.clip((rr-200)/80,0,1)[:,None,None]
 b[:,3:]=b[:,3:]*np.cos(u*np.pi/2)**2-a[:,3:]*np.sin(u*np.pi)*np.pi/160
 a[:,3:]*=np.cos(u*np.pi/2)**2
 mode='pure' if f.endswith('1.npz') else ('weak' if d['w']>.4 else 'mixed')
 X=np.zeros((4,1601,25,5))
 X[0]+=a[:,0,lookup,None];X[2]+=b[:,0,lookup,None]
 for j in range(1,5):
    c=np.exp(4j*np.pi*j*np.arange(5)/5)
    def value(a):return 2*(a[:,2*j-1,lookup,None]+1j*a[:,2*j,lookup,None])*c
    Z=value(a);W=j*d['w']
    X[0]+=Z.real;X[1]+=Z.imag*W;X[2]+=value(b).real;X[3]-=Z.real*W**2
 X.transpose(0,2,3,1).copy().tofile(mode+'.bin')
