import numpy as np
from scipy.interpolate import CubicSpline
from concurrent.futures import ThreadPoolExecutor
import subprocess

def run(job):
 N,v,h,dt=job
 nr=round(100/h)+1
 nz=2*round(120/h)+1
 z=(np.arange(nz)-nz//2)*h
 g=1/np.sqrt(1-v*v)
 H=np.memmap('hist%d.bin'%N,dtype='float64',mode='r',shape=(401,2,462,25))
 # convert stored r(X-1) and rP to fields, extrapolate regular even center
 X=np.zeros((2,nr,nz,25))
 for j,Z in enumerate(z):
    T=100-g*v*Z
    k=int(T*2)
    y=np.array(H[k-1:k+3])/np.maximum(1e-8,np.arange(462)*.5)[None,None,:,None]
    y[:,:,0]=(4*y[:,:,1]-y[:,:,2])/3
    vals=CubicSpline(np.arange(k-1,k+3)*.5,y,axis=0)(T)
    r=np.hypot(g*Z,np.arange(nr)*h)
    s=CubicSpline(np.arange(462)*.5,vals,axis=1,bc_type=('clamped','natural'))
    X[:, :,j]=s(r)
    X[1,:,j]=g*(X[1,:,j]-v*s(r,1)[0]*g*Z/np.maximum(r[:,None],1.e-10))
 raw=subprocess.check_output(['./ax',*map(str,(h,dt,nr,nz))],input=X.tobytes())
 x=np.frombuffer(raw,dtype=float).reshape(121,nz,5,5)
 W=x@np.exp(4j*np.pi*np.arange(5)/5)
 np.savez_compressed('axis_'+'_'.join(map(str,job))+'.npz',z=z,W=W)
 print(job,flush=True)
def jobs():
 for N in (4,1):
    for v,h,dt in [(.4,1,.1),(.4,1,.05),(.4,.75,.05),(.4,.75,.025),(0,1,.05),(-.4,1,.05)]:
        yield N,v,h,dt
if __name__=='__main__':
 subprocess.run('g++ -std=c++17 -O3 -ffast-math ax.cpp -o ax',shell=True,check=True)
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,jobs()))
