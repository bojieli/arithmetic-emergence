from extend import *
if __name__=='__main__':
 jobs=[(.414,h,R,N,2.80232) for h,R,N in [(.5,500,4),(1,800,4),(1,500,5)]]+[(.415,1,1000,4,2.762),(.4154,1,1200,4,2.743)]
 with ProcessPoolExecutor(3) as pool:list(pool.map(extend,jobs))
