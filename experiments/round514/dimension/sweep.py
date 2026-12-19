import numpy as np
from subprocess import run
from io import StringIO
from multiprocessing.pool import ThreadPool
def solve(d,k,q,h,dt,A,eps=0):
    x=np.arange(5)
    z=np.roll(np.eye(5),1,axis=1)
    M=(np.diag(4-2*np.cos(2*np.pi*k*x/5))-z-z.T)/8
    E,V=np.linalg.eigh(M)
    vals=[np.sqrt(E[0]),*(V[:,0]*np.sqrt(5)*np.sign(V[0,0]))]
    cmd=list(map(str,['./clock',d,k,q,h,dt,A,eps]))
    t=run(cmd,input=' '.join(map(str,vals))+'\n',text=True,check=True,capture_output=True)
    return np.loadtxt(StringIO(t.stdout)),float(t.stderr)
def trial(item):
    d,k,q=item
    A=.025
    results={}
    for h,dt in [(.8,.04),(.4,.04),(.4,.02),(.2,.02),(.2,.01),(.2,.005)]:
        y,err=solve(d,k,q,h,dt,A)
        assert np.isfinite(y).all() and y[:,3].min()>1.e-4
        results[f'{h}_{dt}']=y
        t,c,s,amp,w,pred,df,F=y.T
        sel=t>=4
        norm=lambda f:np.linalg.norm(f[sel])
        field=norm(df)/norm(F)
        rel=norm(w-pred)/norm(pred)
        ratio=w[sel]@pred[sel]/norm(pred)**2
        out=[d,k,q,h,dt,A,min(amp),err,field,rel,ratio,ratio/((d-1)/2),ratio/((d-1)*(q-2)/4)]
        if h==.4 and dt==.02:
            for eps in [2e-6,1e-6]:
                vp=solve(d,k,q,h,dt,A,eps)[0]
                vm=solve(d,k,q,h,dt,A,-eps)[0]
                dc=np.angle((vp[:,1]+1j*vp[:,2])/(vm[:,1]+1j*vm[:,2]))/(2*eps)
                out.append(norm(dc-w)/norm(pred))
                results['fd'+str(eps)]=dc
        print(' '.join('%.10g'%x for x in out),flush=True)
    np.savez_compressed(f'd{d}_k{k}_q{q:.4f}.npz',**results)
jobs=[(d,k,q) for d in [2,3,4,5] for k in [1,2] for q in sorted({4,6,2*(d+1)/(d-1)})]
print('d k q h dt A minamp jacerr field phase gain gain/Hfield gain/Hmass [fd2 fd1]',flush=True)
with ThreadPool(4) as pool:pool.map(trial,jobs)
