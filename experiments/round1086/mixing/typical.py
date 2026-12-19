from experiment import *
def groups(n):
    K=1<<(128+2*n-1).bit_length()
    x,y,mask=geometry(n)
    m=np.stack([x,y],axis=-1)[:,mask].reshape(-1,2)
    return K,x,y,mask,m
def shifts(a,b):
    j=0
    while b:
        if b&1:a=a[:,:-(1<<j)]^a[:,(1<<j):]
        b>>=1;j+=1
    return a
def pairtest():
    g=np.random.default_rng(1086234)
    for q in [0,1,2,6,31,41]:
        K=8
        a=g.integers(4,size=(5,(q+2)*K),dtype='uint8')
        Q={j for j in range(q+1) if j&q==j}
        S={j+1 for j in Q}
        assert len(Q^S)==1<<(q+1).bit_count()
        z=np.bitwise_xor.reduce([a[:,j*K:j*K+2*K]for j in Q])
        for r in range(K):
            t=q*K+r
            u=a.copy()
            for _ in range(t):u=u[:,1:]^u[:,:-1]
            assert np.array_equal(shifts(z,r),u)
def generate(n,i):
    g=np.random.default_rng([1086,2,n,i])
    K,x,y,mask,m=groups(n)
    q=g.integers(1<<20).item()
    r=g.integers(K).item()
    w=1<<q.bit_count();s=1<<(q+1).bit_count()
    ymin=m[:,1].min(); ymax=m[:,1].max()
    u,v=np.meshgrid(np.arange(K),np.arange(ymin,ymax+1))
    z=np.zeros((len(v),2*K),dtype='uint8')
    for t,p in enumerate([.02+.02*(v%2),.07+.04*((u+np.where(v<0,n,-n-127))%2)]):
        def draw(j):
            return (g.random(u.shape)<.5*(1-(1-2*p)**j)).astype('uint8')<<(1-t)
        a=draw(w-s//2)
        z^=np.hstack((a^draw(s//2),a^draw(s//2)))
    d=shifts(z,r)
    bits=np.zeros(x.shape,int)
    bits[:,mask]=d[m[:,1]-ymin,m[:,0]-np.where(m[:,1]<0,n,-n-127)].reshape(2,-1)
    # Each row gets its own first source coordinate, n for vertical data.
    tv=min(1.,len(v)*K*(2*.96**w+.96**s))
    return q,r,w,s,tv,bits
pairtest()
print('seed q r w s TVbound stepTV agreement speed neutralGap medianLabel worstBranch Kerror lower upper residual')
for i in range(4):
    *h,a=generate(64,i)
    print(i,*h,*runarm(64,'dynamic',a),flush=True)
