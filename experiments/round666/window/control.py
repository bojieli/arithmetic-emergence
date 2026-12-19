from profiles import profile
from poles import solve_case
from concurrent.futures import ProcessPoolExecutor
targets={.407:2.89762,.409:2.87375,.412:2.82531,.414:2.78015}
def run(job):
 w,h,R,N=job
 if (h,R)!=(1,500):profile((w,h,R))
 solve_case((w,h,R,N,targets[w]))
if __name__=='__main__':
 jobs=[(w,h,R,N) for w in targets for h,R,N in [(1,500,5),(1,800,4),(.5,500,4)]]
 with ProcessPoolExecutor(4) as pool:list(pool.map(run,jobs))
