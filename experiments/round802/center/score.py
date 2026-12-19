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
for law,prior,ac in [('tour',.73251581737,.739785923),('balanced',.71477464589,.715473904)]:
 for lo in [40,60]:
  def get(mode,sign=None):
   if sign is None:return fit(f'{law}_{mode}_.04_0_240.txt',lo)
   return fit(f'../../round801/tracking/{law}_{mode}_.04_{sign}.0003_240.txt',lo)
  try:
   omega=get('0')[1]
   v0,w0=get('.50')[:2];u=v0/np.sqrt(1-(w0/omega)**2)
  except FileNotFoundError:continue
  print(law,lo,'calibration speed',u)
  us=np.array([u,prior,ac])
  for mode in ['0','.15','.30','.42','.50']:
   try:v,w=get(mode)[:2]
   except FileNotFoundError:continue
   pred=np.sqrt(1-(v/us)**2)
   print('mode',mode,'v ratio errors fitted original acoustic',v,w/omega,w/omega-pred)
   if mode not in ['0','.30','.50']:continue
   try:odd=(get(mode,'')-get(mode,'-'))/.0006
   except FileNotFoundError:continue
   print('acceleration',odd[2],'rel errors',odd[2]/(v*v-us*us)-1,'phase',odd[4:6],'rel errors',odd[4]/(omega*v*pred)-1 if mode!='0' else 'null')
