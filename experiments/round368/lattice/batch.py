from pathlib import Path
import sys,os,subprocess as sp,time,datetime,json,math
os.environ['CUDA_VISIBLE_DEVICES']='2'
# A short safety margin stops this cloud session before the allocated slot expires.
def run(jobs):
 for name,R,N,T,dt,bc,linear,amp,seed,damp,width,exe in jobs:
  seconds=(datetime.datetime(2026,12,14,6,23,tzinfo=datetime.timezone.utc).timestamp()-time.time()) if os.environ.get('ALLOW_REPLAY')!='1' else 86400
  if seconds<5:break
  args=[N,R,dt,T,2 if R<=24 else 4,bc,linear,amp,seed,damp,width]
  t=time.time()
  os.environ["POINTS"]=name+".bin"
  print('start',name,args,flush=True)
  with open(name+'.txt','w') as f:sp.run(['./'+exe,*map(str,args)],stdout=f,check=True,timeout=seconds)
  print('done',name,round(time.time()-t,3),flush=True)
  Path(name+'.json').write_text(json.dumps(dict(exe=exe,args=args)))
def job(key,R,N,T,dt=.25,bc=1,linear=0,amp=1,seed=1,damp=.5,width=None,exe='sim'):
 return (key,R,N,T,dt,bc,linear,amp,seed,damp,width if width else 1.25*R,exe)
if __name__=='__main__':
 jobs=[]
 for R,N,T in [(16,230,800),(20,280,1240)]:
  for key,d in [('sys',{}),('free',dict(linear=1)),('half',dict(dt=.125)),('wide',dict(N=N+60)),('noseed',dict(seed=0)),('closed',dict(bc=0,T=R*10)),('soft',dict(damp=.2))]:
   opts=dict(N=N,T=T);opts.update(d);jobs.append(job(key+str(R),R,**opts))
 run(jobs)
