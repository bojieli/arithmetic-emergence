import sys
sys.path.insert(0,'../../round796/causal')
from run import *
@lru_cache(None)
def fetch(law,mode):
 f=Path(f'{law}_{mode}_.04_1_480.txt')
 a=np.loadtxt(f)
 assert a.shape==(481,127) and np.array_equal(a[:,0],np.arange(481))
 b=np.loadtxt(f.with_suffix('.log'),usecols=(4,))
 assert len(b)==2
 name={'0':'rest','.50':'boost','.30':'.30'}[mode]
 src='795/speeds' if mode=='.30' else '792/mixing'
 ref=np.loadtxt(f'../../round{src}/{law}_{name}_.04_1_240.txt')
 print(law,mode,'prefix max position, fields',abs(a[:241,1]-ref[:,1]).max(),abs(a[:241,2:]-ref[:,2:]).max(),'ball',b[1]/b[0])
 z=a[:,2:]@V
 y=a[:,2:].reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
 p,diag=run(z,24)
 def filt(v):
  sos=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
  return hilbert(sosfiltfilt(sos,np.pad(v,((96,96),(0,0)),mode='reflect'),axis=0),axis=0)[96:-96]
 g=filt(z)
 re,im=filt(y.real),filt(y.imag)
 e=np.sum(abs(re+1j*im)**2,axis=1);n=np.sum(abs(re-1j*im)**2,axis=1)
 out=[]
 for l in [40,280]:
  s=slice(l,l+161)
  v,w,r,o=np.polyfit(a[s,0],np.c_[a[:,1],phase(g),phase(y),p][s],1)[0]
  co=np.sum(z[s]*(z[l-4:l+157]+z[l+4:l+165]))/(2*np.sum(z[s]**2))
  out.append([v,w,r,o,np.arccos(co)/4,e[s].sum()/(e[s]+n[s]).sum(),np.mean(np.sum(abs(g[s])**2,axis=1))])
 print('late/early power',out[1][-1]/out[0][-1],'fit minimum',diag[:,0].min())
 return np.array(out)
for law,u in [('tour',.73251581737),('balanced',.71477464589)]:
 for m in ['.30','.50']:
  try:r=fetch(law,'0');b=fetch(law,m)
  except FileNotFoundError:continue
  ratio=b[:,1:5]/r[:,1:5];pred=np.sqrt(1-(b[:,0]/u)**2)
  print(law,m,'v analytic raw online delay positive target residual',np.round(np.c_[b[:,0],ratio,b[:,5],pred,ratio[:,0]-pred],7),'pass',abs(ratio[1,0]-pred[1])<.003)
