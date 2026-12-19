from open_cert import Q,certify,certify_open,g,nodes,weights
from search import make,np
from scipy.integrate import solve_ivp
from csv import writer

def trial(M,s,z):
    x=(1+2*z/s)**.5
    d=M[0,0];m=M[1:,0];H=M[1:,1:]
    F=x*d*z/s;n=len(M)
    def raw(t,X):
        a=-.5*X[:n]*(M@(X[:n]**2))
        a[0]+=F
        return np.r_[X[n:],a]
    def scaled(t,X):
        e=X[0]; y=X[1:n]
        p=y+y*y/2
        b=(z+s/2)*(2*s*e+s*s*e*e)
        a=-(1+y)*(m*(z+b)+s*(H@p))
        u=-(1+s*e)*(m@p)-d*((3*z+s)*e+(z+s/2)*(3*s*e*e+s*s*e**3))
        return np.r_[X[n:],u,a]
    eta=[]
    for rhs,t,X in [(raw,s**.5,np.r_[x,np.ones(n-1),np.zeros(n)]),(scaled,1,np.zeros(2*n))]:
        sol=solve_ivp(rhs,(0,t),X,method='DOP853',rtol=8e-14,atol=1e-16)
        assert sol.success
        v=sol.y[0,-1]
        if rhs==raw:
            end=v
            v=(v-x)/(s*x)
        eta.append(v)
    return x,F,end,*eta

def run(M,name,alpha,f):
    w=-8*M[1:,0]; D=round(8*M[0,0]);d=Q(D,8)
    def G(z,w):
        return sum(float(g(d,k,z))*w**(k-1) for k in range(1,12))
    ref=D*(G(4,1)-alpha*G(2,1))
    true=(w*w)@(G(4,w)-alpha*G(2,w))-ref
    score=np.array([-ref,-ref]); noise=0; err=0
    for z,a in [(2,-alpha),(4,1)]:
        for s,c in zip(nodes,weights):
            x,F,end,v,e=trial(M,float(s),z)
            f.writerow([len(M),name,z,float(s),x,F,end,v,e])
            coeff=32*a*float(c)
            score+=coeff*np.array([v,e])
            noise+=abs(coeff)*8e-12
            err=max(err,abs(v-e)*x*float(s))
    print(len(M),name,'exact',true,'raw scaled',score,'error',score-true,'worst noise',noise,'endpoint mismatch',err)
    assert np.max(abs(score-true))<1e-9
    assert np.all(score+noise<3e-8 if name=='native' else score-noise>3e-8)

if __name__=='__main__':
    certify()
    with open('open.csv','w') as fp:
        f=writer(fp); f.writerow(['N','label','z','s','initial','force','end','eta_raw','eta_scaled'])
        for nw in [1,5]:
            alpha=certify_open(Q(1,2) if nw==1 else Q(3,4))
            for name,M in zip(['native','abelian'],make(nw)):
                run(M,name,alpha,f)
