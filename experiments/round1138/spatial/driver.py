import numpy as np,sys
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize_scalar
from scipy.ndimage import map_coordinates
from pathlib import Path
sys.path.insert(0,'../../round1108/path')
from scan import scan
s=np.sqrt(.91);v=.3
t=np.arange(8001);i=2174;j=3256
l=np.arange(2000,7901);Z=np.arange(-64,65)
def interp(a,offset):
 return map_coordinates(a,np.array([np.arange(len(a)),64+offset]),order=3)
def phase(q):
 w=-np.unwrap(np.angle(q));return w-w[0]
def symmetry(h):
 # Minimize squared odd part on the mirror's central ±20 radius.
 f=h/np.max(h)
 def fun(d):
  z=np.arange(1,21)
  return np.mean((np.interp(d+z,Z,f)-np.interp(d-z,Z,f))**2)
 return minimize_scalar(fun,bounds=(-10,10),method='bounded').x
def compare(prefix):
 R,B=(np.load('slices/'+prefix+tag+'.npz') for tag in ['rest','axial'])
 expected=Path('../../round1128/width/compact') if prefix=='coarse' else Path('compact')
 r,b=R['out'],B['out']
 ids=np.array([i,j])-2000
 print(prefix)
 print('interpolation max vector shift at endpoints')
 for d,tag in [(R,'rest'),(B,'axial')]:
  m=np.load(expected/(tag+'-modes.npz'))['nominal']
  np.testing.assert_allclose(d['paths'][2],m[:,5]+1j*m[:,6],atol=1e-11)
  np.testing.assert_allclose(d['centroid'],np.load(expected/(tag+'-centroid.npz'))['center'],atol=1e-9)
  print(tag,np.max(abs(d['check']-d['out'][ids]))/np.max(abs(d['check'])))
 p,q=(phase(d['paths'][2]) for d in [R,B])
 ref=PchipInterpolator(t,p);inv=PchipInterpolator(p,t)
 true=t*s;pred=inv(q);error=pred-true
 print('endpoint true times, age errors, phase errors, contribution ppm')
 print(true[[i,j]],error[[i,j]],(q-ref(true))[[i,j]],np.array([-error[i],error[j]])/(true[j]-true[i])*1e6)
 print('endpoint nominal rates and closest actual phases')
 print(np.gradient(p)[np.rint(true[[i,j]]).astype(int)],np.gradient(q)[[i,j]]/s)
 print('late exclusion',scan(pred[500:],true[500:],1000),scan(pred[1000:],true[1000:],1000))
 print('constant interval length',*[1e6*(error[u+j-i]-error[u])/(s*(j-i)) for u in range(i-60,i+61,10)])
 print('fixed offsets and centroid using actual polygonal path')
 for k,name in enumerate(['-4','-2','0','2','4','centroid']):
  x=phase(B['paths'][k])
  if k==5:
   y=phase(R['paths'][k])
   def age(d):
    dz=np.diff(d['centroid']);assert max(abs(dz))<1
    return np.r_[0,np.cumsum(np.sqrt(1-dz*dz))]
   A=PchipInterpolator(y,age(R))(x);T=age(B)
  else:A=inv(x);T=true
  report=scan(A,T,1000)
  print(name,'same interval, worst, i, j, bad, whole',1e6*((A[j]-A[i])/(T[j]-T[i])-1),report['worst'],report['i'],report['j'],report['bad'],1e6*((A[-1]-A[2000])/(T[-1]-T[2000])-1))
 print('local contrast and symmetry')
 for n in ids:
  print('at',l[n],'amp rest moving',abs(r[n,64]),abs(b[n,64]),'peak rest moving',Z[np.argmax(abs(r[n]))],Z[np.argmax(abs(b[n]))],'symmetry',symmetry(abs(b[n])**2))
 print('displacement methods: shift; predicted phase; observed phase; phase after recentering; ppm associated with shift; ppm recentered')
 u=q[l];tau=s*l
 predicted=ref(tau)
 delta=u-predicted
 h=abs(b)**2
 data={}
 for a in [20,40,64,'sym']:
  if a=='sym':D=np.array([symmetry(x) for x in h])
  else:
   take=abs(Z)<=a
   D=(h[:,take]@Z[take])/h[:,take].sum(axis=1)
  d=-np.angle(interp(r,-D)*r[:,64].conj())
  correct=-np.angle(interp(b,D)*b[:,64].conj())
  ppm=lambda x:1e6*(np.diff((inv(x)-tau)[ids])/np.diff(tau[ids]))[0]
  print(a,D[ids],d[ids],delta[ids],(delta+correct)[ids],ppm(predicted+d),ppm(u+correct),'RMS',np.std(delta),np.std(delta-d),np.std(delta+correct))
  data.update({str(a)+key:val for key,val in zip(['D','pred','correct'],[D,d,correct])})
  if a==40:
   local=[]
   for n in ids:
    ex=np.arange(-12,13)
    f=np.abs(b[n,64+ex])
    shifted=map_coordinates(r[n],np.array([64+ex-D[n]]),order=3)
    print('  ±12 spatial profile rms error rel.',np.linalg.norm(b[n,64+ex]-r[n,64+ex])/np.linalg.norm(f),np.linalg.norm(b[n,64+ex]-shifted)/np.linalg.norm(f))
 np.savez_compressed(prefix+'-driver.npz',l=l,delta=delta,**data)
if __name__=='__main__':
 for mode in sys.argv[1:]:compare(mode)
