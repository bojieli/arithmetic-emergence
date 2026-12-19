from infer import *
def adaptive(m,x,M,t,D,g,order=1,diff=2):
    A=np.einsum('i,ijlk,nl->jnk',m.weights(D),m.T[:,t:t+len(x)],M)
    V=A[:,:,0]
    T=np.linspace(-1,1,len(x))[:,None]
    B=[V,np.gradient(V,axis=0)]
    if order>=1:B+= [T*f for f in B]
    if order>=2:B+= [T**2*f for f in B[:2]]
    if order>=3:B+=[np.gradient(f,axis=0) for f in B]
    def vec(X):
        return np.diff(X,n=diff,axis=0).reshape((len(x)-diff)*len(M),-1)
    H=vec(np.stack(B,axis=2))
    Y=vec(np.concatenate([(x@M.T)[:,:,None],A],axis=-1))
    Y-=H@np.linalg.lstsq(H,Y,rcond=None)[0]
    q,r=np.linalg.qr(Y,mode='reduced')
    return m.inputs((r[:,0],r[None,:,1:]*m.weights(D)[:,None,None]/np.sum(m.weights(D)**2),0.),D,g)
if __name__=='__main__':
    from dev import cases
    m=Model((260,))
    for tag,M in subsets.items():
        if tag=='center':continue
        s={}
        for x,t,L,R,g in cases():
            for j in [0,1,2,3,4]:
                for order in range(4):
                    l,r,*_=adaptive(m,x,M,t,260,g,order,j)
                    s.setdefault((order,j),[]).append(max(abs(l-L),abs(r-R)))
        for k in sorted(s,key=lambda v:max(s[v]))[:4]:
            print(tag,k,'mean/max',np.mean(s[k]),max(s[k]))
