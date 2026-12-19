"""Bound any ordered sample schedule on an archive with restricted gaps."""
from study import *
from scipy.integrate import cumulative_trapezoid as integ
def guarantee(r,q,name,limit):
    a,x=load(r,q,name,1)
    p=phase(x)
    A,v=lookup(build_table(a),p).T
    h=np.linalg.norm(x.reshape(-1,25,5)@carrier,axis=1)/(1+x.mean(1))-v
    H=.046e6*integ(h,A,initial=0)
    E=np.zeros((len(A),2));dp=np.zeros(len(A))
    for j in range(1,len(A)):
        i=np.arange(max(j-2,0),j)
        assert all((p[j]-p[i])<np.pi)
        B=E[i]+(.046e6*(A[j]-A[i])*(h[j]+h[i])/2-H[j]+H[i])[:,None]
        E[j]=np.min(B[:,0]),np.max(B[:,1])
        dp[j]=np.max(dp[i])+np.max(abs(E[j]))**2-limit**2
    assert dp[-1]-limit**2<0
    assert np.diff(p,2).size and np.min(p[2:]-p[:-2])>0.65
    rhs=0.;sq=np.max(abs(E),axis=1)**2
    for _ in range(32):
        sums=np.zeros(len(sq));counts=np.ones(len(sq))
        for j in range(1,len(sq)):
            k=j-1 if j==1 or sums[j-1]-rhs*counts[j-1]>=sums[j-2]-rhs*counts[j-2]else j-2
            sums[j]=sums[k]+sq[j];counts[j]=counts[k]+1
        new=sums[-1]/counts[-1]
        if new==rhs:break
        rhs=new
    assert abs(sums[-1]-rhs*counts[-1])<1e-6
    return np.max(abs(E)),dp[-1]-limit**2,np.min(p[2:]-p[:-2]),np.sqrt(rhs)
for r in cases:
    for name in (['high']if r==970 else ['high','low']):
        for q in 'lmp':
            print(r,name,q,*guarantee(r,q,name,10))
