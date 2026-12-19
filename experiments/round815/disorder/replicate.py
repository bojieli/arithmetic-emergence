from ensemble import *
print('seed length count meanNeutralOffset medianWrms p95Wrms medianWorst p95Worst pass1 count passRate count')
for seed in [2158,5182,11587,81235]:
    for n,d in sample([125,250,1000,2000,4000],256,np.random.default_rng(seed)):
        rows=np.array([fast(v)for v in d])
        print(seed,n,len(rows),rows[:,0].mean(),*np.quantile(rows[:,3],[.5,.95]),*np.quantile(rows[:,9],[.5,.95]),np.sum(rows[:,9]<.01),np.sum(rows[:,5]<.003))
