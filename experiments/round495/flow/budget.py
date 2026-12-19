from flow import *
import sys
sys.path.insert(0,'../../round484/cone')
from symmetry import graph
def full():
    W=weights()
    N=625
    n=N*np.array([1,2,2])/5
    S=2*N*.75
    norm=np.einsum('ijkl,i->',W,n)
    trace2=1.5**2*N
    print('S, norm², partial trace², −Sprime',S,norm,trace2,loop*(trace2+2*norm))
    print('linearized exponent budget',S*loop/(12*min(n)))
    Smax=1.1**3*S/(2*loop)
    # crude 1/c_min^9 bound on product of G kernels
    print('finite budget',Smax,min(n),Smax/min(n)*loop**2/6/.9**9)
    print('flat derivative',-loop*12*(13125/32)/N**2)
def reduced(N=25):
    V,M=graph(N)
    # real Fourier basis of central Z5
    axes=[]; tags=[]
    for f in V[V[:,2]==0]:
        select=np.all(V[:,[0,1,3]]==f[[0,1,3]],axis=1)
        for k in range(3):
            for fun in ([np.cos] if k==0 else [np.sin,np.cos]):
                a=fun(2*np.pi*k*V[:,2]/5)*select
                axes.append(a/np.linalg.norm(a))
                tags.append(k)
    U=np.array(axes)
    tags=np.array(tags)
    A=np.einsum('ai,bi,ij,cj,dj->abcd',U,U,M,U,U,optimize=True)
    T=A+A.transpose(0,2,1,3)+A.transpose(0,2,3,1)
    t=np.where(tags==1,-1.,1.)
    T*=.5*(1+np.einsum('i,j,k,l->ijkl',t,t,t,t))
    z=np.ones(N)/np.sqrt(N)
    z=U@z
    def beta(T,C):
        D=(C[:,None]*C[None,:]*(C[:,None]+C[None,:]))**(-.5)*np.sqrt(2)
        B=(T*D).reshape(N*N,N*N)
        R=(B@B.T).reshape(T.shape)
        return -loop*(R+R.transpose(0,2,1,3)+R.transpose(0,2,3,1))
    def speed(T,C):
        # direct sum over independent leg speeds, retaining diagonal elements only
        x,w=angles(20)
        G=1/((1+(C[:,None]**2-1)*x)*C[:,None])
        z=np.einsum('ijkl,jm,km,lm->im',T*T,G,G,G,optimize=True)
        return loop**2*2/3*(z@(w*(1-x)/3)-C*C*(z@(w*x)))
    def S(T):return np.einsum('iijj',T)
    def flat(T):return np.einsum('ijkl,i,j,k,l',T,z,z,z,z,optimize=True)
    for c in [[1.,1.,1.],[1.,.9,1.1]]:
        P=T.copy()
        C=np.array(c)[tags]
        b=beta(T,C)
        print('reduced c',c,'S',S(T),'flat',flat(T),'derivative',flat(b),'drift range',speed(T,C).min(),speed(T,C).max())
        if c[1]==1.:
            assert abs(S(b)+loop*(np.sum(np.einsum('iijk->jk',T)**2)+2*np.sum(T*T)))<1e-10
            assert abs(flat(b)+12*loop*np.sum(M*M)/N**2)<1e-10
        for i in range(5):
            P+=.1*beta(P+.05*beta(P,C),C)
            print('formal l',round(.1*(i+1),2),'S',S(P),'flat',flat(P))
if __name__=='__main__':
    full()
    reduced()
