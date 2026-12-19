from ground import *
cases=[(1,4,3072,k) for k in ['ground','gauss']]+[(.5,4,1536,k) for k in ['ground','gauss']]
with ThreadPoolExecutor(4) as pool:
 for name in pool.map(execute,cases):print(name,flush=True)
