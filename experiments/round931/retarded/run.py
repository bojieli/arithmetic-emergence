import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from pathlib import Path
c=.712768189823743
t=np.arange(1081)
def load(name,d):
 a=np.load(f'../../round908/dipole/{name}_1.0_0.125.npy')
 j=int(d)
 p=CubicSpline(np.arange(j-6,j+8),a[:,j-6:j+8],axis=1)
 b=p(d);v=CubicSpline(t[:821],-p(d,1)).antiderivative()
 return -d*np.median(b[-100:]),v.antiderivative(),v
def calc(D):
 d=D/c
 Q,X,V=load('weak',d)
 rates=[]
 for tag,name in [('ww','weak'),('mw','mixed')]:
  z=np.loadtxt(f'../../round902/roundtrip/uniform_{tag}{D}_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,3]/c
  _,a,b=load(name,d)
  u=np.maximum(0,t-d)
  L=-Q*(a(u)/d**2+b(u)/d)
  def exact(pos,delay):
   tau=np.maximum(0,t-d+pos)
   if delay:
    for _ in range(5):tau=np.maximum(0,t-d+pos-a(tau))
   assert max(tau)<820
   v=b(tau)
   return Q*(np.sqrt(1-v*v)/((d-pos+a(tau))*(1+v))-1/(d-pos))
  rates.append(np.stack([L,exact(0,False),exact(0,True),exact(z,True)]))
 return cumulative_trapezoid(1e6*(rates[1]-rates[0]),t,initial=0,axis=-1)
if __name__=='__main__':
 import os,sys
 folder=Path.cwd()
 os.chdir('../../round902/roundtrip')
 sys.path.insert(0,os.getcwd())
 import score
 obs={d:score.residual(d) for d in [200,240,300]}
 os.chdir(folder)
 for D in obs:
  g=CubicSpline(t,calc(D).T)
  for u in [2*D/c+np.arange(40,161),np.arange(720,901),np.arange(900,1073)]:
   y=np.polyfit(u,np.c_[obs[D](u)[:,1],g(u)],1)[0]
   print(D,round(u[0]),'excess linear exact delayed both',np.round(y,4),'remaining',np.round(y[0]-y[1:],4))
