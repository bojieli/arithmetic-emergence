from assess import *
from pathlib import Path
def curve(t,q,e):
    u,a=ticks(t,q)
    data=[]
    for L in (500,1000,2000,4000,8000,10000):
        grid=range(10000+L,50001-L,500)
        R=np.array([forecast(u,a,t,e,b,L,L) for b in grid])
        data.extend([int(R[:,-2].sum()),len(grid)])
    return data
ref=np.load('data/stand.npz')['y']
t,s=ref.T[:2]
r=scores(t,s,t,ref[:,5])[3:]
for f in sorted(Path('data').glob('*.npz')):
    y=np.load(f)['y']
    e=y[:,5]
    assert np.array_equal(t,y[:,0])
    for j in ([1,9] if y.shape[1]==10 else [1]):
        q=y[:,j]
        u,a=ticks(t,q)
        rates=scores(t,q,t,e)[3:]
        x=np.array([forecast(u,a,t,e,b,2000,2000,w) for b,w in zip(range(12000,50000,4000),r[:,0])])
        print(f.stem,j,*curve(t,q,e),int(rates[:,-2].sum()),int(x[:,-2].sum()),*['%.8g'%z for z in [rates[:,0].mean(),np.ptp(rates[:,0]),x[:,2].max()]])
