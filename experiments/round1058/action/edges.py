from arithmetic import *
def edge(q,n,tau=450,h=92,j=1,dt=.0625):
    i=np.arange(961)-tau
    s=np.abs(i)<h
    w=np.pi/(2*h)
    a=np.cos(w*i[s])
    def num(x):return (x[s]@((12*a*a-16*a**4)*w*w))
    def den(g):return g[s]@(a**4)
    def comp(x):return num(x)/den(profile(960)[0])
    x0=raw(q,960,.008,j)[0]
    xf=finite(q,960,j,dt)[0]
    p0,pf=comp(x0),comp(xf)
    if n==947:return np.r_[p0,pf,p0/pf]
    e=[]
    for law in ['plus','minus']:
        x,_=state(n,q,law)
        m=wave(n,law)
        u=savgol_filter(x,45,4)
        ids=np.nonzero(np.isin([-16,-8,-4,-2,-1,0,1,2,4,8,16],np.arange(-2,3)*2))[0]
        a0=np.polynomial.polynomial.polyfit(np.arange(-2,3)*2,m[:,ids].T,4)
        grad=c*sum(j*a0[j]*(u*c)**(j-1)for j in range(1,5))
        e.append([num(x),-den(grad)])
    o=.5*(np.array(e[0])-e[1]);p=o[0]/o[1]
    return np.r_[p,p0,pf,p/pf,p/p0]
if __name__=='__main__':
    np.set_printoptions(precision=6)
    for q in 'lmp':
        for h in [65,92,120,160,185]:
            z=np.array([edge(q,998,t,h) for t in [238,446,655]])
            print(q,h,'arithmetic p, R947 p, finite p, arithmetic/finite, arithmetic/R947',z)
    for q in 'lp':
        z,_=estimate(998,q)
        b,_=estimate(1006,q)
        D=b-z
        print(q,'joint even condition',np.linalg.cond(np.stack([D[1,:2],b[1,:2]])))
        for k in [2,3]:
            qfit,kfit=np.linalg.solve(np.stack([D[1,:2],b[1,:2]]),[D[1,k],b[1,k]])
            print(q,k,'joint even q,k,p',qfit,kfit,qfit/kfit)
