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
width,chirp,ar,ai=np.loadtxt('../../round1234/compact/params.txt')
assert ar==ai==0
s=s.replace('width=sqrt(B*256/mass);',f'width={width}*sqrt(B*256/mass);')
s=s.replace(" bool sine=atoi(argv[12]);",""" int kind=atoi(argv[12]);
   bool sine=kind==1;
   double split=kind==3?1.25:(kind==4?.75:1.);
   double factor=sine?1.:2/(l<split?split:2-split);
   if(!sine)l=factor*(l<split?l:l-split);
   """).replace("V/32;","V*factor/32;")
s=s.replace("if(atoi(argv[12]))return", """int kind=atoi(argv[12]);
   double split=kind==3?1.25:(kind==4?.75:1.);
   if(kind>1)v=v<split?2*v/split:2*(v-split)/(2-split);
   if(kind==1)return""")
assert 'V*factor/32' in s and 'if(kind>1)' in s
def cases():
 for h in (.25,.125):
    for shape in (1,2,3,4):
        for r in (.8,1.25):yield h,.0625,r,shape
def area(r,shape):return r-1+(3/8 if shape==1 else 181/462)*(r-1)**2
def name(q):
 return (Path('../../round1234/compact/data') if q[2]==1 else Path('data'))/('%s_%s_%s_%s.npz'%q)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir='.') as tmp:
    c=Path(tmp)/'combined.cpp';c.write_text(s)
    exe=Path(tmp)/'probe'
    subprocess.run(['clang++','-std=c++17','-I',origin,'-O3','-ffast-math','-mcpu=native',c,'-o',exe],check=True)
    def go(q):
        h,a,r,sine=q
        out=subprocess.check_output([exe,*map(str,[1,12,1,h,4,0,128,96,a,1,r,sine,0,chirp])]).splitlines()
        ref=np.loadtxt(out[::2]);z=np.loadtxt(out[1::2])
        assert z.shape==((1409 if r==1 else 1025),45)
        np.savez_compressed(name(q),q=z,ref=ref)
        print(q,flush=True)
    with ThreadPoolExecutor(4) as pool:list(pool.map(go,cases()))
