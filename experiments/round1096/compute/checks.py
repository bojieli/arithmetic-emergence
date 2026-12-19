from model import *
sys.path.insert(0,'../../round718/mixing')
from cell import b,G
rng=np.random.default_rng(1096)
for j,start in [(55,12),(67,21)]:
    x,y,z=G[start]
    assert x==0
    for i in range(2):
        assert np.array_equal(media[j-48,i],np.roll(b.reshape(5,5,5),(-x,-y+i,-z),axis=(0,1,2)).ravel())
    print('abelian spatial rows verified',j)
    B=1/np.mean(1/media[j-48],0)
    for key in keys+['ordered']:
        K,w=law(j,key)
        z,u=np.linalg.eigh(K)
        p=u[:,1:11]
        z1,r=np.linalg.eigh(p.T@(B[:,None]*p))
        projection=(r.T@p.T@w)**2/125
        neutral=np.sqrt(B.mean())
        gap=np.sqrt(np.sum(projection*(np.sqrt(z1)/neutral-1)**2))
        # test exact original parity loss of first order; mean of leading acceleration
        interaction=w*(K@w)+.5*(K@(w*w))
        T=np.linalg.norm(K@w-z[1]*w)
        print(j,key,'launch eigen residual',T,'quadratic mean',interaction.mean(),'weighted rms departure (first block contribution)',gap,'neutral',neutral)
        if key!='fixed':assert abs(interaction.mean()-z[1])<1e-10
        assert abs(np.mean(w*w)-1)<1e-10
        if key in ['1096','1097','ordered']:
            Q=rotate(j,1096 if key=='ordered' else int(key),ordered=key=='ordered')
            for J in range(3):
                v0=rng.normal(size=125)
                k=J+.123
                assert np.linalg.norm(K@(Q@v0)+k*B*(Q@v0)-Q@(M@v0+k*B*v0))<1e-10
            interaction0=v*(M@v)+.5*(M@(v*v))
            print('quadratic source discrepancy',np.linalg.norm(interaction-Q@interaction0)/np.linalg.norm(interaction0))
from cell import indices
translations=(np.array(G)[None]+np.array(G)[:,None])%5 @ np.array([25,5,1])
for label,K in [('native',M),('R600',C)]:
    for group,perm in [('H',indices(G)),('abelian',translations)]:
        err=max(abs(K[p][:,p]-K).max()for p in perm)
        print(label,group,'commutation residual',err)
        if label=='R600':assert err<1e-12
