import numpy as np,ctypes as ct
from concurrent.futures import ThreadPoolExecutor
from time import time
lib=ct.CDLL('./response.so')
lib.run.argtypes=[ct.c_void_p]*2+[ct.c_int]*3+[ct.c_void_p]*5
lib.run.restype=None
basis=np.load('basis.npz')
args=[np.ascontiguousarray(basis[k]) for k in ('S','nb','terms','C')]
rng=np.random.default_rng(480)
truth=rng.normal(size=31);truth*=.01/np.linalg.norm(truth)
src=np.zeros((10,625))
for j,(a,b) in enumerate(zip([.25,-.25,.125,-.125],[125,1,126,150])):
    src[j,0]=a
    src[j+4,0]=.8*a; src[j+4,b]=.6*a
x,y,z,w=np.indices((5,)*4).reshape(4,-1)*2*np.pi/5
src[8]=.04*np.cos(2*z+.43)*(1+.2*np.cos(x))
src[9]=.025*(np.cos(z+x)+np.sin(y+2*w+.1))
def sim(i,theta,rate=32,tangent=False):
    theta=np.ascontiguousarray(theta)
    t=8 if i>=8 else 16
    out=np.empty((t*2,625,32 if tangent else 1))
    lib.run(src[i].ctypes.data,theta.ctypes.data,t*rate,rate,int(tangent),*[v.ctypes.data for v in args],out.ctypes.data)
    assert np.isfinite(out).all()
    return out
pool=ThreadPoolExecutor(12)
def response(ids,theta,tangent=False,rate=32):
    return np.stack(list(pool.map(lambda i:sim(i,theta,rate,tangent),ids)))
if __name__=='__main__':
    t=time()
    for rate in (16,32):
        for name,ids in [('train',range(8)),('waves',range(8,10))]:
            f0=response(ids,truth*0,True,rate)
            f=response(ids,truth,False,rate)[...,0]
            print(rate,name,'delta rms',np.std(f-f0[...,0]),'time',time()-t,flush=True)
            np.savez(name+str(rate)+'.npz',ref=f0[...,0],J=f0[...,1:],actual=f)
