import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.signal import savgol_filter
R=Path('../../round1103/moving/compact')
def load(tag):
 p=Path('compact') if tag in ['amp2','iso2','ax2','iso3','ax3'] else R
 if not (p/(tag+'.npz')).exists():return
 x=np.load(p/(tag+'.npz'));c=np.load(p/(tag+'-centroid.npz'))
 T,h,dt,v,b=x['params']
 G=1/np.sqrt(1-v*v)
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 A=.009208151015845567
 J0=A*A*np.exp(-1/49)
 W=70
 if tag in ['amp2','tmatch']:A/=np.sqrt(G)
 r=W/G**(1/3) if tag.startswith('iso') else W
 z=W/G if tag.startswith('ax') else r
 scale=A*A*np.pi**1.5*r*r*z
 energy=scale*((2*m**2*G**2+1/r**2+(1+v*v)/(2*z*z))/4+A**2*(1-np.cos(4*np.pi/5))/256/2**1.5)
 assert abs(x['total']/energy-1)<25e-6
 q=x['nominal'][:,0]+1j*x['nominal'][:,1]
 K=x['nominal'][:,2]+1j*x['nominal'][:,3]
 J=-4*np.imag(q.conj()*K)/m/J0
 np.testing.assert_allclose(q[0],A/2*np.exp(-50/r/r),atol=1e-14,rtol=0)
 assert x['edge'].sum()==0 and x['params'][4]==1
 phase=-np.unwrap(np.angle(q));phase-=phase[0]
 assert min(np.diff(phase))>0
 vel=savgol_filter(c['center'],501,2,deriv=1)
 f=np.sqrt(1-vel**2)
 tau=np.r_[0,np.cumsum(.5*(f[1:]+f[:-1]))]
 return dict(E0=float(x['total']),E=np.median(x['energies'][60:,1])/x['total'],phase=phase,cphase=c['phase'],tau=tau,v=v,spin=sum(J[6000::100]>.1),minamp=abs(q[2000:]).min()/abs(q[0]))
def line(x,a,b):
 return np.polyfit(np.arange(a,b+1),x[a:b+1],1)[0]
def run(p,s):
 a=load(p);b=load(s)
 if not a or not b:return
 v=b['v'];G=1/np.sqrt(1-v*v)
 t=np.arange(8001);u=t/G
 def rate(w,z,i=2000,j=8000):
  return 1e6*(line(w,i,j)/line(z,i,j)-1)
 errors=[rate(b['phase'],a['phase']/G,i,j) for i,j in [(2000,8000),(2000,5000),(5000,8000)]]
 ag=rate(b['phase'],np.interp(u,t,a['phase']))
 cent=rate(b['cphase'],np.interp(b['tau'],a['tau'],a['cphase']))
 inv=PchipInterpolator(a['phase'],t,extrapolate=False)(b['phase'])
 assert np.isfinite(inv).all()
 delta=int(np.ceil(1000*G))
 worst=0
 for i in range(2000,len(t)-delta):
  j=slice(i+delta,None)
  worst=max(worst,np.max(abs(1e6*((inv[j]-inv[i])/(u[j]-u[i])-1))))
 spin=min(a['spin'],b['spin'])
 usable=min(a['minamp'],b['minamp'])>=.05
 e0ppm=1e6*(b['E0']/a['E0']/G-1)
 print(p,s,'E0, ppm, E100, spin, min amp',b['E0'],e0ppm,b['E'],spin,b['minamp'])
 print('ppm full, early, late, age, centroid age, worst inverse (>=1000)',*errors,ag,cent,worst)
 print('pass E0,E100,spin,timing,intervals',abs(e0ppm)<100,b['E']>.5,spin>=20,usable and abs(errors[0])<=500,worst<=500)
 return errors[0]
for p,other in [('symr',['symm','amp2','iso2','ax2']),('tr',['tm','tmatch','iso3','ax3'])]:
 results=[run(p,q) for q in other]
 if None not in results:
  orig,amp,iso,ax=results
  print('spread',np.ptp(results[1:]),'iso vs axial',iso-ax,'amp vs axial',amp-ax,'all improved',max(abs(np.array(results[1:])))<abs(orig),'axial closest',abs(ax)<min(abs(iso),abs(amp)))
