from pathlib import Path
import math,sys,gzip,subprocess as sp,json,tempfile,random,time
ref=Path('../../round175/dual')
def load(name):
 return json.loads(gzip.decompress((ref/(name+'.gz')).read_bytes()))
def jobgen():
 for i,(a,b,v,sep,off)in enumerate([(3,0,0,8.75,4),(1,0,0,8.85,-4),(2,1,2,8.7,3),(4,4,3,8.9,-3)]):
  r=random.Random(1780203+i)
  yield 'offset'+str(i),[a,b,v,11,.032,1780203+i,*[r.uniform(-math.pi,math.pi)for _ in range(3)]],sep,off
 for names in [['full'+str(i)for i in range(10)],['challenge/h'+str(i)for i in range(10)],['ctl%d%d'%(i,j)for i in range(2)for j in range(4)]]:
  for name in names:
   j,s,r=load(name)
   assert s==[0,26.2,34]
   yield name,j,8.8,0
jobs=list(jobgen())
def run(mode):
 with tempfile.TemporaryDirectory()as tmp:
  root=Path(mode)
  root.mkdir(exist_ok=True)
  exe=tmp+'/exe'
  if mode=='truth':
   for file in ['send.cpp','tile.inc','read.inc']:
    txt=(ref/file).read_text().replace('int mid=L/2,slot','int mid=L/2+atoi(argv[25]),slot')
    (Path(tmp)/file).write_text(txt)
   fn=tmp+'/send.cpp'
  else:fn='solver.cpp'if mode=='pred'else mode+'.cpp'
  sp.run(['c++','-O3','-std=c++17',fn,'-o',exe],check=True)
  for name,j,sep,off in jobs:
   a,b,v,m,g,seed,alpha,beta,late=j
   if mode=='truth':
    if not name.startswith('offset'):continue
    args=[8,1,a,b,1,1,g,120,.15,1,26.2,1e-11,seed,alpha,beta,m,sep,late-beta,1544,a,v,1,0,34,off]
   else:args=[a,b,v,m,g,alpha,beta,late,sep,off]
   path=root/(Path(name).name+'.gz')
   tic=time.monotonic()
   rows=[list(map(float,row.split()))for row in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
   path.write_bytes(gzip.compress(json.dumps(rows).encode(),mtime=0))
   print(name,time.monotonic()-tic,flush=True)
if __name__=='__main__':run(sys.argv[1])
