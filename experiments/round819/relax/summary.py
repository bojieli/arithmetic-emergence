import numpy as np
d=np.genfromtxt('data.txt',names=True)
q=lambda z:np.quantile(z,[.05,.50,.95])
print('N, span, count, mode, sweeps, n, medians [gap,distinct,L1,Wrms,Wmax,allMax,speciesMax,coherence,unseenGap,unseenWrms], exact-balanced, all<1%, W<.1%, W<1%, medians [accepted,uphill], local_minima')
for l,k,n in [(125,6,0),(125,3,0),(125,6,1),(500,6,0)]:
 a=d[(d['L']==l)&(d['span']==k)&(d['counts']==n)]
 for m in sorted(set(a['mode'])):
    for t in (0,1,10,100):
        if not t and m:continue
        r=a[(a['mode']==m)&(a['sweeps']==t)]
        print(*map(int,(l,k,n,m,t,len(r))),*['%.6g'%np.median(r[f]) for f in 'gap distinct occupancyL1 Wrms Wmax allMax speciesMax coherence unseenGap unseenWrms'.split()],(r['occupancyL1']==0).sum(),(r['allMax']<.01).sum(),(r['Wrms']<.001).sum(),(r['Wrms']<.01).sum(),np.median(r['accepted']),np.median(r['increases']),(r['downhill']==0).sum())
 print('final quantiles [5,50,95], paired ratio quantiles, improvement count')
 r=a[(a['mode']==1)&(a['sweeps']==100)]
 g=a[(a['mode']==0)&(a['sweeps']==100)]
 assert np.array_equal(g['seed'],r['seed'])
 for f in 'gap distinct occupancyL1 Wrms Wmax allMax speciesMax coherence unseenGap unseenWrms'.split():
    print(f,q(r[f]),q(r[f]/g[f]),sum(r[f]<g[f]))
 print('best, remaining count',q(r['best']),q(r['downhill']))
