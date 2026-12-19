import numpy as np
eta=np.diag([-1.,1,1,1])
def stress(angle,k,m):
 p=np.array([np.sqrt(1+(k/2)**2+m*m),np.cos(angle),np.sin(angle),k/2])
 if m: p=np.array([np.sqrt(m*m+(k/2)**2),0.,0.,k/2])
 q=p.copy();q[-1]*=-1
 t=(np.outer(p,q)+np.outer(q,p)-eta*(p@eta@q+m*m))
 assert abs(t[3]).max()<1e-13 and t[0,0]>0
 return t/t[0,0]
def exchange(t):
 tr=np.einsum('aij,ij->a',t,eta)
 return 2*np.einsum('aij,bij->ab',t,eta@t@eta)-np.outer(tr,tr)
for n in (5,8,16,32):
 for k in [0,1e-3,.1]:
    theta=2*np.pi*np.arange(n)/n
    if k:theta=theta+.15*np.sin(2*theta)
    t=np.stack([stress(a,k,0) for a in theta]+[stress(0,k,1)])
    full=exchange(t)
    if not k:
        assert np.allclose(full[:n,:n],2*(1-np.cos(theta[:,None]-theta))**2)
        assert np.allclose(full[:-1,-1],2) and full[-1,-1]==1
    for add in (0,1):
        z=full[:n+add,:n+add]
        e=np.linalg.eigvalsh(z)
        rank=(abs(e)>1e-9).sum()
        assert rank==5+add
        u,s,v=np.linalg.svd(z)
        best=np.linalg.norm(z-s[0]*np.outer(u[:,0],v[0]))/np.linalg.norm(z)
        psd=np.linalg.norm(e[e<0])/np.linalg.norm(e)
        if not k:
            pred=[-2*n,-2*n,n/2,n/2]+(list(np.linalg.eigvalsh([[3*n,2*np.sqrt(n)],[2*np.sqrt(n),1]])) if add else [3*n])
            assert np.allclose(e[abs(e)>1e-9],sorted(pred))
        print(n,k,add,rank,best,psd,e[e>1e-9].size,e[e< -1e-9].size)
