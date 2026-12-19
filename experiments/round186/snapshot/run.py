import itertools,gzip,subprocess as sp,tempfile,random,math,json
from pathlib import Path
from choose import choose
from concurrent.futures import ThreadPoolExecutor
groups=[(1,15),(1,14),(1,13),(1,11),(1,7),(1,0),(-1,15),(0,15),(1,16),(1,17),(1,18)]
def trial(args):
 i,(q,m)=args
 rng=random.Random(1867000+293*i)
 jobs=[]
 for a,b,c,d in itertools.product(range(5),repeat=4):
  x,y=[rng.uniform(-math.pi,math.pi) for k in (0,1)]
  jobs.append([a,b,c,d,q,-1,15 if m==0 or m>15 else m,799,.032 if m else 0,x,y,.181+{16:.04,17:.12}.get(m,0),1,1,.2 if m==18 else .1,*W])
 data=''.join(' '.join(map(str,v))+'\n'for v in jobs)
 out=sp.check_output([exe],input=data,text=True).splitlines()
 assert len(out)==len(jobs)==625
 return [q,m,jobs,[list(map(float,row.split()))for row in out]]
if __name__=='__main__':
 solution=choose(1100)[0]
 _,tick,gain,_,pair=solution
 assert tick==797
 W=[s for a,b,h in pair for s in (*a,b[0]*gain/h,b[1]*gain/h)]
 Path('launch.json').write_text(json.dumps([solution,W]))
 with tempfile.TemporaryDirectory()as d,gzip.GzipFile('data.gz','wb',mtime=0,compresslevel=3)as f:
  exe=d+'/sim'
  sp.run(['c++','-O3','-std=c++17','sim.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(3)as pool:
   for r in pool.map(trial,enumerate(groups)):
    f.write((json.dumps(r)+'\n').encode())
    print(r[:2],flush=True)
