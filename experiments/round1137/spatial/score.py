from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round1114/transfer')
from receiver import t,s,tau,wave,windows,inverse,m,fit,comparison
base=Path('../../round1123/timestep/compact')
def effect(dt,h=1,v=.3):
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
 return np.array([wave(path/q)['phase'] for q in ('rest','axial')])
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
 for q in ['rest','axial']:
  x=wave(base/q);y=wave(a/q)
  assert x['params'][2]==y['params'][2]==.05 and x['params'][1]==1 and y['params'][1]==.5
  np.testing.assert_allclose(x['nominal'][0],y['nominal'][0],rtol=0,atol=1e-14)
  print(q,'maximum changes E100, chirality relative to initial',max(abs(x['energies'][:,1]-y['energies'][:,1])),max(abs(x['J']-y['J'])))
 comparison(a/'rest',a/'axial')
 f=read(a);z,sf,wf=measure('fine',f)
 compare(c,f)
 d=windows(tau+(z-p))
 print('interval wise changes',d,'passed',d[0]<35,'max fine passed',wf[0]<50)
 print('observed slope change',sf-sc,'stencil prediction',effect(.05,.5)-effect(.05,1),'pass',abs(sf-sc)<5,'interval pass',d[0]<10)
 for _,i,j,*_ in [wc,wf,d]:
  print('common interval',i,j,*[1e6*((a[j]-a[i])/(tau[j]-tau[i])-1) for a in [p,z]])
 for q in ['rest','axial']:
  y=wave(a/q)
  print('retention and signed reads',q,np.median(y['energies'][60:,1])/y['total']>.5,np.sum(y['J'][6000::100]>.1)>=20)
 print('whole test',abs(1e6*((z[-1]-z[2000])/(tau[-1]-tau[2000])-1))<10)
 fc=read(Path('../../round1114/transfer/compact'))
 for k in (2,4):
  space=(2**k*f-c)/(2**k-1)
  measure('h extrapolation '+str(k),space)
  measure('h extrapolation '+str(k)+' dt extrapolation 2',space+(c-fc)/3)
 for x in ['rest','axial']:
  fine=np.load('compact/'+x+'-centroid.npz')
  coarse=np.load(base/(x+'-centroid.npz'))
  for key in ['center','energy','grad']:
   print('maximum detector difference',x,key,max(abs(fine[key]-coarse[key])))
 for key in ['observed','centroid']:
  def detect(p):
   if key=='centroid':return np.load(str(p)+'-centroid.npz')['phase']
   d=wave(p)[key]
   return -np.unwrap(np.angle(d[:,0]+1j*d[:,1]))
  for path in (base,a):
   pair=np.array([detect(path/q) for q in ['rest','axial']]);measure(key+' '+str(path),pair-pair[:,:1])
if __name__=='__main__':evaluate()
