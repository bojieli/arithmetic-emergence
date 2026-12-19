import mixed as M
import numpy as np,scipy.sparse as sp,sys
from scipy.interpolate import CubicSpline
h,R,N,sgn=map(float,sys.argv[1:5]);N=int(N)
tag=f'br{h}_{R}_{N}_{sgn}'
data=np.load('cross0.396_0.5.npz')
seed=np.load('oddseed0.5.npz')
r=np.arange(h/2,R,h)
def interp(z):return CubicSpline(np.r_[-data['r'][0],data['r']],np.concatenate([z[:1],z]),axis=0)(r)
v=interp(seed['v'][:,:2*N+1])
A=interp(data['A'][:,:2*N+1, M.lookup])
if N>4:
    v,A=[np.pad(z,((0,0),(0,2*N-8),(0,0))) for z in [v,A]]
M.n=25;M.sub=M.lookup=np.arange(25);M.weights=np.ones(25)
d=25*(2*N+1);L=len(r);rr=np.repeat(r,d)
pin=round(5/h)*d+50
p=sp.csc_matrix(([1.],([pin],[pin])),shape=(L*d,L*d))
F=np.repeat([0]+[j for j in range(1,N+1) for _ in range(2)],25)
c=np.zeros_like(v)
c[:,1:3]=v[:,1:3]*r[:,None,None]
c=c.ravel()/np.linalg.norm(c)
scale=np.linalg.norm(A[:,1:3]*r[:,None,None])
def solver(A,w,z):
    for it in range(18):
        Op=M.lap(r,w,h,N,A[-1,0].mean())+p
        f,_,B=M.kernel(A,True)
        y=A.copy();y[:,0]-=1
        ar=y.ravel()*rr
        b=Op@ar+f.ravel()*rr
        target=c@ar-z*scale
        err=np.max(np.abs(b/rr))
        print('step',z,it,w,err,target,flush=True)
        if err<1e-10 and abs(target)<1e-9:return A,w
        H=sp.bsr_matrix((B,np.arange(L),np.arange(L+1)),shape=Op.shape)
        J=Op+H
        del H,B
        dw=-np.tile(2*w*F**2,L)*ar
        Q=sp.linalg.spsolve(J.tocsc(),np.stack([-b,-dw],axis=1),permc_spec='NATURAL')
        t=(-target-c@Q[:,0])/(c@Q[:,1])
        step=((Q[:,0]+t*Q[:,1])/rr).reshape(A.shape)
        A+=step
        w+=t
    raise RuntimeError
w=.396
A+=sgn*.02*scale*v
for g in [.02,.05,.1,.15,.2,.25,.3]:
    A,w=solver(A,w,g*sgn)
    odd=(A-A[:,:,M.inv])*.5
    norm=lambda a:np.linalg.norm(a[:,1:3]*r[:,None,None])
    print('sol',g,w,norm(odd)/norm(A),A.ravel()[pin],flush=True)
    np.savez_compressed(tag+'_'+str(g)+'.npz',r=r,w=w,A=A)
