from run import *
import numpy as np,csv
from scipy.interpolate import CubicSpline,PchipInterpolator
t=np.arange(481)/8;tau=t/np.sqrt(1.25)
i,j=np.where(tau[None,:]-tau[:,None]>=20)
def peak(z):
 rates=1e6*(z[j]-z[i])/(tau[j]-tau[i])
 return rates[np.argmax(abs(rates))]
def phase(z):
 p=-np.unwrap(np.angle(z));return p-p[0]
def load(k,h,m,e):return np.loadtxt(label(k,h,m,e))
def ph(a):return phase(a[:,1]+1j*a[:,2])
def meas(k,h,e):
 r=ph(load(k,h,0,e));z=ph(load(k,h,1,e))
 return z-CubicSpline(t,r)(tau),CubicSpline(r,t)(z)-tau
def ref(k,m,e,d):
 s=np.loadtxt(f'data/lin_{k}_{m}_{e}_{d}.dat')
 z=s[:,1]+1j*s[:,2];w=s[:,3]+1j*s[:,4]
 return phase(z),-np.imag(w/z)
def tangent(k,e,d):
 r,b=ref(k,0,e,d);z,c=ref(k,1,e,d)
 f=c-CubicSpline(t,b)(tau)
 y=f/CubicSpline(t,r)(tau,1)
 return f,y,z-CubicSpline(t,r)(tau)
for k in [1,2]:
 for e in [0,1]:
  f,g,err=tangent(k,e,'.125')
  f0,g0,_=tangent(k,e,'.25')
  print(k,e,'continuum phase mismatch',max(abs(err)),'phase h2 coef',max(abs(f)),'age h2 per ppm',peak(g),'launch refinement sensitivity',peak(g-g0))
 for h in [.125,.0625,.03125]:
  a,b=meas(k,h,1)
  u,v=meas(k,h,0)
  F,H,_=tangent(k,1,'.125')
  R,G,_=tangent(k,0,'.125')
  for tag,dp,y,f,g in [('total',a,b,F,H),('edge',a-u,b-v,F-R,H-G)]:
   print(tag,k,h,'phase measured predicted and peak deviation',max(abs(dp)),max(abs(h*h*f)),max(abs(dp-h*h*f)),
    'age measured predicted and peak deviation',peak(y),peak(h*h*g),peak(y-h*h*g))
for j0 in range(1,6):
 h=2.**(-j0)
 for m in [0,1]:
  a=np.load(f'../../round1202/edgeclock/data/h{j0}_A1_{m}_1_8.npz')['q']
  b=load(1,h,2*m,1)[::2]
  np.testing.assert_array_equal(a[:,0],b[:,0])
  print('R1202 trajectory',h,m,'max phase difference',max(abs(ph(a)-ph(b))),'E0 ratio',a[0,5]/b[0,3])
rows=list(csv.DictReader(open('fields.csv')))
for fld in ('amp','retention','energyDrift','Y','step'):
 print(fld,min(float(r[fld]) for r in rows),max(float(r[fld]) for r in rows))
