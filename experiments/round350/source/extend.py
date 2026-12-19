from pathlib import Path
import tempfile,subprocess as sp,json,gzip
exec(Path('radial.py').read_text().split(' def inertia(')[0]+' return r,a,b,mu,K,K+H+V-Q\n')
with tempfile.TemporaryDirectory()as tmp:
 cpp=Path(tmp)/'alt.cpp'
 cpp.write_text(Path('solver.cpp').read_text().replace('profiles.txt','profile.txt').replace('p.read(inp)&&N==1','p.read(inp)&&p.N==N'))
 exe=tmp+'/alt';sp.run(['c++','-O3','-std=c++17',str(cpp),'-o',exe],check=True)
 def run(key,args):
  raw=sp.check_output([exe,*map(str,args)],cwd=tmp)
  Path(key+'.gz').write_bytes(gzip.compress(json.dumps(args).encode()+b'\n'+raw,mtime=0));print(key,flush=True)
 for N in (1.075,1.125,1.25,1.5):
  r,a,b,mu,K,E=solve(N,5,.005)
  r=[x for x in r if x<2000]
  with open(tmp+'/profile.txt','w')as f:
   print(N,len(r),mu,K,E,file=f)
   for x,y,z in zip(r,a,b):print(x,y,z,file=f)
  for h in ([.25,.125] if N in (1.075,1.25) else [.25]):
   run(f'p{N}_{h}',['breathe',N,1800,h,1500,.5,0,0,600,100,900])
 for mode,N in [('lag',1.5),('sync',2)]:run(mode+'plus',[mode,N,4800,.5,6200,.5,0,0,2200,2400,4000])
