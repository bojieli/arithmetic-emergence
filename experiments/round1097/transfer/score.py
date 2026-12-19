from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
def design(t,f):
 t=t-40000
 return np.c_[np.ones(len(t)),t/1e5,np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)]
def fit(t,x,f=None):
 def loss(f):
    A=design(t,f)
    c=np.linalg.lstsq(A,x,rcond=None)[0]
    r=x-A@c
    return np.mean(r**2),c
 if f is None:
    frequencies=np.arange(1,601)/1e6
    best=frequencies[np.argmin([loss(y)[0] for y in frequencies])]
    f=minimize_scalar(lambda y:loss(y)[0],bounds=(best-.999e-6,best+.999e-6),method='bounded',options={'xatol':1e-14}).x
 e,c=loss(f)
 return f,1-e/np.var(x),c
from scipy.signal import find_peaks
from scipy.special import eval_genlaguerre
mu=.172745751406263
Q=11.35/(4*np.pi)
L=np.sqrt(4.5**2+mu*Q**2)-.5
threshold=10*np.arcsin(.1*np.sqrt(mu))
r=40*np.arange(1,7)
target=np.array([.4145799224,.4149359404])
T=17648.506
def shape(j):
 n=L+1+j; y=2*r*mu*Q/n
 x=y**(L+1)*np.exp(-y/2)*eval_genlaguerre(j,2*L+1,y)
 return x/x[2]
def spectral(x):
 t=2*np.arange(len(x))
 w=np.hanning(len(t));Y=x*(w/w.sum())[:,None]
 nfft=524288
 power=(abs(np.fft.rfft(Y[:,2:4],n=nfft,axis=0))**2).sum(1)
 om=np.fft.rfftfreq(nfft,2)*2*np.pi
 peaks=find_peaks(power)[0]
 order=peaks[np.argsort(power[peaks])[::-1]]
 def vec(o):return np.exp(-1j*o*(t-t.mean()))@Y
 def amp(o):return np.linalg.norm(vec(o)[2:4])
 def refine(o):return minimize_scalar(lambda y:-amp(y),bounds=(max(0,o-.00001),o+.00001),method='bounded',options={'xatol':1e-12}).x
 f=np.array([refine(om[i]) for i in order[:5]])
 print('five strongest peaks',f,'amplitudes',np.array([amp(i) for i in f]))
 pair=np.sort(f[:2])
 beat=2*np.pi/(pair[1]-pair[0])
 ratio=amp(pair[1])/amp(pair[0])
 cos=[]
 radial=[]
 for j,o in enumerate(pair):
  z=vec(o); z/=z[2]
  q=shape(j); c=abs(z@q)/(np.linalg.norm(z)*np.linalg.norm(q))
  print('radial',j,z,'cosine',c)
  radial.append(z.real);cos.append(c)
 lo,hi=radial
 criteria={'frequencies':np.all(abs(pair-target)<.00012) and max(pair)<threshold,
           'beat':abs(beat/T-1)<.06,'amplitude':min(ratio,1/ratio)>=.10,
           'shape':min(cos)>.98,'signs':lo[3]>0 and hi[3]>0 and lo[5]>0 and hi[5]<0}
 print('beat',beat,'relative error',beat/T-1,'upper/lower amplitude',ratio,'upper sign by 200',hi[4]<0)
 print('spectral',all(criteria.values()),{key:bool(value) for key,value in criteria.items()})
 return pair
def temporal(a):
 t=a[800:-1,0]; y=(a[800:-1,5]/a[600,5])**2
 early=t<100000
 freq,r2,coeff=fit(t,y)
 def rms(x):return np.sqrt(np.mean((y[~early]-x)**2))
 def forecast(P):
  _,_,c=fit(t[early],y[early],1/P)
  return rms(design(t[~early],1/P)@c)
 results=forecast(T),forecast(9421),rms(y[early].mean())
 print('period R²',1/freq,r2,'RMS (theory,degree3,mean)',*results)
 print('temporal',abs(1/freq/T-1)<.06 and r2>=.4,'forecast',results[0]<results[2],'vs degree3',results[0]<results[1])
 print('late/early',np.median(a[2600:3000,4:7],axis=0)/np.median(a[800:1200,4:7],axis=0))
 return np.median(a[2600:3000,6])
if __name__=='__main__':
 np.set_printoptions(precision=9)
 print('target frequencies',target,'threshold',threshold)
 print('targets',shape(0),shape(1))
 d={}
 for tag in ['wide','second','original','free']:
  print(tag)
  x=np.fromfile(tag+'.wave').reshape(60001,12)
  a=np.loadtxt(tag+'.txt')
  assert a.shape==(3001,9) and np.array_equal(a[:,0],np.arange(3001)*50)
  assert np.isfinite(x).all() and np.isfinite(a).all()
  if tag=='wide':reference=a[:,:4].copy()
  if tag!='original': np.testing.assert_array_equal(a[:,:4],reference)
  spectral(x[5000:-1,:6])
  d[tag]=temporal(a)
 print('late A300',d,'free/wide',d['free']/d['wide'],'pass',d['free']/d['wide']<.05)
