import sys
sys.path.insert(0,'../../round796/causal')
from run import *
@lru_cache(None)
def fit(f,lo):
 a=np.loadtxt(f);assert a.shape==(241,136)
 x=a[:,1];z=a[:,2:127]@V
 q=phase(a[:,2:127].reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5))
 p,_=run(z,24)
 sos=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
 h=phase(hilbert(sosfiltfilt(sos,np.pad(z,((96,96),(0,0)),mode='reflect'),axis=0),axis=0)[96:-96])
 s=slice(lo,241-lo)
 z=(np.arange(241)[s]-120)/100
 v,w=np.polyfit(z,np.stack([x[s],h[s]],1),1)[0]/100
 B=np.stack([np.ones_like(z),z,z*z],1)
 H=np.stack([np.cos(200*w*z),np.sin(200*w*z)],1)
 def curvature(y,M):return np.linalg.lstsq(M,y[s],rcond=None)[0][2]/10000
 M=np.c_[B,H,H*z[:,None]]
 return np.array([v,w,2*curvature(x,M),2*curvature(x,B),curvature(h,M),curvature(p,M),curvature(q,M)])
for law,u in [('tour',.7329040557936435),('balanced',.7147721240304216)]:
 for tag in ['0','10','01','22']:
  def file(m):return Path('.' if tag!='0' else '../../round802/center')/f'{law}_{m}_.04_{tag}_240.txt'
  if not file('0').exists():continue
  for m in ['.30','.50']:
   if not file(m).exists():continue
   for lo in [40,60]:
    v,w=fit(file(m),lo)[:2];r=w/fit(file('0'),lo)[1]
    log=file(m).with_suffix('.log')
    b=np.loadtxt(log,usecols=(4,)) if log.exists() else [1,np.nan]
    print(law,tag,m,lo,'velocity ratio residual inferred retention',v,r,r-np.sqrt(1-(v/u)**2),v/np.sqrt(1-r*r),b[-1]/b[0])
