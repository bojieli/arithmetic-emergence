from study import *
def rms(x):return (np.mean(x*x))**.5
from scipy.signal import fftconvolve
def smooth(z,w):
 x=np.arange(-int(w*4),int(w*4)+1)
 a=np.exp(-.5*(x/w)**2)
 return fftconvolve(z,a,'same')/fftconvolve(np.ones(len(z)),a,'same').real
def calc(tag,ref,var,p,filt=.3,sim=False):
 z,r,ph=ref;y,b,d=var
 f=2*np.pi/p
 I=(t>=720)&(t<=T-360)
 omega=slope(t[I],ph[I])
 u=np.exp(-1j*t*f)
 def env(v):
  return smooth((v-v[I].mean())*u,filt*p)
 H=env(r)
 theta=f*t+np.unwrap(np.angle(H))
 gain=H*np.exp(1j*t*f)
 a=(env(b)/H).real
 dtheta=(env(b)/H).imag
 eta=dtheta/np.gradient(theta)
 # isolated phase harmonic corresponding to the independently measured breathing
 C=env(ph-omega*t)
 lag=2*np.real(1j*dtheta*C/u)
 amp=2*np.real(a*C/u)
 # smooth both at 30 time units only to suppress rapid phase beats near .79
 meas=smooth(d,30)
 shift=smooth(lag,30)
 dy=smooth(d-lag,30)
 corr=smooth(d-lag-amp,30)
 v=1e6/omega
 sl=lambda q:slope(t[I],q[I])*v
 val=lambda q:rms(q[I]-np.polyval(np.polyfit(t[I],q[I],1),t[I]))*v
 # equal envelope phase crossing at each offset, remove endpoint changes of residual phase
 vals=[];naive=[];cross=[]
 for k in np.arange(16)*2*np.pi/16:
  ids=np.where((theta[:-1]-k)//(2*np.pi)<(theta[1:]-k)//(2*np.pi))[0]
  ids=ids[I[ids]]
  ts=np.interp(np.sort((theta[ids]-k)//(2*np.pi)+1)*2*np.pi+k,theta[I],t[I])
  if len(ts)<2:continue
  mapat=lambda x:np.interp(ts,t,x)
  delta_ts=-mapat(eta)
  phi=mapat(smooth(ph,30))
  dphi=mapat(meas)
  w=slope(ts,phi)
  # differentiate the fitted phase slope at matching breathing crossings
  vel=mapat(np.gradient(smooth(ph,30)))
  adj=dphi+(vel-w)*delta_ts
  tc=ts-ts.mean();eps=phi-phi.mean()-w*tc;vals.append((slope(ts,adj)+eps@delta_ts/(tc@tc))*v);naive.append(slope(ts,dphi)*v)
  cross.append(np.median(np.diff(delta_ts)/np.diff(ts))*1e6)
 return dict(raw=sl(meas),lag=sl(shift),after=sl(dy),both=sl(corr),raw_sd=val(meas),after_sd=val(dy),both_sd=val(corr),timing=np.median(eta[I]),wobble=np.std(eta[I]),dphase=np.median(dtheta[I]),damp=np.median(a[I]),naive=np.median(naive),matched=np.median(vals),lo=min(vals),hi=max(vals),minfrac=np.min(np.abs(H[I]))/np.median(np.abs(H[I])),speed=np.min(np.gradient(theta)[I])/f)
def results(dt,tag,p,filt):
 ref,var=load(tag,dt)
 return calc(tag,ref,var,p,filt)
if __name__=='__main__':
 for dt in [.125,.0625]:
  for tag,p in periods.items():
   for filt in [.3,.4,.5]:
    d=results(dt,tag,p,filt)
    print(dt,tag,filt,*[f'{k} {v:.4f}' for k,v in d.items()])
