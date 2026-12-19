from align import *
z=[]
for seed in range(16):
    path=lattice(8,np.random.default_rng([830,8,seed])).ravel()
    A,G,S=solve(8,path)
    cost=S.__pow__(2).sum(2).T@T.T/(N*2*8**2)
    diff=cost-cost[np.arange(len(path)),path,None]
    diff[np.arange(len(path)),path]=np.inf
    z.append(diff.min(axis=1))
z=np.array(z)
print('arbitrary single-site best Δ at original field, worst seed, median, best seed',np.quantile(z.min(1),[1,.5,0]))
print('strict uphill all sites',np.sum(z.min(1)>1e-12),'of',len(z),'sites with a downhill change',np.sum(z<0))
