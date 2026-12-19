from pathlib import Path
exec(Path('../../round666/window/poles.py').read_text().split('\nexec(s)')[0])
s=s.replace("f'core_","f'../../round666/window/core_")
s=s.replace('  u=u.ravel()/np.linalg.norm(u)', '''  m,v=np.linalg.eigh(mat(2))
  v=v[:,abs(m-m2**2)<1e-7]
  a=v@v.conj().T@(A[1][0]**2)
  for p in sorted(Path('../../round666/window').glob(f'pole_{w}_1_*_4_*.npz')):
   q=np.load(p)
   if q['z'].imag>.1:continue
   t=q['x'][0];t=t/np.linalg.norm(t)
   a-=t*np.vdot(t,a)
  u[:,mode+N]=r[:,None]*np.linalg.norm(A[1],axis=1)[:,None]**1.9*(a@C)
  u=u.ravel()/np.linalg.norm(u)''')
s=s.replace("f'pole_{w}_{h}_{R}_{N}_{ratio}", "f'third_{w}_{h}_{R}_{N}_{ratio}")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(w,1,R,4,q) for w,R,q in [(.4154,1200,2.74),(.414,500,2.79),(.415,1000,2.756),(.407,500,2.96)]]
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,jobs))
