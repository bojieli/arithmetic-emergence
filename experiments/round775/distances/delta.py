import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
Q=.8879636367810232;c=.712768189823743
def read(n,tag):
 f=Path(f'../../round{n}/distances/tour_{tag}_.04_760_2.txt')
 if not f.exists():f=Path(f'../../round783/front/{n}/tour_{tag}_.04.txt')
 a=np.loadtxt(f);m=3 if tag=='iso' else 6
 z=a[:len(a)//m*m].reshape(-1,m//3,3,8)[:,:,1,:]
 assert np.array_equal(z[:,0,0],np.arange(len(z))) and np.all(np.isfinite(z))
 return z
def metrics(n,d,end):
 i=read(n,'iso')[:end+1,0];x=read(n,f'pair{d}')[:end+1]
 assert len(x)==len(i)==end+1
 t=i[:,0];s=slice(end-200,None)
 u=(t[s]-t[s].mean())/100
 y=x[:,0,3]-x[:,1,3]
 ph=x[:,:,6].mean(1)
 B=np.column_stack([np.ones(len(u)),u,u*u/2])
 a=2*ph[s,None]
 b=2*np.polyfit(t[s],i[s,6],1)[0]*t[s,None]
 def fit(Z):return np.linalg.lstsq(Z,y[s],rcond=None)[0][2]/10000
 mod=fit(np.column_stack([B,B*np.cos(a),B*np.sin(a)]))
 simple=fit(np.column_stack([B,np.cos(b),np.sin(b)]))
 age=CubicSpline(i[:,6],t,extrapolate=False)(ph[s])
 assert np.isfinite(age).all()
 return np.array([simple,mod,1-(u@ph[s])/(u@i[s,6]),1-u@age/(100*u@u),y[s].mean(),np.min(x[:,:,5]/x[0,:,5])])
ds=range(200,321,20)
end=min([len(read(775,k))-1 for k in ['iso']+['pair'+str(d) for d in ds]])
for e in [600,640,700,760]:
 if e>end:continue
 r=np.array([[metrics(n,d,e) for d in ds] for n in [769,775]])
 print('end',e,'delta relative simple mod raw age closure norm')
 print(np.max(abs(r[1]/r[0]-1),axis=0))
 if e==760:print(r[1]/r[0]-1)
