from project import *
import subprocess
from concurrent.futures import ThreadPoolExecutor
def run(arg):
 r,model=arg
 a,x,z=shape(r)
 w=(x*x*z)**(1/3) if model=='vol' else np.sqrt(3/(2/x**2+1/z**2))
 key=f'{r}-{model}.npy'
 if Path(key).exists():return
 b=subprocess.check_output(['./radial','1',str(w),str(a)])
 d=np.frombuffer(b,dtype=float).reshape(8001,10)
 np.save(key,d[:,0]+1j*d[:,1])
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,[(r,k) for r in base for k in ['vol','curv']]))
