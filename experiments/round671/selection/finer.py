from pathlib import Path
import sys,inspect
sys.path.insert(0,'../../round666/window')
from profiles import profile,mix
exec(inspect.getsource(mix.solve).replace('1e-3','1e-5').replace('err<1e-11','err<1e-15'),mix.__dict__)
exec(Path('third.py').read_text().split('\nexec(s)')[0])
s=s.replace('1j*om+2e-7','1j*om+1e-11').replace('x1=z0+1e-6','x1=z0+1e-10')
s=s.replace('for p in sorted(', 'for p in sorted(')
exec(s)
def trial(job):
 w,h,R,N,ratio=job
 p=Path(f'../../round666/window/core_{w}_{h}_{R}.npz')
 if not p.exists():
  profile((w,h,R))
  Path(p.name).rename(p)
 solve_case(job)
 f=np.load(f'third_{w}_{h}_{R}_{N}_{ratio}.npz')
 v=f['x'][0]
 Q=np.load(p)
 y=mix.unpack(Q['A'])[1][0,lookup]
 print('test',w,h,R,'omega',f['z'].imag,'g0',-f['F'][N]/(2*f['S'].sum()),'projection',abs(np.vdot(v,y*y))/np.linalg.norm(v)/np.linalg.norm(y*y),flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(w,h,R,4,round(2.731194+5.45*(.4156269377774534-w),8)) for w,R in [(.41555,2400),(.4156,4000)] for h in [2,1]]
 with ProcessPoolExecutor(4) as pool:list(pool.map(trial,jobs))
