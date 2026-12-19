from pathlib import Path
import sys,numpy as np,subprocess
q=sys.argv[1]
sys.argv=['',q,'loaded','.0625']
exec(Path('../../round1002/restore/simulate.py').read_text().split('z=np.load')[0])
for key in ['free','null']:
 d=np.load('../../round1033/adversary/'+key+'.npz')
 wave=np.stack([d['h'],d['b']]);wave[:,1:]/=2*r[1:]
 for sign in [1,-1]:
  g=f+sign*.0031655*wave[:,None]
  out=subprocess.check_output(['../../round1002/restore/long',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
  np.savez_compressed(f'{q}_{key}_{sign}.npz',x=np.frombuffer(out,'d').reshape(-1,65),cl=cl,b=sign*.0031655*d['b'][:T+1])
