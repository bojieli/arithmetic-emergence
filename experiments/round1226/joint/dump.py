from pathlib import Path
import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
s=Path('combined.cpp').read_text().replace('if(rec)rates=eval(time,true,false);','''if(rec)rates=eval(time,true,false);
   if(rec && (time==128||time==240)){
    int mid=n/2+lround(xe/h);
    for(int i=mid-36;i<=mid+36;i++)for(int j=0;j<25;j++){
     int a=i*25+j;
     double z0[]={u[a],p[a],z[a],z[a+N],b[a],b[a+N]};
     fwrite(z0,sizeof(double),6,stderr);
    }
   }''')
Path('dump.cpp').write_text(s)
subprocess.run(['clang++','-O3','-ffast-math','-mcpu=native','-std=c++17','dump.cpp','-o','dump'],check=True)
def run(r):
 f=Path(f'patch_{r}.npz')
 if not f.exists():
  p=subprocess.run(['./dump',*map(str,[1,12,1,.25,4,0,128,96,.0625,1,r,0,0])],capture_output=True,check=True)
  z=np.frombuffer(p.stderr,dtype=float).reshape(2,73,25,6)
  q=np.loadtxt(p.stdout.splitlines())
  np.savez_compressed(f,z=z,q=q)
 q=np.load(f)['q'];ref=np.load(f'../../round1223/combined/data/0.25_0.0625_{r}_0.npz')['q']
 print(r,np.max(abs(q[:,:20]-ref[:,:20])),flush=True)
 np.testing.assert_allclose(q[:,:20],ref[:,:20],rtol=0,atol=1e-9)
with ThreadPoolExecutor(3) as pool:list(pool.map(run,[.8,1.25,1]))
