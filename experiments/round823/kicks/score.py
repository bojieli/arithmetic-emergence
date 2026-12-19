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
for tag in ['weak','mixed','pure']:
 for lo in [40,60]:
  for m in ['.18','.32']:
   def file(m,g):return (Path('../../round806/finest' if tag=='weak' else '../../round813/transfer/'+tag) if m=='0' else Path(tag))/f'balanced_{m}_.02_{g}_240.txt'
   try:
    w=fit(file('0','0'),lo)[1]
    v,b=fit(file(m,'0'),lo)[:2]
    odd=(fit(file(m,'.0003'),lo)-fit(file(m,'-.0003'),lo))/.0006
   except FileNotFoundError:continue
   f=file(m,'0').with_suffix('.log')
   a=np.loadtxt(f,usecols=(4,)) if f.exists() else [1,np.nan]
   for u in [.713625356,.713882727]:
    r=np.sqrt(1-(v/u)**2)
    err=np.array([b/w-r,odd[2]/(v*v-u*u)-1,odd[4]/(w*v*r)-1])
    print(tag,lo,m,u,'v rate ball',v,b/w,a[-1]/a[0],'errors',err,'pass',np.all(abs(err)<[.003,.02,.05]))
