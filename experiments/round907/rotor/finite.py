from deep import *
for n in [250,500,1000]:
    m=n//2
    p=aligned(n)
    h=2.5/n
    gamma=4*T.min()*(np.sin(np.pi/n)/h)**2
    cost=np.zeros((N,m,m))
    residual=[];scalar=[]
    for g in range(N):
        k,r,z=reduced(T[p,g],True)
        cost[g]=h*z
        scalar.append(k);residual.append(r)
    r=max(residual)
    mean=cost.mean(0)
    cost-=mean
    q=max(np.mean(z*z)for z in cost)
    # energy norm error r bounds scaled spatial RMS error by sqrt(r/gamma)
    # exact centered z_g may be compared to same fixed numerical common field
    bound=(np.sqrt(q)+np.sqrt(r/gamma))**2
    e=mass.max()*bound/(1-mass.max()/gamma)+r
    y=np.array(scalar)
    a=y.mean()
    w=np.concatenate([np.linalg.eigvalsh(v.T@(y[:,None]*v))for v in Vblocks])
    low=max(0,1-np.sqrt((w.min()+e)/(a-e)),np.sqrt((w.max()-e)/(a+e))-1)
    high=max(1-np.sqrt((w.min()-e)/(a+e)),np.sqrt((w.max()+e)/(a-e))-1)
    print('n q_common q_diff err lower upper',n,(mean**2).mean(),q,e,low,high,flush=True)
