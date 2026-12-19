import sys
sys.path.insert(0,'../../round796/causal')
from run import *
@lru_cache(None)
def fit(f,lo,col):
 a=np.loadtxt(f);assert a.shape==(241,136)
 x=a[:,col].copy()
 if col==130:x[1:-1]=(x[1:-1]+x[2:])*0.5
 z=a[:,2:127]@V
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
for base in ['813','824']:
 for lo in [40,60]:
  for mode in ['.30','.50']:
   scores=[]
   for col in [1,127,133,130]:
    vals=[]
    for tag in ['weak','mixed','pure']:
     p=Path('../../round813/transfer')/tag if base=='813' else Path('../../round824/radial')/tag
     if base=='813' and tag=='weak':p=Path('../../round806/finest')
     def at(g):return fit(p/f'balanced_{mode}_.02_{g}_240.txt',lo,col)
     try:v=at('0')[0];a=(at('.0003')-at('-.0003'))[2:4]/.0006
     except FileNotFoundError:break
     vals.append(100*(a/(v*v-.713625356**2)-1))
    if len(vals)!=3:continue
    z=np.array(vals)
    diff=(z[1:]-z[0]).T
    scores.append(diff[0])
    print(base,lo,mode,col,'err W M P',z[:,0],'delta',diff[0],'plain',diff[1],flush=True)
   if scores:print('max shift',np.max(abs(np.array(scores)-scores[0]),axis=0))
