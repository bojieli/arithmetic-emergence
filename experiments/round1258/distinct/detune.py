from score import *
from scipy.signal import periodogram
def odd(h,lag):
 x=residual(h,lag,1,'positive')[2]
 y=residual(h,lag,-1,'positive')[2]
 return (x-y)/2
def period(x):
 f,p=periodogram(x,fs=2,window='hann',detrend='linear',nfft=2**18)
 peak=((p[1:-1]>p[:-2])&(p[1:-1]>p[2:])).nonzero()[0]+1
 idx=peak[np.argsort(p[peak])[::-1]]
 return 1/f[idx[:3]],np.sqrt(p[idx[:3]]/p[idx[0]])
def analyze():
 rows=[]
 for profile in ['norm','source','original']:
  if profile!='original':
   raw.cache_clear()
   run.mode=profile
   for h in [.25,.5]:
    x=odd(h,0)
    for lag in [360,720]:
     y=odd(h,lag)
     z=.5*(x+np.pad(x[:,:-2*lag],((0,0),(lag*2,0))))
     for i in range(3):
      t,q=period(x[i,1200:]);e=(z-y)[i,2400:]
      X=x[i,2400:];Y=y[i,2400:];Z=z[i,2400:]
      rms=lambda a:np.sqrt(np.mean(a*a))
      rows.append(dict(profile=profile,h=h,lag=lag,mode=i,period=t[0],next=t[1],relative_amp=q[1],expected_one=abs(np.cos(np.pi*lag/t[0])),observed=rms(Y)/rms(X),linear=rms(Z)/rms(X),err=rms(e),peak32=max(abs(e[64:]-e[:-64]))*1e6/32,correlation=np.corrcoef(Y,Z)[0,1]))
 save('detune',rows)
if __name__=='__main__':analyze()
