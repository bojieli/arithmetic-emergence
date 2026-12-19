from ctrl import *
if __name__=='__main__':
 cases=[(k,j,h,d,3072) for k in ['commute'] for j in ['ground','gauss'] for h,d in [(1,8),(.5,4)]]
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,cases))
