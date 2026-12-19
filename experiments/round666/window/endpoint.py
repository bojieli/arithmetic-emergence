from extend import *
if __name__=='__main__':
 jobs=[(w,1,R,N,r) for w,r,R0 in [(.415,2.751714,1000),(.4154,2.738898,1200)] for R,N in [(1500,4),(R0,5)]]+[(.413,1,500,4,2.8364)]
 with ProcessPoolExecutor(4) as pool:list(pool.map(extend,jobs))
