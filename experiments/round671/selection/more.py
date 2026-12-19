from third import *
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(i/1000,1,500,4,2.75) for i in range(407,414)]
 jobs+=[(.4154,1,1200,5,2.73243),(.4154,1,1500,4,2.73243),(.414,.5,500,4,2.73978),(.407,1,500,4,2.95707)]
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,jobs))
