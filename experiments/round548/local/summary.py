import numpy as np
d=np.genfromtxt('trials.csv',delimiter=',',dtype=None,names=True,encoding=None)
for k in ['mixed','wave']:
    for gain in [1.,.64]:
        for noise in [0.,1e-5]:
            r=d[(d['kind']==k)&(d['gain']==gain)&(d['sigma']==noise)]
            print(k,gain,noise,'wrong',sum(r['misses']),sum(r['baseline']),'maxp95',r['offset95'].max(),r['rate95'].max(),'max rel',abs(r['fit']/gain-1).max(),'test',r['rms'].max(),'gap',r['gap'].min(),'min',r['minv'].min())
for i in range(4):
    rng=np.random.default_rng(54800+i)
    rng.uniform(-.25,.25,20)
    rng.normal(0,.003,20)
    s=rng.choice([-1,1],20)
    print(i,s[0],sum(s!=s[0]))
