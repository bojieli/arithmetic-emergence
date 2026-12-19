import sys,json,gzip,subprocess as sp,tempfile
from pathlib import Path
def read(key):return json.loads(gzip.decompress(Path(key+'.gz').read_bytes()))
def summary(name):
 args,t=read(name)
 final=t[-201:]
 m=lambda i:min(x[i] for x in final)
 M=lambda i:max(x[i]for x in final)
 peak=max(t,key=lambda x:x[2])
 print(name, 'E0',round(t[0][19],6),'rad',round(t[80][10],6),'max',round(peak[2],4),'at',round(peak[0]),'late',*[round(x,5)for x in (m(2),M(2),m(3),M(3),m(4),max(abs(x[7]+x[8]-t[0][7])for x in t))],flush=True)
def run(jobs):
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/shell'
  sp.run(['c++','-O3','-std=c++17','shell.cpp','-o',exe],check=True)
  for name,*args in jobs:
   a=[list(map(float,x.split()))for x in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
   Path(name+'.gz').write_bytes(gzip.compress(json.dumps([args,a]).encode(),mtime=0));summary(name)
if __name__=='__main__':
 jobs=[(m,m,.25,2400,.5,6400,.8,0,0)for m in ['sync','lag','rev','still','free','fast','blast','inner','outer','freeinner','freeouter','freelaginner','freelagouter']]
 jobs.extend([('N05','sync',.5,2400,.5,6400,.8,0,0),('N1','sync',1,2400,.5,6400,.8,0,0)])
 run(jobs)
