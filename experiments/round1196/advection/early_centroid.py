from project import *
from scipy.special import j0
def q(r,n):
 x,u=roots_hermitenorm(n);y,w=roots_laguerre(n)
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 Z=W/g if r in (1194,1185) else W
 k=m/2+x[:,None]/Z;pr=np.sqrt(2*y)[None,:]/W
 o=np.sqrt(m*m+k*k+pr*pr)
 d=g*m+(v*(k-m/2) if r in (1185,1195) else 0.)
 c=u[:,None]*w[None,:]/np.sqrt(2*np.pi)*j0(pr*10)
 h=2/3;T=t[:161];z=h*np.arange(-360,361);center=h*np.floor(v*T/h+.5)
 e=np.exp(-1j*T[:,None,None]*o)
 zp=np.exp(1j*k*center).T
 A=(e*c*.5*(1+d/o)).sum(2)*zp
 B=(e.conj()*c*.5*(1-d/o)).sum(2)*zp
 def path(U):
  weight=abs(U@np.exp(1j*k*z))**2
  return center+(weight@z)/weight.sum(1)
 return path(A+B),path(A)
def stats(r,name,x):
 s=np.diff(x);err=s-v
 return dict(r=r,name=name,vmax=max(abs(s)),i=np.argmax(abs(s)),vmin=min(s),rms=np.sqrt(np.mean(err**2)),end=x[-1]-160*v)
if __name__=='__main__':
 out=[]
 for r in (1182,1185,1194,1195):
  a,b=q(r,64);aa,bb=q(r,96)
  assert max(abs(a-aa))<1e-7 and max(abs(b-bb))<1e-7
  out.extend([stats(r,'free',a),stats(r,'forward',b)])
  if r in base and '--actual' not in sys.argv:continue
  x=np.load(f'../../round{r}/light/readings/k1axial.npz')['direct'][:161]
  print(r,'max step residual',max(abs(np.diff(a-x))),'rms',np.sqrt(np.mean(np.diff(a-x)**2)))
  out.append(stats(r,'observed',x))
 write('centroid' if '--actual' in sys.argv else 'centroid-forecast',out)
