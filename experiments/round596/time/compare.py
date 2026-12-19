from invert import *
def fit(c,ctx,D,g,proj):
    z,M,b=ctx
    A=np.einsum('i,ijk->jk',c.weights(D),M)
    if proj:
        f=A[:,0]/np.linalg.norm(A[:,0]);z=z-f*(f@z);A=A-np.outer(f,f@A)
    p=least_squares(lambda x:(A@c.feat(x)-z/g)*1e7,np.zeros(4)).x
    u,v=complex(*p[:2]),complex(*p[2:])
    w=c.weights(D)@c.rate
    y=w@c.feat(p)[:5]
    return u-v,u+v,y-w[0],y
def obs():
 folder=Path('../../round590/compact')
 cases=json.load(open(folder/'sealed.json'))['cases']
 data=np.load(folder/'blind.npz')['raw']
 rng=np.random.default_rng(596)
 for i,p in enumerate(cases):
    D=p['distance'];L,R=[complex(*p[k]) for k in ('left','right')]
    for t in [0,60,120]:
        g=rng.uniform(.8,1.2)
        yield g*data[t:t+361,...,i],t,D,L,R,g
if __name__=='__main__':
 c=Fit()
 stats={}
 for x,t,D,L,R,g in obs():
    d,g1,_=c.affine(c.context(x,t,0))
    e,h1,_=c.affine(c.context(x,t,0,1))
    for j in [0,1,2]:
        for r in [slice(None),1,0]:
            for band in [None,(.68,.92),(.3,.95)]:
                ctx=c.context(x,t,j,r,band)
                for tag,a,b in [('both',d,g1),('outer',e,h1)]:
                    for proj in [0,1]:
                        l,m,B,Y=fit(c,ctx,a,b,proj)
                        stats.setdefault((tag,j,str(r),band,proj),[]).append(max(abs(l-L),abs(m-R)))
 for k in sorted(stats,key=lambda k:max(stats[k]))[:20]:
    print(k,max(stats[k]),np.mean(stats[k]))
