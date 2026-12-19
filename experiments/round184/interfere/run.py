from pathlib import Path
import math,json,random,tempfile,subprocess as sp,itertools,gzip
def run(exe,jobs):
 data=''.join(' '.join(map(str,v))+'\n'for v in jobs)
 out=sp.check_output([exe],input=data,text=True).splitlines()
 assert len(out)==len(jobs)
 return [list(map(float,row.split()))for row in out]
def acquire(exe):
 jobs=[[0,b,0,b,1,-1,m,128,.032,0,0,0,1,1,.1]for m in [3,12]for b in range(5)]
 cal=run(exe,jobs)
 gains=[r[2]for r in cal];base=min(map(abs,gains));factor=[base/x for x in gains]
 Path('cal.json').write_text(json.dumps([cal,base,factor]))
 rng=random.Random(184327)
 with gzip.GzipFile('data.gz','wb',mtime=0)as f:
  for prep,q,m in [(1,1,15),(1,0,15),(0,1,15)]+[(p,t,m)for p in [1,-1]for t,m in [(1,14),(1,13),(1,11),(1,7),(1,0),(1,15),(-1,15),(0,15)]]:
   jobs=[]
   for a,b,c,d in itertools.product(range(5),repeat=4):
    x,y=[rng.uniform(-math.pi,math.pi)for _ in range(2)]
    jobs.append([a,b,c,d,q,prep,15 if m==0 else m,1 if prep!=-1 else 128,.032 if m else 0,x,y,math.pi/15,factor[b]if prep==-1 else 1,factor[5+d]if prep==-1 else 1,.1])
   result=run(exe,jobs)
   f.write((json.dumps([prep,q,m,jobs,result])+'\n').encode())
   print(prep,q,m,flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as d:
  sp.run(['c++','-O3','-std=c++17','sim.cpp','-o',d+'/sim'],check=True)
  acquire(d+'/sim')
