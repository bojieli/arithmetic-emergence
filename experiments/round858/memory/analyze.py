from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import savgol_filter
tags=['weak','mixed','pure']
def load(s):
 return [np.load(s.replace('*',i)+'.npz') for i in tags]
def rms(x):return np.sqrt(np.mean(x*x))
def slope(y,t):
 u=t-t.mean()
 return np.dot(u,y)/(u@u)
def fit(y,t):
 def at(p):
  r=2*np.pi*t/p
  X=np.array([np.ones(len(t)),t-t.mean(),np.sin(r),np.cos(r)]).T
  w=np.linalg.lstsq(X,y,rcond=None)[0]
  return w,rms(y-X@w)
 def cost(p):return at(p)[1]
 p=np.arange(450,2300,10)
 b=p[np.argmin([cost(b) for b in p])]
 v=minimize_scalar(cost,bounds=(b-12,b+12),method='bounded')
 w,e=at(v.x)
 return v.x,w[1],np.linalg.norm(w[2:]),e
def data(z):
 return np.array([q['R'] for q in z])
def series(z):
 R=data(z)
 return np.vstack([R,R[1:]-R[0]])
def analyze(s):
 z=load(s)
 R=series(z)
 print(s)
 print('case start end slope duration amplitude drift rms_err ratio')
 for j,(label,row) in enumerate(zip(['W','M','P','M-W','P-W'],R)):
  T=len(row)-1
  for i,k in [(540,T),(540,2340),(T-1800,T)]:
   t=np.arange(i,k+1)
   p,b,a,e=fit(row[t],t)
   print(label,i,k,*np.round([slope(row[t],t),p,a,b,e,e/np.std(row[t])],4))
  print('180',label,np.round([slope(row[t:t+181],np.arange(181)) for t in range(540,T-179,180)],2))
  print('720',label,np.round([slope(row[t:t+721],np.arange(721)) for t in range(540,T-719,720)],2))
  if j<3:
   f=z[j]
   A=f['A'].reshape(T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
   Y=f['Y'].reshape(T+1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
   impact=np.sum((A.conj()*Y).real,1)/f['power']
   for name,y in [('power',f['power']),('d_power',impact),('scalar',f['A'].mean(1)),('d_scalar',f['Y'].mean(1))]:
    t=np.arange(540,T-40)
    y=savgol_filter(y,81,2)[t]
    p,b,a,e=fit(y,t)
    print(name,label,*np.round([p,a*1e6,b*1e6,e/np.std(y)],4))
 return R
if __name__=='__main__':
 out={}
 for s in ['*_2.0_0.25_4320_10000_145','*_1.0_0.125_4320_10000_145','*_2.0_0.125_4320_10000_145','fold_*_1.0_0.0625_4320_10000_145','*_1.0_0.125_4320_540_145','fold_*_2.0_0.125_8640_10000_145']:
  if not all(Path(s.replace('*',i)+'.npz').exists() for i in tags):continue
  out[s]=analyze(s)
 if len(out)>1:
  ref=out['*_1.0_0.125_4320_10000_145']
  for s,q in out.items():
   print(s,'vs primary RMS W,M,P,M−W,P−W',np.round(np.mean((ref-q[:,:4321])[:,540:]**2,1)**.5,2))
