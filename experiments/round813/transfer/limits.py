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
for lo in [40,60]:
 vals=[]
 for tag in ['../../round806/finest','mixed','pure']:
  def get(m,g):return fit(Path(tag)/f'balanced_{m}_.02_{g}_240.txt',lo)
  w=get('0','0')[1]
  for m in ['.30','.50']:
   v,b=get(m,'0')[:2];r=b/w
   odd=(get(m,'.0003')-get(m,'-.0003'))/.0006
   a=odd[2];p=odd[4]
   def speed(q):return v/np.sqrt(1-q*q) if q<1 else np.inf
   def accel(q):return np.sqrt(v*v-a/q)
   ranges=np.array([[speed(r-.003),speed(r+.003)],[accel(1.02),accel(.98)],[speed(p/(w*v*1.05)),speed(p/(w*v*.95))]])
   vals.append(ranges)
   print(lo,tag,m,'inverse rate and motion',speed(r),accel(1.))
 bounds=np.array([np.max(np.array(vals)[:,:,0],axis=0),np.min(np.array(vals)[:,:,1],axis=0)])
 left=max(bounds[0]);right=min(bounds[1])
 print(lo,'rate a phase',bounds,'joint',left,right)
 for v in [.712768189823743,.713625356,.713882727,.719,.730]:
  print(v,left<=v<=right)
