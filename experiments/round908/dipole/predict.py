import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
c=.712768189823743
t=np.arange(821)
T=np.arange(1081)
def read(q,h,dt,d):
 y=np.load(f'{q}_{h}_{dt}.npy')
 i=int(d/h)
 f=CubicSpline(h*np.arange(i-3,i+5),y[:,i-3:i+5],axis=1)
 return f(d),f(d,1)
def predict(q,h,dt,D):
 d=D/c
 W,g=read('weak',h,dt,d)
 B,G=read(q,h,dt,d)
 v=CubicSpline(t,g-G).antiderivative()
 x=v.antiderivative()
 u=np.maximum(T-d,0)
 assert max(u)<=820
 Q=-d*np.median(W[-100:])
 pos=Q*x(u)/d**2
 vel=Q*v(u)/d
 return np.array([pos,vel,pos+vel])*1e6,Q,x(t),v(t)
def slopes(y,D):
 a=cumulative_trapezoid(y,T,initial=0,axis=-1)
 f=CubicSpline(T,a,axis=-1)
 def rate(t):return np.polyfit(t,f(t).T,1)[0]
 return np.array([rate(np.arange(i,721)) for i in [480,600,660]]+[rate(2*D/c+np.arange(40,161))])
if __name__=='__main__':
 for q in ['mixed','pure']:
  for h,dt in [(2.,.125),(1.,.125),(1.,.0625)]:
   for D in [200,240,300]:
    y,Q,x,v=predict(q,h,dt,D)
    print(q,h,dt,D,'Q',round(Q,7),'rates',np.round(slopes(y,D)[:,2],5))
    if h==1 and dt==.125:
     np.savetxt(f'{q}{D}.txt',np.c_[T,y.T],header='t position velocity sum_ppm')
     print('parts',slopes(y,D)[-1])
