import sys,os,json,time,subprocess as sp
from pathlib import Path
def run(name,f,N=230,T=800,dt=.25,free=0,exe='sim',damp=.5):
 args=[N,16,dt,T,2,1,free,f**.5,0,damp,20]
 print('start',name,time.time(),flush=True)
 with open(name+'.txt','w') as g:sp.run(['./'+exe,*map(str,args)],stdout=g,check=True,timeout=max(1, float(os.getenv('END',time.time()+3600))-time.time()))
 Path(name+'.json').write_text(json.dumps(dict(args=args,exe=exe)))
 print('done',name,time.time(),flush=True)
if __name__=='__main__':
 run('free',1,free=1)
 for i in range(1,5):run('shell%d'%i,i)
