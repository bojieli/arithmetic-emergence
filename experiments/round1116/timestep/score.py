from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round1109/isolation')
from receiver import t,s,tau,wave,windows,inverse,m,fit,comparison
base=Path('../../round1109/isolation/compact')
def effect(dt,h=1,v=.2):
 g=1/np.sqrt(1-v**2);k=g*v*m
 x=np.sin(k*h/2)**2;D=4*x*(1+x/3)/h**2
 om=lambda x:np.sqrt(x) if dt==0 else 2/dt*np.arcsin(dt*np.sqrt(x)/2)
 return 1e6*(g*(om(m*m+D)-v*k)/om(m*m)-1)
def measure(tag,pair):
 a,b=pair
 slope=1e6*(fit(b)/fit(a)/s-1)
 age=inverse(a,b)
 end=1e6*((age[-1]-age[2000])/(tau[-1]-tau[2000])-1)
 w=windows(age)
 print(tag,'slope ppm',slope,'whole inverse ppm',end,'age slope ppm',1e6*(fit(b)/fit(np.interp(tau,t,a))-1),'worst 1k, 3k',w,windows(age,3000))
 return age,slope,w
def read(path):
 return np.array([wave(path/q)['phase'] for q in ('fullrest','axial')])
def compare(a,b):
 for name,diff in [('signed moving phase',b[1]-a[1]),('signed rest phase',b[0]-a[0]),('age-aligned phase',(b[1]-a[1])-np.interp(tau,t,b[0]-a[0]))]:
  delta=diff[2000:]-diff[2000]
  print(name,'increment rms max abs end',np.mean(delta*delta)**.5,max(abs(delta)),delta[-1])
def evaluate():
 for dt in [.1,.05,0.]:
  print('mass',m,'dt',dt,'free carrier ppm',effect(dt),'leading time approximation',1e6*m*m*dt*dt*(1/s**4-1)/24)
 c=read(base);p,sc,wc=measure('coarse',c)
 if not Path('compact/axial.npz').exists():return
 a=Path('compact')
 for q in ['fullrest','axial']:
  x=wave(base/q);y=wave(a/q)
  assert x['params'][2]==.1 and y['params'][2]==.05
  np.testing.assert_allclose(x['nominal'][0],y['nominal'][0],rtol=0,atol=1e-14)
  print(q,'maximum changes E100, chirality relative to initial',max(abs(x['energies'][:,1]-y['energies'][:,1])),max(abs(x['J']-y['J'])))
 comparison(a/'fullrest',a/'axial')
 f=read(a);z,sf,wf=measure('fine',f)
 compare(c,f)
 d=windows(tau+(z-p))
 print('interval wise changes',d,'passed',d[0]<30,'max fine passed',wf[0]<30)
 print('observed slope change',sf-sc,'stencil prediction',effect(.05)-effect(.1),'pass',-8<=sf-sc<=-2)
 print('shifts at coarse and fine worst')
 for _,i,j,*_ in [wc,wf]:
  print(i,j,*[1e6*((a[j]-a[i])/(tau[j]-tau[i])-1) for a in [p,z]])
 y0,s0,w0=measure('extrapolated phases',(4*f-c)/3)
 direct=(4*z-p)/3
 print('extrapolate inverse',windows(direct),'max two extrapolation discrepancy',windows(tau+direct-y0)[:4])
 print('simple scalar extrapolation slope',(4*sf-sc)/3,'worst magnitude',(4*wf[0]-wc[0])/3)
if __name__=='__main__':evaluate()
