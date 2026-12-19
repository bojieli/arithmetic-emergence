from project import *
from scipy.special import j0
def q(r,n,K):
 x,u=roots_hermitenorm(n);y,w=roots_laguerre(n)
 m=np.sqrt((2-2*np.cos(2*K*np.pi/5))/8)
 Z=W/g if r in (1194,1185) else W
 k=m/2+x[:,None]/Z;pr=np.sqrt(2*y)[None,:]/W
 o=np.sqrt(m*m+k*k+pr*pr)
 d=g*m+(v*(k-m/2) if r in (1185,1195) else 0.)
 if r==1174:d=m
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
def approx(r,K):
 m=np.sqrt((2-2*np.cos(2*K*np.pi/5))/8)
 om=g*m;T=t[:161];Z=W/g if r in (1194,1185) else W
 eta=(v*T/Z)**2
 if r==1174:
  a,b=(1+1/g)/2,(1-1/g)/2
  return v*T*(a*a-b*b)/(a*a+b*b+2*a*b*np.exp(-eta)*np.cos(2*om*T))
 return v*T-(v/(2*om))*(1-2*eta)*np.exp(-eta)*np.sin(2*om*T)*(r not in (1185,1195))
def measure(r,K):
 tag='k1axial' if K==1 else 'k2heavy'
 f=Path(f'../../round{r}/light/readings/{tag}.npz')
 if not f.exists():f=Path(f'../../round1189/anisotropy/observed/{r}/readings/{tag}.npz')
 return np.load(f)['direct'][:161]
if __name__=='__main__':
 out=[]
 for K in [1,2]:
  runs=[1174,1182,1185,1187]
  if '--actual' in sys.argv and K==1:runs.extend(base)
  for r in runs:
   X,Y=q(r,96,K)
   D=measure(r,K)
   for name,d in [('leading',approx(r,K)),('free',X),('forward',Y),('data',D)]:
    out.append(dict(K=K,**stats(r,name,d),rms_error=np.sqrt(np.mean(np.diff(d-D)**2))))
 write('interference',out)
