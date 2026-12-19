from run import *
import json
def extra():
 plans0=plans()
 for r in [1,2]:
  for j in range(5):plans0['band%d%d'%(r,j)]=dict(p=(r,j))
 return plans0
def tasks():
 jobs={}
 for k,kw in extra().items():
  c=config(**kw)
  M,v=mode(*c['p']);w=v-np.roll(v,1,axis=-1)
  x,z=(int(t)for t in np.unravel_index(np.argmax(abs(w)),w.shape))
  pair=5*x+z,5*x+(z-1)%5
  for j in ids(c):
   n,h,g,a,b,d,s,p=j
   if b<0:continue
   key=(j,c['d'],pair);jobs.setdefault(key,len(jobs))
 return jobs
def execute(key):
 j,d,pair=key;n,h,g,a,b,D,s,p=j
 x=np.arange(n)-n//2
 u=np.zeros((2,n,5,5))
 if a:u[1]+=a*bump(x)[:,None,None]*mode(*s)[1]
 if b:u[1]+=b*bump(x-D)[:,None,None]*mode(*p)[1]
 i,j=[25*(n//2+d)+t for t in pair]
 raw=sp.check_output(['./local',*map(str,(n,h,g,i,j))],input=u.tobytes())
 return np.frombuffer(raw,dtype=float)
if __name__=='__main__':
 src=Path('field.cpp').read_text().replace('lround(192/h)','lround(193/h)').replace('if(step%stride==0)fwrite(u.data(),sizeof(double),2*n,stdout);','double y=u[atoi(argv[4])]-u[atoi(argv[5])];fwrite(&y,sizeof(double),1,stdout);')
 Path('local.cpp').write_text(src)
 sp.run(['g++','-O3','-std=c++17','local.cpp','-o','local'],check=True)
 jobs=tasks()
 Path('localjobs.txt').write_text(repr(jobs))
 with cf.ThreadPoolExecutor(max_workers=6)as pool:
  out={}
  for i,z in enumerate(pool.map(execute,jobs)):
   out[str(i)]=z;print(i,flush=True)
 np.savez_compressed('local.npz',**out)
