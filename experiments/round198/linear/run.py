from fit import *
import random
from concurrent.futures import ThreadPoolExecutor
params=[dict(D=j)for j in (2,4,8)]+[dict(shifts=[(0,0),(-.02,-.02),(.02,.02)])]
def panels():
 for k in ['reverse','small','large','rotate','off']+['box'+str(d)+'_'+str(L)for d,L in itertools.product([2,4,8],[36,60])]+['d4','-14','-13','-11','-7']:
  D,L=(map(int,k[3:].split('_')) if k.startswith('box')else (4 if k=='d4'or k.startswith('-')else 2,36))
  m=-int(k)if k.startswith('-')else 15
  rng=random.Random(198274)
  jobs=[]
  for a,b,c,v in itertools.product(range(5),repeat=4):
   x,y,z=[rng.uniform(-math.pi,math.pi)for i in range(3)]
   shift=rng.uniform(-1,1)*dict(small=.02,large=.08).get(k,0)
   if m!=15 and [a,b,c,v][[14,13,11,7].index(m)]:continue
   if (k=='off'or k.startswith('box')) and (c,v)!=((a+2*b)%5,(a+3*b)%5):continue
   h=z if k=='rotate' else 0
   jobs.append([D,-1 if k=='reverse'else 1,a,b,c,v,m,L,D*60,0 if k=='off'else .032,x,y,h,h+.181,.1,shift])
  yield k,jobs
def sim(jobs):
 rows=sp.check_output([exe],input=''.join(' '.join(map(str,j))+'\n'for j in jobs),text=True).splitlines()
 assert len(rows)==len(jobs)
 return [list(map(float,r.split()))for r in rows]
if __name__=='__main__':
 Path('weights.json').write_text(json.dumps([[[v.real,v.imag]for v in w]for w,e in make(params)]))
 with tempfile.TemporaryDirectory()as t,gzip.GzipFile('data.gz','wb',mtime=0,compresslevel=3)as fp:
  exe=t+'/sim';sp.run(['c++','-O3','-std=c++17','apart.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(3)as pool:
   for m,jobs in panels():
    for j,rows in enumerate(pool.map(sim,[jobs[i:i+10]for i in range(0,len(jobs),10)])):
     fp.write((json.dumps([m,jobs[10*j:10*j+10],rows])+'\n').encode())
     if j%20==0:print(m,j,flush=True)
