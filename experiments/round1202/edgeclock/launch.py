import numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def run(d):
 j,a,m,b,r=d
 h=2.**(-j)
 file=Path(f'data/h{j}_A{a}_{m}_{b}_{r}.npz')
 if file.exists():return
 z=np.frombuffer(subprocess.check_output(['./clock',*map(str,[h,a,m,b,r])]),dtype='d')
 q=z[:241*12].reshape(241,12)
 assert np.isfinite(z).all() and q[-1,0]==60
 np.savez_compressed(file,q=q)
 z=z[q.size:].reshape(2,5,-1)
 if b==0:np.save(file.with_suffix('.npy'),z)
 else:
  ref=file.with_name(f'h{j}_A{a}_{m}_0_{r}.npy')
  v=z-np.load(ref)
  np.savetxt(file.with_suffix('.txt'),np.sqrt(h*np.array([(v[0]**2).sum(),(v[1]**2).sum(),(np.diff(v[0],axis=1)**2).sum()/h**2])))
 print(d,max(abs(q[:,5]/q[0,5]-1)),flush=True)
def group(d):
 j,a,m,r=d
 for b in range(4 if a==1 and r==8 and j<=4 else 2):run((j,a,m,b,r))
 Path(f'data/h{j}_A{a}_{m}_0_{r}.npy').unlink(missing_ok=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as pool:
  list(pool.map(group,[(j,a,m,8) for a in [1,.25,4] for j in range(1,5) for m in (0,1)]+[(j,1,m,r) for j,r in [(3,16),(4,16),(5,8)] for m in [0,1]]))
