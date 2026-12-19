import sys
sys.path.insert(0,'../../round796/causal')
from run import *
def fit(f,lo):
 if str(f).startswith('../../'):
  p,x,h,q,diag=read(str(f),24)
 else:
  a=np.loadtxt(f);assert a.shape==(241,136)
  ref=np.loadtxt('../../round800/gradient/'+f)
  assert np.max(abs(a[:,127]-ref[:,1]))<1e-7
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
for law,us in [('tour',[.73251581737,.739785923,c]),('balanced',[.71477464589,.715473904,c])]:
 for lo in [40,60]:
  u=np.array(us)
  for mode,tag in [('0','rest'),('.30','.30'),('.50','boost')]:
   src='795/speeds' if tag=='.30' else '792/mixing'
   v,w=fit(f'../../round{src}/{law}_{tag}_.04_1_240.txt',lo)[:2]
   if tag=='rest':omega=w
   try:a,b=[fit(f'{law}_{mode}_.04_{sign}.0003_240.txt',lo) for sign in ['','-']]
   except FileNotFoundError:continue
   res=(a-b)[2:]/.0006
   pred=v*v-u*u
   phasepred=omega*v*np.sqrt(1-(v/u)**2)
   print(law,lo,mode,'v',v,'a bare hilbert online raw',res,'pred',pred,phasepred,'relative a',res[0]/pred-1,'phase',res[2]/phasepred-1 if mode!='0' else 'null')
