import numpy as np
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import spsolve
from scipy.linalg import block_diag
from radial import Grid,M,B,C,D,m,newton,blockdiag
from math import pi
mu,W=np.linalg.eigh(D)
basis=block_diag(W,W)
def sources(Y,u):
    return np.hstack((Y*(u*u@D)/4+u*((Y*u)@C)/2,u*(u*u@D)/(4*np.sqrt(2))))
def hess(Y,u):
    H=np.zeros((len(Y),10,10))
    A={0:Y,1:u/np.sqrt(2),-1:u/np.sqrt(2)}
    for i in [2,3]:
        for j in [2,3]:
            d=i-j
            K=np.zeros((len(Y),5,5))
            for t in A:
                if d-t not in A:continue
                x,y=A[d-t],A[t]
                K+=x[:,:,None]*M(2*(j+t))*y[:,None,:]
                K[:,range(5),range(5)]+=(x*y)@M(2*d)/2
            H[:,5*i-10:5*i-5,5*j-10:5*j-5]=K
    return H
def power(G,state,vac=False):
    h,n=G.h,G.n
    r=G.r[:,None]
    Y,u,w=state['Y'],state['u'],state['w']
    s=sources(Y,u)@basis
    om=w*np.repeat([2.,3.],5)
    mu10=np.tile(mu,2)
    q2=om**2-mu10
    k=np.sqrt(q2+0j)
    K=np.zeros((n,10,10))
    if not vac:K=basis.T@hess(Y,u)@basis-np.diag(mu10)
    # midpoint radial FD applied to h=r*f. Odd ghost on left, local outgoing plane wave on right.
    kR=np.sqrt(q2-K[-1].diagonal()+0j)
    if np.any((q2<=0)&(kR.real>0)):
        import sys
        print("WARNING: closed asymptotic channel locally open at edge, reject",G.R,w,file=sys.stderr)
    z=np.exp(2j*np.arcsin(kR*h/2))
    T=diags([-1.,2.,-1.],[-1,0,1],shape=(n,n),format='csr')/h**2
    T[0,0]+=1/h**2
    A=kron(T,eye(10))+blockdiag(K-np.diag(q2))-diags(np.r_[np.zeros(10*(n-1)),z/h**2])
    y=spsolve(A.tocsc(),(-s*r).ravel()).reshape(n,10)
    flux=z.imag*abs(y[-1])**2/h
    work=-(y.imag*s*r).sum()*h
    P=8*pi/5*om*flux
    # Free radial transform uses continuum dispersion
    F=(s*r*r*np.sinc(k.real*r/pi)).sum(axis=0)*h
    P0=8*pi/5*om*k.real*F**2
    return P,P0,abs(flux.sum()-work)/max(abs(work),1e-30),k.real,y
def run(R,h,ws):
    G=Grid(3,R,h)
    d=np.load('sol1.0.npz')
    Y,u=[np.array([np.interp(G.r,d['r'],a) for a in d[key]]).T for key in ['Y','u']]
    prev=d['w']
    for w in ws:
        scale=np.sqrt((m-w)/(m-prev))
        if scale<1:
            Y,u=[np.array([np.interp(G.r*scale,G.r,a) for a in arr.T]).T for arr in (Y,u)]
            Y,u=1+(Y-1)*scale**2,u*scale**2
        state=newton(G,Y,u,w=w,tol=2e-11)
        if state is None or abs(state['u']).max()<1e-5:raise ValueError(w)
        Y,u,prev=state['Y'],state['u'],w
        P,P0,err,k,y=power(G,state)
        Pv=power(G,state,True)[0]
        print(*(f'{v:.10g}' for v in [R,h,w,state['J'],state['E'],k[0]/np.sqrt(m*m-w*w),P0.sum(),Pv.sum(),P.sum(),err,*P]),flush=True)
if __name__=='__main__':
    import sys
    R,h=map(float,sys.argv[1:])
    w0=float(np.load('sol1.0.npz')['w'])
    print('R h w J E kappaRatio born vacFD dressed err',*['P'+str(i)+str(j) for i in (2,3) for j in range(5)])
    run(R,h,[w0,.385336,.375,.365,.355,.345,.335,.325,.315,.305,.295,.285,.275,.27,.26,.25,.24,.23,.2277,.22,.21,.20])
    run(R,h,[.398,.401,.404,.407,.409,.411,.412,.413,.414])
