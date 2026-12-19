from runs import *
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,[(4,4,W,k) for W in (6,8,16,24,36,48) for k in (0,1,2)]))
