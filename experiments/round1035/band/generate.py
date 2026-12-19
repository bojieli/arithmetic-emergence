from pathlib import Path
import sys,numpy as np,subprocess
q=sys.argv[1]
sys.argv=['',q,'loaded','.0625']
exec(Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0])
for seed in range(4,8):
 rng=np.random.default_rng(1031+seed)
 t=np.arange((T+L+1)*16)/16
 B=np.zeros_like(t);H=B.copy()
 for j in range(16):
  w=rng.uniform(60,190)
  start=rng.uniform(180,1850-w)
  delay=rng.uniform(40,165)
  amp=rng.normal()
  for k in [0,1]:
   x=np.clip((t-start-k*delay)/w,0,1)*np.pi
   B+=(-1)**k*amp*np.sin(x)**6
   H+=(-1)**k*amp*w/np.pi*(10*x-7.5*np.sin(2*x)+1.5*np.sin(4*x)-np.sin(6*x)/6)/32
 H/=max(abs(B));B/=max(abs(B))
 out=subprocess.check_output(['../../round999/common/forward',str(L),'1','.0625','2184','1','1'],input=idx.astype('i').tobytes()+f.tobytes()+B.tobytes()+H.tobytes())
 z=np.frombuffer(out,'d').reshape(T+1,-1)
 a,p,y=z[:,:-1].reshape(T+1,3,65)[:,:,cl].transpose(1,0,2)
 assert abs(a-np.load(f'../../round1002/restore/loaded_{q}_0.0625.npz')['0.0']).max()<1e-8
 p=p+z[:,-1:]
 assert np.isfinite(p+y).all()
 print(seed,q,abs(p).max(),abs(y).max(),H[-1],flush=True)
 np.savez_compressed(f'{q}{seed}.npz',p=p[:,np.unique(cl,return_index=True)[1]],y=y[:,np.unique(cl,return_index=True)[1]],b=z[:,-1],cl=cl)
