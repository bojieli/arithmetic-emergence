from flow import *
d=np.genfromtxt('cases.csv',names=True,dtype=None,encoding='utf-8',delimiter=',')
rng=np.random.default_rng(23)
ls=np.unique(d['L'])
x=np.log(ls[2:])
coef=(x-x.mean())/((x-x.mean())**2).sum()
for m in ['tour','unbiased','drift','slab']:
    y=d[d['method']==m].reshape(7,-1)
    print(m,'L gap median range, sep, bias range, shift UB, pass1 definite possible, rms.lo rms.hi')
    for s,row in zip(ls,y):
        q=[np.median(row[k])for k in ['gaplo','gaphi','sep','biaslo','biashi','shift']]
        print(s,*['%.8g'%v for v in q],sum(row['gaphi']<.01),sum(row['gaplo']<.01),*[np.mean(row[k]**2)**.5 for k in ['gaplo','gaphi']])
    n=y.shape[1]
    z=y[2:][np.arange(5)[None,:,None],rng.integers(n,size=(2000,5,n))]
    for k in ['gap','bias']:
        low,high=np.log(np.array([np.median(z[k+'lo'],axis=-1),np.median(z[k+'hi'],axis=-1)]))
        alpha=np.minimum(low*coef,high*coef).sum(1)
        beta=np.maximum(low*coef,high*coef).sum(1)
        mid=(low+high)@coef/2
        print(k,'bootstrap mid log slope and enclosure-aware 95% outer',np.quantile(mid,[.025,.5,.975]),np.quantile(alpha,.025),np.quantile(beta,.975))
