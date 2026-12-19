exec(open('run.py').read().split('X=seed()')[0])
X=np.load(f'{tag}_4.npz')['X']
for N in range(5,nmax+1):
    X=np.pad(X,((0,0),(0,0),(0,2)))
    X=solve(r,h,w,N,X)
    if X is None:break
    stats(X,N)
    np.savez_compressed(f'{tag}_{N}.npz',X=X,r=r,w=w,m=m,p=p)
