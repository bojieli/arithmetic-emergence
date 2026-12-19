import subprocess,time,os,sys
from concurrent.futures import ThreadPoolExecutor
def trial(case):
 h,dt,v,e,kind,T,R,w=case
 name='data/'+'_'.join(map(str,case))+'.txt'
 if os.path.exists(name):return
 t=time.time()
 with open(name+'.tmp','w') as file:
  subprocess.run(['./reduce',f'red{w}.bin',*map(str,case[:-1])],stdout=file,check=True)
 os.rename(name+'.tmp',name)
 print(name,round(time.time()-t,1),flush=True)
if __name__=='__main__':
 mode=sys.argv[1]
 h,dt,T,R={'main':(2.5,.25,2100,1210),'refine':(2.,.2,2100,1210),'pilot':(2.5,.25,650,500)}[mode]
 cases=[(h,dt,v,e,kind,T,R,.394591845) for kind in ('neutral','charged','common','width','Y','gradient','mesh') for v in (.5,0.) for e in (-.01,.01) if kind!='gradient' or v>0]
 with ThreadPoolExecutor(5) as p:list(p.map(trial,cases))
