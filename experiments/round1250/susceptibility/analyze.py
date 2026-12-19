from score import *
from scipy.interpolate import PchipInterpolator
def load(h,kind,b):
 return np.genfromtxt(f'../../round1251/stationary/data/{h}_4_{kind}_{b}.csv',delimiter=',',names=True)
def ph(a,k,m,method):
 z=a[k+'r']-1j*a[k+'i']
 if method=='positive':z+=1j*(a['d'+k+'r']-1j*a['d'+k+'i'])/m
 return -np.unwrap(np.angle(z/z[0]))
rows=[]
for kind in ('reduced','native'):
 for h in (.25,.5):
  r,p,n=[load(h,kind,b) for b in [0,.02,-.02]]
  t=p['t']
  g=np.load(f'g_{h}_4_768.npz')['y']
  for method,j in [('positive',3),('raw',2)]:
   for k,m,l in [('a',.4156269377774534,j),('b',.3594356706798569,j+4)]:
    age=PchipInterpolator(ph(r,k,m,method),r['t'])
    plus=age(ph(p,k,m,method))-t-.02*shift(t)
    minus=age(ph(n,k,m,method))-t+.02*shift(t)
    odd=(plus-minus)/2;even=(plus+minus)/2
    pred=.02*(g[:,l]-shift(t))
    def maxrate(y):return 1e6*max(abs(y[64:]-y[:-64]))/32
    rows.append(dict(kind=kind,h=h,method=method,k=k,peakPred=maxrate(pred),peakOdd=maxrate(odd),maxMismatch=maxrate(odd-pred),maxEven=maxrate(even),pred=pred[-1],odd=odd[-1],even=even[-1],maxage=max(abs(odd-pred)),rms=np.sqrt(np.mean((odd-pred)**2))))
save('validation',rows)
rows=[]
for p in Path('.').glob('g_*_4096.npz'):
 h=p.stem.split('_')[1]
 g=np.load(p)['y']
 t=g[:,0]
 for j in [3,7]:
  e=.02*(g[:,j]-shift(t))
  z=e[1024:]-np.mean(e[1024:])
  a=abs(np.fft.rfft(np.hanning(len(z))*z,n=262144))
  freq=np.argmax(a[2:])+2
  for l,r in [(480,768),(768,1088),(1088,1408),(1408,1728),(1728,2048),(2048,3072),(3072,4096),(1024,4096),(480,4096)]:
   mask=(t>=l)&(t<=r);y=e[mask]
   rows.append(dict(h=h,j=j,l=l,r=r,freq=2*np.pi*freq/(262144*.5),period=262144*.5/freq,first=y[0],last=y[-1],lo=min(y),hi=max(y),mean=y.mean(),std=y.std(),slope=1e6*np.polyfit(t[mask],y,1)[0],average=1e6*(y[-1]-y[0])/(r-l),peak=1e6*max(abs(y[64:]-y[:-64]))/32,charge=max(abs(g[:,j+2]*.02))))
save('late',rows)
