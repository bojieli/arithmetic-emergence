from control import *
if __name__=='__main__':
 with ProcessPoolExecutor(4) as pool:list(pool.map(run,[(w,1,500,5) for w in targets]))
