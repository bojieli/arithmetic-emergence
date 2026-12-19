from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
c=.712768189823743
src=Path('../../round902/roundtrip')
z=np.load(src/'pilot1.0_0.125.npz')
def measured(d,j=1):
 def age(q,k):
  def phase(f):return np.loadtxt(f).reshape(1081,2,3,10)[:,0,j,6]
  a=phase(src/f'uniform_{k}{d}_.04_1080_2.txt')
  b=phase(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt')
  return CubicSpline(b,np.arange(1081),extrapolate=False)(a[:1073])
 return (age('m','mw')-age('l','ww'))*1e6
def run(d,h,dt):
 files=[Path(f'scalar{i}_{d}_{h}_{dt}.npz') for i in [-1,0,1,2,3,4]]
 if not all(f.exists() for f in files[:4]):return
 x=[np.load(f)['x'][:,:,:1073] for f in files[:4]]
 u=np.arange(1073)
 r=z['R'][:,list(z['D']).index(d),:,:1073]
 one,full=(r[1]-r[0])*1e6
 p=np.load(f'../../round911/transfer/forecast_mixed_{d}_1.0_0.125.npz')['x']
 dip=(p[0,0,:1073]-p[1,0,:1073])*1e6
 e=full-measured(d)-dip
 gap=lambda a:(a[1,0]-a[0,0])*1e6
 direct,mono,ret,galk=[gap(a) for a in x]
 if all(f.exists() for f in files[4:]):
  one=gap(np.load(files[4])['x'][:,:,:1073]);dip=-gap(np.load(files[5])['x'][:,:,:1073])
 elif h!=1:return
 field=lambda q,i:cumulative_trapezoid(q[0,i]-q[1,i],initial=0)*1e6
 y=np.stack([e,one-direct,direct-mono,mono-ret-dip,ret-galk,e-(one-ret-dip),e-(one-galk-dip),field(x[2],5)-dip,field(x[3],4)-field(x[2],4),field(x[3],5)-field(x[2],5),full-(r[1,0]-r[0,0])*1e6,measured(d,0)-measured(d,2)],1)
 g=CubicSpline(u,y)
 for label,v in [('late',np.arange(900,1073)),('middle',np.arange(720,901)),('post',np.arange(40,161)+2*d/c),('early',np.arange(-160,-39)+2*d/c),('trim',np.arange(900,1051))]:
  a=g(v)
  rates=np.polyfit(v,a,1)[0]
  rms=np.mean((a-a[0])**2,axis=0)**.5
  print(d,h,dt,label,*np.round(rates,5),'rms',*np.round(rms[[0,5,6]],2))
if __name__=='__main__':
 print('D h dt window R902_after_dipole direct_correction monopole dipole_correction Galerkin_correction remaining_tangent remaining_Galerkin dipole_field_vs_linear_clock feedback_field_monopole feedback_field_dipole charged_reference aperture28minus42 anchored_RMS_orig_tan_Gal')
 for d in [200,240,300]:
  for h,dt in [(1.,.125),(2.,.125),(2.,.0625)]:run(d,h,dt)
