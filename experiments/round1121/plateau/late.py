from score import *
def longlabel(*p):return label(*p).replace('data/','late/')
params=[(x,h,d,a,sig) for x,h,d,a,sig in jobs if h==1 and d==.1 and abs(a) in [0,.001]]
def runlong(job):
 name,h,d,a,sig=job
 k,w,A=cases[name]
 p=longlabel(*job)
 with open(p+'.bin','wb') as f,open(p+'.energy','wb') as g:
  subprocess.run(['./long',*map(str,[k,0,w,A,h,d,a,sig or 600])],stdout=f,stderr=g,check=True)
 print(p,flush=True)
if __name__=='__main__':
 import sys
 if 'full' in sys.argv:
  Path('late').mkdir(exist_ok=True)
  with ThreadPoolExecutor(3) as pool:list(pool.map(runlong,params))
 for lo,hi,key in [(5000,8000,'prefix_'),(13000,16000,'late_'),(5000,16000,'total_')]:
  calc(np.arange(lo,hi+1),params,longlabel,2,key)
