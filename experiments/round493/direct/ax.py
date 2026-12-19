import numpy as np
from scipy.interpolate import CubicSpline
from concurrent.futures import ThreadPoolExecutor
import subprocess

def run(job):
 w,v,h,dt,method=job
 nr=round(100/h)+1
 nz=2*round(120/h)+1
 z=(np.arange(nz)-nz//2)*h
 g=1/np.sqrt(1-v*v)
 H=np.memmap('hist%s.bin'%w,dtype='float64',mode='r',shape=(401,2,462,25))
 # convert stored r(X-1) and rP to fields, extrapolate regular even center
 X=np.zeros((2,nr,nz,25))
 for j,Z in enumerate(z):
    T=100-g*v*Z if method=="boost" else 100.
    k=int(T*2)
    y=np.array(H[k-1:k+3])/np.maximum(1e-8,np.arange(462)*.5)[None,None,:,None]
    y[:,:,0]=(4*y[:,:,1]-y[:,:,2])/3
    vals=CubicSpline(np.arange(k-1,k+3)*.5,y,axis=0)(T)
    r=np.hypot(g*Z if method=="boost" else Z,np.arange(nr)*h)
    s=CubicSpline(np.arange(462)*.5,vals,axis=1,bc_type=('clamped','natural'))
    X[:, :,j]=s(r)
    if method=="boost":X[1,:,j]=g*(X[1,:,j]-v*s(r,1)[0]*g*Z/np.maximum(r[:,None],1.e-10))
    else:
        # central k_z=2 amplitude gets exp(−i k z) in the measured positive-frequency convention
        if method=="velocity":X[1,:,j]=g*X[1,:,j]-v*s(r,1)[0]*Z/np.maximum(r[:,None],1.e-10)
        q=X[:,:,j].reshape(2,nr,5,5)
        Y=np.fft.fft(q,axis=-1)
        Y*=np.exp(1j*w*g*v*Z*np.array([0,-2,1,-1,2]))
        X[:,:,j]=np.fft.ifft(Y,axis=-1).real.reshape(2,nr,25)
 raw=subprocess.check_output(['./ax',*map(str,(h,dt,nr,nz))],input=X.tobytes())
 x=np.frombuffer(raw,dtype=float).reshape(121,nz,5,5)
 W=x@np.exp(4j*np.pi*np.arange(5)/5)
 np.savez_compressed('axis_'+'_'.join(map(str,job))+'.npz',z=z,W=W)
 print(job,flush=True)
def jobs():
 for h,dt in [(1,.1),(1,.05),(1,.025),(.75,.025),(.5,.025)]:
    for w in (.394591845,.407):
        for v in (0,.3,.5):
            for method in (['boost','kick'] if v else ['boost']):
                yield w,v,h,dt,method
if __name__=='__main__':
 subprocess.run('g++ -std=c++17 -O3 -ffast-math ax.cpp -o ax',shell=True,check=True)
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,jobs()))
