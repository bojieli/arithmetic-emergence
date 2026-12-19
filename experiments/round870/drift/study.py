from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
root=Path('../../round858/memory')
periods=dict(weak=1734.,mixed=704.,pure=726.)
T=8640;t=np.arange(T+1)
def load(tag,dt):
 q=np.load(root/f'fold_{tag}_2.0_{dt}_8640_10000_145.npz')
 x=q['A'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 y=q['Y'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 ref=x[0]/np.linalg.norm(x[0])
 r=q['power'];dr=np.sum((x.conj()*y).real,1)/r
 ph=q['phase'];dph=q['R']*1e-6/CubicSpline(ph,t)(ph,1)
 return (x@ref.conj(),r,ph),(y@ref.conj(),dr,dph)
def slope(t,y):
 x=t-t.mean()
 return (x@y)/(x@x)
def spec(t,z,y,om,width,returnmore=False):
 w=np.hanning(len(t))
 u=t-t.mean()
 def inner(o):return np.exp(-1j*u*o)*w
 def power(q):return -abs(inner(om+q*width)@z)**2
 v=minimize_scalar(power,bounds=(-1.,1.),method='bounded',options={'xatol':1e-11})
 o=om+v.x*width
 a=inner(o);d=-1j*u
 p,p1,p2,r,r1=a@z,(a*d)@z,(a*d**2)@z,a@y,(a*d)@y
 g=(p2*p.conj()).real+abs(p1)**2
 shift=-(r1*p.conj()+p1*r.conj()).real/g
 if returnmore:return o,shift,abs(p)/w.sum(),v.x
 return o,shift
def spectral(ref,var,p,lo=540,hi=8640):
 I=slice(lo,hi+1)
 tt=t[I];z,r,ph=[x[I] for x in ref];y,b,d=[x[I] for x in var]
 w=slope(tt,ph);f=2*np.pi/p
 o,dw=spec(tt,z,y,w,f*.3)
 ob,db=spec(tt,r-r.mean(),b-b.mean(),f,f*.2)
 side=[]
 for k in (-1,1):
  s,e,v,x=spec(tt,z,y,o+k*ob,ob*.25,True)
  side.append([k,s,e/o*1e6,v,x])
 u=1e6/o
 return np.array([o,2*np.pi/ob,dw*u,db/ob*1e6,slope(tt,d)*u,db*u]),np.array(side)
if __name__=='__main__':
 for dt in [.125,.0625]:
  for tag,p in periods.items():
   ref,var=load(tag,dt)
   z,r,ph=ref
   print(tag,dt,'f carrier periodB dCppm dBppm dPhppm dBscaled')
   for l,h in [(540,8640),(540,4320),(4320,8640),(1000,8100)]:
    out,s=spectral(ref,var,p,l,h)
    print(l,h,*np.round(out,6))
    if l==540 and h==8640:print('side k omega dppm rel, amplitude, fraction width',s.tolist())
