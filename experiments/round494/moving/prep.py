import numpy as np,glob
from scipy.interpolate import CubicSpline
for f in glob.glob('raw*.npz'):
 d=np.load(f);r=d['r'];A=d['A'].copy();A[:,0]-=1
 cs=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([A[:3][::-1],A]))
 rr=np.arange(20001)*.02
 a=cs(rr); b=cs(rr,1)
 u=np.clip((rr-200)/80,0,1)[:,None,None]
 b[:,3:]=b[:,3:]*np.cos(u*np.pi/2)**2-a[:,3:]*np.sin(u*np.pi)*np.pi/160
 a[:,3:]*=np.cos(u*np.pi/2)**2
 np.savez('pure' if f.endswith('1.npz') else ('weak' if d['w']>.4 else 'mixed'),A=a,B=b,w=d['w'])
