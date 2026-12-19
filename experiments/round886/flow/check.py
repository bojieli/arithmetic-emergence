from flow import *
from cell import H as balanced
def neutral(b,p=period):
    L=len(b); h=p/L
    a=1/(1/b).mean(0)
    def center(y):return y-y.mean(0)
    z=center(np.cumsum(a/b-1,axis=0))
    def inv(v):
        q=-np.roll(np.cumsum(v,axis=0),1,axis=0)
        q-=a*(q/b).mean(0)
        return center(np.cumsum(q/b,axis=0))
    def mat(v):return h*h*((4*v-sum(v[:,i] for i in ids[:,1:].T))/8)
    def D(v):return v-np.roll(v,1,axis=0)
    def Dt(v):return v-np.roll(v,-1,axis=0)
    y=z
    for j in range(80):
        nxt=z-inv(mat(y))
        err=np.max(abs(nxt-y))
        y=nxt
        if err<1e-10:break
    assert err<1e-8
    g=mat(y)
    r=Dt(b*(1+D(y)))+g
    assert np.max(abs(r))<1e-8
    K=np.mean(b*(1+D(y))**2+y*g)
    lower=K-np.mean(r*r)/(4*bmin*np.sin(np.pi/L)**2)
    return K,lower,np.mean(g*y)/K
def cluster(m):
    # insert X^5 at first visit to each left X orbit
    seen=set(); out=[]
    for u in balanced[:,0]:
        x=u
        if u not in seen:
            orbit=[]
            for _ in range(5):
                seen.add(x);orbit.append(x)
                x=idx[0,x]
            out.extend(orbit*(m-1))
        out.append(u)
    x=np.array(out)
    assert (np.bincount(x)==m).all() and np.all(np.any(idx[:,x]==np.roll(x,-1),axis=0))
    return x
if __name__=='__main__':
    print('L method worst speed gap direct lower upper neutral direct bias')
    for L in [125,250]:
        for i,name in enumerate(['tour','unbiased','drift','slab','cluster']):
            if name=='tour':b=np.tile(tour,(L//125,1))
            elif name=='cluster':b=T[cluster(L//125)]
            else:b=T[paths(name,L,64,i-1)[0]]
            z,w=bounds(b,exact=True)
            K,lo,alpha=neutral(b)
            assert abs(K-w[0])<1e-9
            print(L,name,max(abs(np.sqrt(w/w[0])-1)),z[0],z[1],np.sqrt(K)/c-1,flush=True)
    print('L method direct neutral bias lower upper alpha lag bound from alpha R881 ')
    for L in [125,250,500,1000,2000,4000,8000]:
        for j,name in enumerate(['unbiased','drift','slab','cluster']):
            x=cluster(L//125) if name=='cluster' else paths(name,L,64,j)[0]
            b=T[x];k0,lo,alpha=neutral(b)
            z,_=bounds(b)
            K=np.sqrt(k0)/c-1
            assert z[3]-1e-10<=K<=z[4]+1e-10
            print(L,name,K,z[3],z[4],alpha,1-np.sqrt(1-2*m_max*alpha),flush=True)
