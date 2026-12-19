from search import make,np
from cert import nodes,weights,certify
from scipy.integrate import solve_ivp
from math import factorial
from csv import writer

def deriv(q):
    return sum((k-1)*q**k/factorial(2*k) for k in range(2,16))
alpha=deriv(2)/deriv(1)
def g(q,w):
    return sum(w**(k-1)*q**k/factorial(2*k) for k in range(1,16))
def trial(M,s,z,rtol):
    m=M[1:,0];H=M[1:,1:]; n=len(m)
    def rhs(t,X):
        y=X[:n]
        return np.r_[X[n:],-(1+y)*(z*m+s*(H@(y+y*y/2)))]
    sol=solve_ivp(rhs,(0,1),np.zeros(2*n),method='DOP853',rtol=rtol,atol=rtol/100)
    assert sol.success
    y=sol.y[:n,-1]
    x=(1+2*z/s)**.5
    force=x*(M[0,0]*z/s+m@(y+y*y/2))
    return x,force,force/x-M[0,0]*z/s

def run(M,name,rtol,f):
    w=-8*M[1:,0]; d=round(8*M[0,0])
    p=np.linalg.norm((d*np.eye(len(M))-8*M)@np.r_[0,w])**2
    b=(w*w)@((w-1)**2)
    true=(w*w)@(g(2,w)-alpha*g(1,w))-d*(g(2,1)-alpha*g(1,1))
    score=0; noise=0
    for z,a in [(2,-alpha),(4,1)]:
        for s,c in zip(nodes,weights):
            x,F,L=trial(M,float(s),z,rtol)
            f.writerow([len(M),name,rtol,z,float(s),x,F,L])
            coeff=-32*a*float(c)
            score+=coeff*L
            noise+=abs(coeff)*9e-10
    score-=d*(g(2,1)-alpha*g(1,1))
    print(len(M),name,rtol,'p',p,'B',b,'exact',true,'estimate',score,'error',score-true,'worst noise',noise)
    assert abs(score-true)<1e-7
    assert (score+noise<1.75e-6 if name=='native' else score-noise>1.75e-6)

if __name__=='__main__':
    certify()
    with open('runs.csv','w') as fp:
        f=writer(fp); f.writerow(['N','label','rtol','z','s','clamp','force','residual'])
        for nw in [1,5]:
            for name,M in zip(['native','abelian'],make(nw)):
                for rtol in [1e-10,2e-13]:run(M,name,rtol,f)
