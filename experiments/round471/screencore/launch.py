from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,numpy as np
from balance import coeff
from scipy.interpolate import CubicSpline
def init(d,h,cut,file):
    w,X,r=d['w'],d['X'],d['r']
    rr=np.arange(round(1000/h)+2)*h
    U=coeff(X.shape[-1]//2)
    X[:,:,0]-=1
    A=CubicSpline(np.r_[-r[0],r],np.concatenate([X[:1],X]),axis=0)(rr.clip(max=r[-1]))
    A[:,:,0]*=np.minimum(1,r[-1]/np.maximum(1,rr[:,None]))
    X=A@U.T
    z=np.arange(5)*4*np.pi/5
    x=X[:,:,0,None].real.copy()*np.ones(5)
    p=x*0
    for j in range(1,len(U)//2+1):
        v=X[:,:,j,None]*np.exp(1j*j*z)
        if j>=2:v*=np.cos(.5*np.pi*np.clip((rr-cut)/80,0,1))[:,None,None]**2
        x+=2*v.real;p+=2*j*w*v.imag
    np.r_[w,0,x.ravel(),p.ravel()].tofile(file)
def build():
    src=Path('weak.cpp').read_text()
    src=src.replace('double I=0;', '''double I=0,Q=0;
      for(int i=1;i<=cut;i++)for(int k=i*B;k<(i+1)*B;k+=5)
      for(int j=0;j<5;j++)for(int z=0;z<5;z++)
      Q+=u[k+z]*v[k+j]*(.4*sin(4*M_PI*(j-z)/5)+.2*sin(2*M_PI*(j-z)/5));''')
    src=src.replace('%.14g\\n",e','%.14g %.14g\\n",e').replace('C*h*I,IF);','C*h*I,IF,C*h*Q);').replace('I IF\\n','I IF Q\\n').replace('lround(2/dt)','lround(.4/dt)')
    Path('direct.cpp').write_text(src)
    subprocess.run('g++ -O3 -march=native -ffast-math direct.cpp -o direct',shell=True,check=True)
def task(job):
    tag,w,N,h,dt,cut,T=job
    name=f'd_{tag}_{w}_{N}_{h}_{dt}_{cut}_{T}'
    init(np.load(f'{tag}_{w}_{N}.npz'),h,cut,name+'.bin')
    y=np.loadtxt(subprocess.check_output(['./direct',str(h),str(dt),'0',name+'.bin','400',str(T)]).splitlines(),skiprows=1)
    np.savez_compressed(name+'.npz',y=y)
    print(name,y[0,4],np.ptp(y[:,-1]),np.ptp(y[:,1]),y[-1,6],flush=True)
if __name__=='__main__':
    build()
    jobs=[('fine',w,N,1,.05,200,1600) for w in [.407,.394591845,.412,.4089,.414] for N in [1,4,2,3]]
    with ThreadPoolExecutor(6) as p:list(p.map(task,jobs))
