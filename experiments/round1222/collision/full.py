import numpy as np,subprocess,tempfile,concurrent.futures
from pathlib import Path
s=Path('../../round1219/wave/wave.cpp').read_text()
a=s.index('   double l=(-X');b=s.index('F*(cos(',a)
s=s[:a]+'''   double l=(-X-96)/32,rgt=(X-96)/32;
   u[a0]=(r-1)*(S(l)-S(l-1)+S(rgt)-S(rgt-1))+'''+s[b:]
s=s.replace('(G(l)-G(l-6))/64','(G(l)-G(l-1)+G(rgt)-G(rgt-1))/32')
a=s.index('   double v=clamp((sqrt(B)');b=s.index(' auto eval=',a)
s=s[:a]+'''   double v=clamp((sqrt(B)*t-96)/32,0.,2.);
   v=min(v,2-v);
   return 1+2*(ratio-1)*v*v*v*(10-15*v+6*v*v);
 };
 auto vel=[&](double,double){return 0.;};
'''+s[b:]
s=s.replace('352.:256.', '304.:256.')
def cases():
 for h in (.25,.125):
    for scale in (16,256):
        for delta in (0,.1,-.1,.2,-.2):yield h,scale,delta
 for delta in (0,.2,-.2):yield .25,1,delta
if __name__=='__main__':
 with tempfile.TemporaryDirectory(dir='.') as tmp:
    c=Path(tmp)/'full.cpp';c.write_text(s)
    exe=Path(tmp)/'full'
    subprocess.run(['c++','-std=c++17','-O3','-march=native',c,'-o',exe],check=True)
    def run(q):
        h,scale,delta=q
        cmd=[1,12,1,h,4,0,128,96,1/scale,1,1+delta]
        z=np.loadtxt(subprocess.check_output([exe,*map(str,cmd)]).splitlines())
        assert np.all(z[:,6]==0)
        np.savez_compressed('full/%s_%s_%s.npz'%q,z=z[:,[0,1,7,8,11,12,14,15,16,17]])
        print(*q,flush=True)
    Path('full').mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(run,cases()))
