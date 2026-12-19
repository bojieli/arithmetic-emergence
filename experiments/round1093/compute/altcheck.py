from score import *
from exact import exact
from scipy.stats import binom
n=len(list(Path('alt').glob('?.log')))
s=np.load('alt.npz')
media=s['media'].reshape(-1,2,125)
a=np.genfromtxt('altspeed.csv',names=True,delimiter=',')
z=np.concatenate([np.load(f'alt/{j}_main.npy')for j in range(n)])[:,:,:,0,16:]
rng=np.random.default_rng(8822)
choices=rng.integers(64,size=(12000,64))
globalfit=fit(load('main')[np.arange(48)%8<4,:24])
print('id c0 gap residual shared fresh old bootstrap2.5 bootstrap97.5 worstTrainOmit worstTestOmit worstSign')
for i,x in enumerate(z):
    t,res=exact(media[i]);gap=max(abs(np.array(t)/t[0]-1))
    assert a['gaplo'][i]-1e-8<gap<a['gaphi'][i]+1e-8
    fresh=score(x)[:64]
    b=fresh[choices].mean(1)
    ss=test(x[24:88],globalfit).mean()
    omit=min(test(x[24:88],fit(np.delete(x[:24],j,axis=0))).mean()for j in range(24))
    mu,w=fit(x[:24])
    signmean=ndtr((x[24:88]-mu)@w*Y/(.002*np.linalg.norm(w))).mean(0)
    print(i+48,t[0],gap,res,ss,fresh.mean(),score(x)[64:].mean(),*np.quantile(b,[.025,.975]),omit,(sum(fresh)-max(fresh))/63,min(signmean))
