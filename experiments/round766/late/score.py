import numpy as np
from pathlib import Path
from init import c
Q=.8879636367810232
def load(tag):
 a=np.loadtxt(f'tour_{tag}_{h}_720_2.txt')
 x=a[a[:,2]==R].reshape(721,-1,8)
 assert np.all(np.isfinite(a)) and np.array_equal(x[:,0,0],np.arange(721))
 return x
def fit(D):
 pair=load('pair'+str(D))
 ref=load('iso')
 t=ref[start:,0,0]
 w=np.polyfit(t,ref[start:,0,6],1)[0]
 u=t-t.mean()
 y=pair[start:,0,3]-pair[start:,1,3]
 B=np.column_stack([np.ones(len(t)),u,u*u/2])
 waves=np.column_stack([np.cos(2*w*t),np.sin(2*w*t)])
 def regress(X):
  a=np.linalg.lstsq(X,y,rcond=None)[0]
  return a[2],np.sqrt(np.mean((X@a-y)**2))
 bare,err0=regress(B)
 acc,err=regress(np.column_stack([B,waves]))
 alt,_=regress(np.column_stack([B,waves,u[:,None]*waves,(u*u)[:,None]*waves]))
 linear=np.column_stack([B[:,:2],waves])
 drift=np.linalg.lstsq(linear,y,rcond=None)[0]
 constant=np.sqrt(np.mean((linear@drift-y)**2))
 pred=2*c**3*Q/D**2
 print(h,R,start,D,'closure',y[-1],'a/pred/bare/alt',1e6*np.array([acc,pred,bare,alt]),'rms linear quadratic',constant,err)
 return acc/pred
for h in ['.08','.04']:
 for R in [36,28,42]:
  for start in [480,540,520]:
   try:r=np.array([fit(D) for D in [200,240]])
   except FileNotFoundError:continue
   print('relative',r,'ratio',r[0]/r[1],'pass',np.all(abs(r-1)<.2) and abs(r[0]/r[1]-1)<.15)
