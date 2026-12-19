from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess,tempfile
origin=Path('../../round1229/focus')
s='#include <complex>\n'+(origin/'focus.cpp').read_text()
p=Path('../../round1227/observer/sensors.inc').read_text()
p=p.replace('j<5','j<25').replace('field[start+i+j*n]','field[(start+i)*25+j]').replace('/5;','/25;')
p=p.replace('/5.*polar(1.,-2*M_PI*k*j/5)','/25.*C(cr[k-1][j],-si[k-1][j])')
assert 'polar' not in p
s=s.replace(' auto eval=',p+'\n auto eval=')
s=s.replace('if(abs(x[i]-xe)<24)loc+=e;','if(abs(x[i]-xe)<24)loc+=e;dens[i]=e;')
s=s.replace('1-seen/(total-avg*avg));','1-seen/(total-avg*avg));read(t,den);')
s=s.replace('dens[i]=e;', 'contrast[i]=e;').replace('auto read=[&]', 'vector<double> contrast(n);auto read=[&]').replace('loc+=dens[l];', 'loc+=contrast[l];')
width,chirp,ar,ai=np.loadtxt('params.txt')
assert ar==ai==0
s=s.replace('width=sqrt(B*256/mass);',f'width={width}*sqrt(B*256/mass);')
def cases():
 for h in (.25,.125):
    for r in (1,.8,1.25):yield h,.0625,r,0
def area(r):return r-1+181/462*(r-1)**2
def ratio(r,sine):return r
def name(q):return Path('data')/('%s_%s_%s_%s.npz'%q)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir='.') as tmp:
    c=Path(tmp)/'combined.cpp';c.write_text(s)
    exe=Path(tmp)/'probe'
    subprocess.run(['clang++','-std=c++17','-I',origin,'-O3','-ffast-math','-mcpu=native',c,'-o',exe],check=True)
    def go(q):
        h,a,r,sine=q
        out=subprocess.check_output([exe,*map(str,[1,12,1,h,4,0,128,96,a,1,r,0,0,chirp])]).splitlines()
        ref=np.loadtxt(out[::2]);z=np.loadtxt(out[1::2])
        assert z.shape==((1409 if r==1 else 1025),45)
        np.savez_compressed(name(q),q=z,ref=ref)
        print(q,flush=True)
    with ThreadPoolExecutor(3) as pool:list(pool.map(go,cases()))
