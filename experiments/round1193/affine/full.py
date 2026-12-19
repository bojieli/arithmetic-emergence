import sys
sys.path.insert(0,'../../round1188/front')
from bands import *
from scipy.special import jv
from scipy.sparse import diags,eye,bmat
N=8192;x=np.arange(-N//2,N//2)
mu=mus[-1];a=mu/4;r=.1
k0,vmax=peak(r,a,1)
k=2*np.pi*np.fft.fftfreq(N)
g=np.exp(1j*k)-1
d=abs(g)
w=freq(abs(k),r,a,1)
amp=np.exp(-.5*10**2*(abs(k)-k0)**2)
amp[N//2]=0
ratio=np.sqrt(a)*r*g/(w*w-r*r+1e-30)
u0=np.clip((abs(k)-.04)/.10,0,1)
amp*=u0**3*(10+u0*(-15+6*u0))
spec=np.array([amp,amp*ratio])/np.sqrt(1+abs(ratio)**2)
def spatial(z):return np.fft.fftshift(np.fft.ifft(z,axis=1).real,axes=1)
u,y=spatial(spec)
v,p=spatial(-1j*np.sign(k)*w*spec)
G=diags([-np.ones(N),np.ones(N-1),[1]],[0,1,1-N],shape=(N,N))
def generator(h):
 L=bmat([[c*G,None],[np.sqrt(a)*G,r*eye(N)],[diags(h*(1+.5*h*x)*np.sqrt(mu)),None]],format='csr')
 A=bmat([[None,-L.T],[L,None]],format='csr')
 b=np.r_[v,p,L@np.r_[u,y]]
 return A,b
# Jacobi-Anger expansion of exp(tA), real form with i^j absorbed.
def advance(A,b,t):
 bound=float(np.max(np.asarray(abs(A).sum(axis=1)))) # skew, both induced norms coincide
 t*=bound
 H=2*A/bound
 n=int(np.ceil(t+20*t**(1/3)+32))
 J=jv(np.arange(n+1),t)
 u=b;v=H@b*.5
 val=J[0]*u+2*J[1]*v
 for j in range(2,n+1):
  u,v=v,H@v+u
  val+=2*J[j]*v
  if j==int(t+12*t**(1/3)+16):early=val.copy()
 return val,np.linalg.norm(val-early)/np.linalg.norm(b)
for n in [64,128,256,512,1024]:
 h=1/n;t=2*n
 A,b=generator(h)
 z,err=advance(A,b,t)
 s=spec*np.exp(-1j*t*np.sign(k)*w)
 u0,y0=spatial(s)
 v0,p0=spatial(-1j*np.sign(k)*w*s)
 target=np.r_[v0,p0,c*(G@u0),np.sqrt(a)*(G@u0)+r*y0,h*(1+.5*h*x)*np.sqrt(mu)*u0]
 norm=np.linalg.norm(b)
 diff=np.linalg.norm(z-target)/norm
 e=(z.reshape(5,N)**2).sum(axis=0)/norm**2
 print(n,'difference',diff,'difference/h',diff*n,'beyond',e[x*h>c*2+.04].sum(),'speed',e@x/t,'tail',e[abs(x)>3800].sum(),'drift',abs(e.sum()-1),'tight',err,flush=True)
 assert abs(e.sum()-1)<1e-9 and err<1e-10
