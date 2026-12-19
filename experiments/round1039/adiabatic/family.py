import sys,numpy as np
sys.path.insert(0,'../../round486/mixed')
from mixed import n,weights,lookup,M,lap,kernel,sp,unpack
from scipy.interpolate import CubicSpline
paths={'W':'494/moving/rawm0.407','M':'494/moving/rawm0.394591845','P':'494/moving/rawm0.394591845','412':'486/mixed/rawm0.412','414':'486/mixed/rawm0.414'}
def load(q):
    z=np.load('../../round'+paths[q]+'_0.5_500.0_4_'+str(int(q=='P'))+'.npz')
    return z['r'],z['A'],float(z['w'])
def response(q):
    r,A,w=load(q)
    h=r[1]-r[0];N=4;d=(2*N+1)*n
    G=lap(r,w,h,N,A[-1,0].mean())
    pin=round(5/h)*d+2*n
    Jg=sp.csc_matrix(([1.],([pin],[pin])),shape=G.shape)
    F,_,D=kernel(A,True)
    H=sp.bsr_matrix((D,np.arange(len(r)),np.arange(len(r)+1)),shape=G.shape)
    B=(G+Jg+H).tocsc()
    rr=np.repeat(r,d)
    X=A.copy();X[:,0]-=1
    y=X.ravel()*rr
    err=np.max(abs((G+Jg)@y/rr+F.ravel()))
    step=1e-7
    dlap=lambda s,t:lap(r,w+s,h,N,A[-1,0].mean()+t)
    rhs=(dlap(-step,0)-dlap(step,0))@y/(2*step)
    edge=(dlap(0,-step)-dlap(0,step))@y/(2*step)
    V=sp.linalg.spsolve(B,np.stack([rhs,edge],1),permc_spec='NATURAL')/rr[:,None]
    v,e=V.T.reshape(2,*A.shape)
    dv=v+e*v[-1,0].mean()/(1-e[-1,0].mean())
    def central(a):
        return CubicSpline(np.r_[-r[:3][::-1],r[:4]],np.concatenate([a[:3][::-1],a[:4]]))(0)
    def p(a):
        v=unpack(central(a)[None])
        # average over carrier phase includes j=-4 alias in the k=2 Fourier bin
        return np.linalg.norm((v[1]+v[-4]*np.exp(2j*np.pi*np.arange(32)/32)[:,None])[:,lookup],axis=1).mean()/v[0][0,lookup].mean()
    dp=(p(A+dv*step)-p(A-dv*step))/(2*step)
    return [w,p(A),dp,1/(w*dp),err, v[-1,0].mean()]
if __name__=='__main__':
    for q in paths:
        a=response(q)
        print(q,*a,flush=True)
