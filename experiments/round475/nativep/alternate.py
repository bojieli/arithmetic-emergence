exec(open('run.py').read().split('X=seed()')[0])
for mode in ('first','second','both','opposite'):
    V=np.linalg.eigh(M(2))[1][:,:2]
    v1=V@V[0];v1/=np.linalg.norm(v1)
    v2=V@V[p//2];v2-=v1*(v2@v1);v2/=np.linalg.norm(v2)
    u=dict(first=v1,second=v2,both=(v1+v2)/np.sqrt(2),opposite=(v1-v2)/np.sqrt(2))[mode]
    X=seed()
    X[:,:,1]=np.linalg.norm(X[:,:,1],axis=1)[:,None]*u
    print('seed',mode,flush=True)
    for N in range(1,nmax+1):
        if N>1:X=np.pad(X,((0,0),(0,0),(0,2)))
        X=solve(r,h,w,N,X)
        if X is None:break
        print('proj',mode,N,'x0, xhalf',X[0,0,1],X[0,p//2,1],X[0,:,1]@v1,X[0,:,1]@v2)
        stats(X,N)
        np.savez_compressed(f'{tag}_{mode}_{N}.npz',X=X,r=r,w=w,m=m,p=p)
