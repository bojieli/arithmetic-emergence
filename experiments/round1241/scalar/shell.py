from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import tempfile, subprocess,numpy as np
src=Path('../../round1242/binding')
s=(src/'radial.cpp').read_text().replace('double r=i*h,F=', 'double shift=0,rate=0,r=i*h,F=').replace('%lf%lf%lf%lf%lf",&F,&G,&phi,&w,&v)!=5','%lf%lf%lf%lf%lf%lf%lf",&F,&G,&phi,&w,&v,&shift,&rate)!=7').replace('mean*phi+F','mean*phi+shift+F').replace('r*(w*F','r*(rate+w*F')
assert '!=7' in s
base=Path('../../round1240/ground')
R,U,F,G=np.loadtxt(base/'profile.txt').T
w,v,C,*_=np.loadtxt(base/'params.txt')
def cases():
 for h in (1,.5,.25):
    yield h,0,0
    for dur in (96,24):
        for b in (.02,-.02):yield h,dur,b
        yield h,-dur,.02
    for b in (.02,-.02):yield h,0,b
def file(key):return Path('data')/('%s_%s_%s.npz'%key)
def integral(t,d):
    z=np.clip((t-112)/d,0,1)
    return d*z**4*(2.5-3*z+z*z)+np.maximum(0,t-112-d)
def S(z):
    z=np.clip(z,0,1)
    return z**3*(10-15*z+6*z*z)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir='.') as temp:
    root=Path(temp)
    (root/'shell.cpp').write_text(s)
    exe=root/'shell'
    subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,root/'shell.cpp','-o',exe],check=True)
    def go(key):
        h,d,b=key
        T=640 if d==b==0 else 520
        c=np.sqrt(.95)
        r=h*np.arange(1,int(np.ceil((c*T+86)/h))+1)
        beta=1+b if d==0 else 1
        f,g,m=[beta*np.interp(r*beta,R,z) for z in [F,G,U]]
        if d<0:f*=0;g*=0;m*=0
        if d==0:
            shift=r*0+b;rate=r*0
        else:
            shift=b*c/2/r*integral(r/c,abs(d));rate=b*c/2/r*S((r/c-112)/abs(d))
        path=root/file(key).stem
        np.savetxt(path,np.c_[f,g,-m,r*0+w*beta,r*0+v*beta,shift,rate])
        raw=subprocess.check_output([exe,*map(str,[h,4,T,16,.08,1,1,path])])
        np.savez_compressed(file(key),q=np.loadtxt(raw.splitlines(),delimiter=',',skiprows=1))
        print(key,flush=True)
    with ThreadPoolExecutor(4) as pool:list(pool.map(go,cases()))
