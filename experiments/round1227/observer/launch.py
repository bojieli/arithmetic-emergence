from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess,tempfile
origin=Path('../../round1221/memory')
s='#include <complex>\n'+(origin/'memory.cpp').read_text()
s=s[:s.index(' auto vel=')]+Path('sensors.inc').read_text()+s[s.index(' auto eval='):]
s=s.replace('if(abs(x[i]-xe)<24)loc+=e;','dens[i]=e;')
s=s[:s.index('   double xq=')]+'''   read(t,den);
'''+s[s.index('  }\n  return pair<double,double>'):]
s=s[:s.index('  double k1=vel')]+s[s.index('  for(int r=0;r<3;r++)'):]
def cases():
 for h,a in [(.25,.0625),(.125,.0625),(.25,1)]:
    for r in (1,.8,1.25):
        for sine in range(1+(r!=1)):yield h,a,r,sine
def area(r):return r-1+181/462*(r-1)**2
def ratio(r,sine):return r if not sine else 1+2*area(r)/(1+np.sqrt(1+1.5*area(r)))
def name(q):return Path('data')/('%s_%s_%s_%s.npz'%q)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir='.') as tmp:
    c=Path(tmp)/'local.cpp';c.write_text(s)
    exe=Path(tmp)/'probe'
    subprocess.run(['c++','-std=c++17','-O3','-march=native',c,'-o',exe],check=True)
    def go(q):
        h,a,r,sine=q
        z=np.loadtxt(subprocess.check_output([exe,*map(str,[1,12,1,h,4,0,128,96,a,1,ratio(r,sine),sine])]).splitlines())
        assert z.shape==((1409 if r==1 else 1025),45)
        np.savez_compressed(name(q),q=z)
        print(q,flush=True)
    with ThreadPoolExecutor(3) as pool:list(pool.map(go,cases()))
