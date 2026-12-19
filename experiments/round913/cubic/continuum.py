import numpy as np
H=1/np.mean(np.array([.45,.65,.9,1.1,1.45])**-2)
A=np.mean(np.array([.45,.65,.9,1.1,1.45])**2)
def work(n,d,dual):
    # orthonormal functions 1, sqrt2 cos k, sqrt2 sin k. S_{k,l} = <sin k, cos l>, k=0 zero placeholder
    x=np.arange(n+1,dtype=float);k=x[:,None];l=x[None,:]
    def sine(x):
        y=np.zeros_like(x)
        m=x%2==1
        y[m]=2/(np.pi*x[m])
        return y
    S=sine(k-l)+sine(k+l);S[:,0]/=np.sqrt(2)
    # structural zero for k=0 enforced
    masks=[];signs=[];unit=[]
    grid=np.meshgrid(*([x]*d),indexing='ij')
    norm=np.sqrt(sum(j**2 for j in grid))
    norm[norm==0]=1
    # gradient of sin x cos y cos z. x component cos cos cos, y sin sin cos, etc.
    signs=[tuple((a==i)^(a==0)for a in range(d))for i in range(d)]
    masks=[np.logical_and.reduce([(grid[j]>0 if m else np.ones_like(norm,bool)) for j,m in enumerate(modes)]) for modes in signs]
    unit=[grid[i]/norm*(1 if i==0 else -1)for i in range(d)]
    masks=np.stack(masks)
    unit=np.stack(unit);unit[:,grid[0]==0]=0
    def project(z):
        z=z*masks
        grad=unit*np.sum(z*unit,axis=0)
        return z-grad if dual else grad
    def apply(z):
        # block projection of constant D or inverse in vector basis
        a,b=(1/A,1/H) if dual else (A,H)
        y=(a+(b-a)/d)*z
        for i in range(d):
            for j in range(d):
                if i==j:continue
                v=z[j]
                for ax in (i,j):
                    Q=S if signs[i][ax] else S.T
                    v=np.moveaxis(Q@np.moveaxis(v,ax,-1)[...,None],-2,ax)[...,0]
                y[i]+=(b-a)/d*v
        return y
    e=np.zeros((d,)+(n+1,)*d);e.flat[0]=1
    # primal trial e + u ; dual flux trial u.
    u=np.zeros_like(e)
    b=project(e if dual else -apply(e))
    r=b.copy();p=r.copy()
    cost=lambda y:np.sum(y*y)
    old=cost(r)
    for j in range(24):
        hp=project(apply(p))
        a=old/np.sum(p*hp)
        u+=a*p
        r-=a*hp
        new=cost(r)
        if new<1e-22:break
        p=r+(new/old)*p;old=new
    assert cost(project(u)-u)<1e-20
    return 2*u.flat[0]-np.sum(u*apply(u)) if dual else np.sum((e+u)*apply(e+u))
if __name__=='__main__':
 for d,cut in [(2,[2,4,8,16,32,64,128]),(3,[2,4,8,16,24,32,48])]:
    print('dimension',d,'A H',A,H,'arithmetic harmonic and determinant K',(H+(d-1)*A)/d,d/(1/H+(d-1)/A),(H*A**(d-1))**(1/d))
    for n in cut:
        L=work(n,d,True);U=work(n,d,False)
        assert L<=U
        if d==2:assert L<np.sqrt(A*H)<U
        print(d,n,L,U,np.sqrt(L),np.sqrt(U),flush=True)
