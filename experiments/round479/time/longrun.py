from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from concurrent.futures import ThreadPoolExecutor
import subprocess
d=np.load('../../round466/native/native_0.394591845_4.npz')
r=d['r']
raw=np.stack((d['X']-1,d['P']),axis=1)
interp=CubicSpline(r,raw,axis=0)
A=-np.mean(r[400:641]*raw[400:641,0].mean(axis=(1,2)))
def build():
 s=Path('../../round473/nativeclock/ax.cpp').read_text().replace('lround(60/dt)','lround(320/dt)').replace('lround(.5/dt)','lround(1/dt)')
 Path('pairlong.cpp').write_text(s)
 subprocess.run('g++ -std=c++17 -O3 -ffast-math pairlong.cpp -o pairlong',shell=True,check=True)
def path(job):return 'long_'+'_'.join(map(str,job))+'.npz'
def jobs():
 for k in ("rest","uniform","pair"):yield(0 if k=="rest" else 120,0,k,1.5,.125)
 for h,dt in [(2,.25),(2,.125)]:
    yield (0,0,'rest',h,dt)
    for D in (120,):
        for j in (0,1,-1):
            yield (D,j,'pair',h,dt)
        yield (D,0,'uniform',h,dt)
        yield (D,0,'quench',h,dt)
def task(job):
 D,j,kind,h,dt=job
 nr=round(355/h)+1
 nz=round(830/h/2)*2+1
 z=(np.arange(nz)-nz//2)*h
 s=1-A/D if kind in ('pair','uniform') else 1
 X=np.zeros((2,nr,nz,5,5))
 for center,roll in [(-D/2,0),(D/2,j)]:
    dist=np.hypot(np.arange(nr)[:,None]*h,z[None,:]-center)
    Y=interp(dist*s).transpose(2,0,1,3,4)
    Y[0]*=s;Y[1]*=s*s
    X+=np.roll(Y,roll,axis=-1)
    if kind in ('uniform','rest'):break
 if kind=='uniform':X[0]+=s-1
 raw=subprocess.check_output(['./pairlong',*map(str,(h,dt,nr,nz))],input=X.tobytes())
 x=np.frombuffer(raw,dtype=float).reshape(321,nz,5,5)
 W=x@np.exp(4j*np.pi*np.arange(5)/5)
 np.savez_compressed(path(job),z=z,W=W,mean=x.mean(axis=(2,3)))
 print(job,flush=True)
if __name__=='__main__':
 build()
 with ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs()))
