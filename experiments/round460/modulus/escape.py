from common import *
from scipy.linalg import solve_banded
def harmonic(p,a,h=.025,L=80,R=3.2,w=.95):
    m,u,H=system(p,a)
    r=np.arange(1,round(L/h)+1)*h
    X=[np.ones((p,len(r))),u[:,None]*np.exp(-.5*(r/R)**2)]
    Z=[None,2*X[1]]
    for n in range(2,nstar(p,a)+1):
        k=n*a%p
        src=sum(X[i]*X[n-i] for i in range(1,n))
        S=.5*(H[k]@src+sum(X[i]*(H[(n-i)*a%p]@Z[n-i]) for i in range(1,n)))
        ev,V=np.linalg.eigh(H[k])
        Y=V.T@(-r*S)
        Om=n*w
        q=np.sqrt(Om**2-ev+0j)
        d=2*np.arcsin(h*q/2)
        P=np.zeros(p)
        B=np.zeros_like(Y,dtype=complex)
        for j,ang in enumerate(d):
            M=np.ones((3,len(r)),complex)*(-1/h**2)
            M[1]=2/h**2+ev[j]-Om**2
            M[1,-1]-=np.exp(1j*ang)/h**2
            B[j]=solve_banded((1,1),M,Y[j])
            P[j]=8*np.pi/p*Om*abs(B[j,-1])**2*np.sin(ang).real/h
        W=8*np.pi/p*Om*np.sum((Y.conj()*B).imag)*h
        if abs(W-P.sum())>1.e-7*max(P.sum(),1.e-10):
            print('flux-warning',p,a,n,W,P.sum())
        X.append(V@(B/r))
        Z.append(src+2*X[n])
        yield n,signed(p,k),np.sqrt(ev),P,q.real
if __name__=='__main__':
    for p,a in cases():
        m,u,H=system(p,a)
        gaps=np.array([np.sqrt(np.linalg.eigvalsh(H[k])[0]) for k in range(1,p//2+1)])
        print('p a n* mass peak/RMS gaps min m/q',p,a,nstar(p,a),'%.6f %.3f'%(m,u.max()),np.round(gaps,5),'%.6f'%min(gaps/np.arange(1,len(gaps)+1)))
        for h,L,R,w in [(.05,80,3.2,.95),(.025,80,3.2,.95),(.0125,80,3.2,.95),(.025,160,3.2,.95),(.025,320,3.2,.95),(.025,80,2,.95),(.025,80,5,.95),(.025,80,3.2,.90),(.025,80,3.2,.99)]:
            print('h,L,R,w',h,L,R,w)
            for n,k,g,P,q in harmonic(p,a,h,L,R,w):
                j=np.argmax(P)
                print('n k open Pcoeff dominant index gap q share',n,k,(q>0).sum(),'%.7g'%P.sum(),j,'%.6g %.6g %.5g'%(g[j],q[j],P[j]/P.sum()))
                if h==.0125 and n==2:print('2nd gaps',g,'Pcoeff',P)
