from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys
sys.path.insert(0,'../../round666/window')
import profiles
exec(Path('../../round666/window/poles.py').read_text().split('\nexec(s)')[0])
s=s.replace('1j*om+2e-7','1j*om+1e-9').replace('x1=z0+1e-6','x1=z0+1e-8')
s=s[:s.index('  np.savez_compressed')]+'''
  E,V=np.linalg.eigh(mat(2));V=V[:,abs(E-.81765014**2)<1e-7]
  W=np.linalg.eigh(mat(1))[1][:,:5]
  xp=V@(V.conj().T@xx[0,N+2]); a=W@(W.conj().T@A[1][0])
  chi=abs(np.vdot(xp,a*a))/(np.linalg.norm(xp)*np.linalg.norm(a*a))
  print('CHECK',w,ratio,chi,z.imag,-F[N]/(2*S.sum()),-F[N-1]/(2*S.sum()),-F.sum()/(2*S.sum()),flush=True)
'''
exec(s)
targets=[.41315236,.41453730,.41296394,.41335446]
def run(job):
 i,w=job
 if not Path(f'core_{w}_1_500.npz').exists():profiles.profile((w,1,500))
 d=w-.414
 modes=[1,2] if i==3 else [i]
 for j in modes:
  ratio=[2.802323-35.9*d-1700*d*d,2.780149-26.4*d-1700*d*d,2.73978-5.12*d][j]
  solve_case((w,1,500,4,ratio))
if __name__=='__main__':
 jobs=[(i,round(w+t,8)) for t in [0,-.00015,.00015] for i,w in enumerate(targets)]
 with ProcessPoolExecutor(3) as pool:list(pool.map(run,jobs))
