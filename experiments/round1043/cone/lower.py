from run import *
tab=np.load('../../round1014/location/walk.npz')
T=tab['T']
M=(4*np.eye(125)-np.eye(125)[tab['ids'][:,1:]].sum(1))/8
v=tab['v']
pairs=np.unique(v[1:].astype(int)+v[:-1].astype(int)*125)
i,j=np.divmod(pairs,125)
F=np.min(np.mean((T[i]-T[j])**2,1))
print('positive primitive pairs sampled, Fmin, Bmax',len(pairs),F,T.max())
print('M min+, max',np.linalg.eigvalsh(M)[[1,-1]])
print('normalized preconditioner lower',min(T.min()/.65,np.linalg.eigvalsh(M)[1]/.35))
print('min over all unequal rows',min(np.min(np.mean((T[i+1:]-T[i])**2,1))for i in range(124)))
for k,(pos,h) in cases.items():
    a=np.loadtxt(str(k)+'.log',skiprows=1)
    u=a[a[:,1]==h][0]
    print(k,'actual alpha/s²',u[4]/h**2,'speed relative to c ppm',u[6])
x=np.loadtxt('969.log',skiprows=1)
for row in x:print(row[1],'alpha/s²',row[4]/row[1]**2)
