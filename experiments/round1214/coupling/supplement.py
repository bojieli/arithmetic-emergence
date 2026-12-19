from run import *
s=Path('couple.cpp').read_text()
s=s.replace('for(int mode:{1,2}){double pos=xe;', 'for(int sensor:{0,1})for(int mode:{1,2}){double pos=sensor==0?xe:(mode==1?m1/w1:m2/w2);')
s=s.replace('double e=0,qr=0,qi=0;', 'double e=0,qr=0,qi=0,gr=0,gi=0;')
s=s.replace('double v=w*u[start+l+j*n]/5;', '''auto val=[&](int a){return u[start+l+j*n+a]*w/5;};
       double v=val(0),gradv=(8*(val(1)-val(-1))-(val(2)-val(-2)))/(12*h);
       gr+=gradv*cos(2*M_PI*mode*j/5);gi-=gradv*sin(2*M_PI*mode*j/5);''')
s=s.replace('%.16g",pos,qr,qi,e/E);','%.16g %.16g %.16g",pos,qr,qi,e/E,gr,gi);')
Path('sensor.cpp').write_text(s)
subprocess.run(['clang++','-O3','-std=c++17','-mcpu=native','-ffast-math','sensor.cpp','-o','sensor'],check=True)
def extra(key):
 h,d,a,e=key
 fn=path(*key).with_suffix('.extra.npz')
 if fn.exists():return
 q=np.loadtxt(subprocess.check_output(['./sensor',*map(str,[1,12,1,h,d,int(e>=0),128,96,a,1,max(0,e)])]).splitlines())
 assert q.shape==(865,32)
 np.savez_compressed(fn,q=q);print(key,flush=True)
with ThreadPoolExecutor(2) as pool:list(pool.map(extra,[k for k in cases() if k[1]==4 and k[3] in [-1,0,.1,.25,.7]]))
