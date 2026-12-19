from pathlib import Path
from control import *
import mixed as mix
import inspect
exec(inspect.getsource(mix.solve).replace('1e-3','1e-4'),mix.__dict__)
def extend(job):
 w,h,R,N,ratio=job
 if not Path(f'core_{w}_{h}_{R}.npz').exists():profile((w,h,R))
 solve_case(job)
if __name__=='__main__':
 jobs=[(.414,1,800,4,2.78015),(.414,.5,500,4,2.78015),(.415,1,1000,4,2.752),(.4154,1,1200,4,2.739),(.411,1,500,4,33.487)]
 with ProcessPoolExecutor(4) as pool:list(pool.map(extend,jobs))
