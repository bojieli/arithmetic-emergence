from exact import *
from scipy.sparse.linalg import cg,LinearOperator
def test(p,q,h,m,v,e):
    n=len(p);D=np.stack(np.meshgrid(p,q,indexing='ij'))
    b=T[D]
    def grad(x):return np.array([np.roll(x,-1,i)-x for i in [0,1]])
    def div(x):return sum(np.roll(y,1,i)-y for i,y in enumerate(x))
    def op(x):
        X=x.reshape(n,n,N)
        return (div(b*grad(X))+h*h*(X@M-m*X)).ravel()
    a=e[:,None,None,None]*v
    r=-div(a*b).ravel()
    z,err=cg(LinearOperator((len(r),len(r)),matvec=op,dtype=float),r,rtol=1e-10,maxiter=600)
    assert not err
    z=z.reshape(n,n,N)
    return (np.sum(b*(a+grad(z))**2)+h*h*np.sum(z*(z@M-m*z)))/n**2
p=np.array([0,5,10,113,108,9,30,25])
rng=np.random.default_rng(842)
for h in [.04,.25]:
    for r in [0,8]:
        q=moves[p,r]
        for m,v in [(0,U[:,:1]),(mu,V)]:
            X=operator(T[p],h,m,v)
            Y=operator(T[q],h,m,v)
            errors=[]
            for theta in [.12,np.pi/4,1.34]:
                e=np.array([np.cos(theta),np.sin(theta)])
                g=rng.normal(size=v.shape[1]);g/=np.linalg.norm(g)
                calc=g@(X*e[0]**2+Y*e[1]**2)@g
                observed=test(p,q,h,m,v@g,e)
                errors.append(abs(calc-observed))
            print(h,r,m,'max difference',max(errors))
            assert max(errors)<1e-8
