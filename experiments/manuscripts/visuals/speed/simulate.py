from pathlib import Path
import tempfile, sys, ctypes as ct, subprocess
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[2]/'round718/mixing'))
from cell import G,indices,steps,b,speeds
N=17700
center=3200
width=435
frames=97
stride=140
dt=.6
c=1/np.sqrt(np.mean(1/b))
def rotor():
    v=np.zeros(125,dtype=int)
    step=indices([steps['X'],steps['Y']])
    p=0
    seq=[]
    for i in range(N):
        seq.append(p)
        arrow=1-int(v[p]).bit_count()%2
        v[p]+=1
        p=step[arrow,p]
    return b[indices(G)[seq]]
def generate():
    table=rotor()
    j,k=[np.where(table[0]==s**2)[0][0]for s in (.45,1.45)]
    labels=['slow','fast',f'label {j}',f'label {k}']
    chains=[np.full(N,.45**2),np.full(N,1.45**2),table[:,j],table[:,k]]
    speeds=[.45,1.45,c,c]
    u=np.zeros((4,frames,N))
    time=np.arange(frames)*stride*dt
    with tempfile.TemporaryDirectory()as tmp:
        lib=Path(tmp)/'evolve.so'
        subprocess.run(['cc','-O3','-shared','-fPIC',str(here/'evolve.c'),'-o',str(lib)],check=True)
        f=ct.CDLL(str(lib)).evolve
        buf=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
        f.argtypes=[ct.c_int]*3+[ct.c_double]*4+[buf,buf]
        f.restype=None
        print('speed from table',c)
        for i,(chain,v) in enumerate(zip(chains,speeds)):
            f(N,frames,stride,dt,v,center,width,np.ascontiguousarray(chain),u[i])
            # Subsampled output in the illustration, full arrays for measurements.
            x=np.arange(N)
            ref=np.exp(-.5*((x[None,:]-center-v*time[:,None])/width)**2)
            z=u[i]**2
            pos=(z@x)/z.sum(axis=1)
            print(labels[i],'peak',np.argmax(z[-1]),'centroid',pos[-1],'speed', (pos[-1]-center)/time[-1], 'L2 shape error max',max(np.linalg.norm(u[i]-ref,axis=1)/np.linalg.norm(ref,axis=1)))
            if i>1:
                r=np.empty_like(u[i])
                f(N,frames,2*stride,dt/2,v,center,width,np.ascontiguousarray(chain),r)
                print('time refinement max',abs(u[i]-r).max())
    return u,labels,time,chains
if __name__=='__main__':generate()
