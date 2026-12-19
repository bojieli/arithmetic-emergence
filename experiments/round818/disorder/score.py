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
for h in ['.04','.02']:
 for lo in [40,60]:
  rows=[]
  for tag in ['balanced','walk0','walk1','walk2','walk3']:
   f=lambda m:Path(f'{tag}_{m}_{h}_0_240.txt')
   if not all(f(m).exists() for m in ['0','.50']): continue
   v0,w=fit(f('0'),lo)[:2]
   v,b=fit(f('.50'),lo)[:2]
   a=np.loadtxt(f('.50').with_suffix('.log'),usecols=(4,))
   E=b/w-np.sqrt(1-(v/c)**2)
   print(h,lo,tag,'restV v rate err retained inferred',v0,v,b/w,E,a[1]/a[0],v/np.sqrt(1-(b/w)**2))
   if tag!='balanced':rows.append([E,a[1]/a[0]])
  if len(rows)==4:
   err,ball=np.array(rows).T
   print(h,lo,'peak spread minBall pass',max(abs(err)),np.ptp(err),min(ball),max(abs(err))<.003 and min(ball)>.90)
