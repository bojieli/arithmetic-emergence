from sources import *
sys.path.insert(0,'../../round886/flow')
from flow import T,idx,bounds
rng=np.random.default_rng([1093,7])
data=np.load('media.npz')
o=np.random.default_rng(1093).choice(125,8,replace=False)
pairs=[(a,idx[i%4,a])for i,a in enumerate(o)]
while len(pairs)<32:
    p=rng.integers(125); q=idx[rng.integers(4),p]
    if (p,q)not in pairs and(q,p)not in pairs:pairs.append((p,q))
z=T[np.array(pairs)]
assert np.array_equal(data['media'][4,:,:2,:],z[:8])
la=[]
for j in range(64):
    u=rng.uniform(-1,1,3)
    dist,delay,k=9+.35*u[0],.4*u[1],.82+.035*u[2]
    la.append([rng.integers(2),dist-delay,dist+delay,k])
cases=np.vstack([data['scenarios'][:24],la,data['scenarios'][24:]])
np.savez_compressed('alt.npz',media=z.reshape(4,8,2,125),v=v,ids=ids,scenarios=cases)
print('id,start,second,gaplo,gaphi,c0lo,c0hi')
for i,pair in enumerate(pairs):
    f=bounds(z[i],.04)[0]
    print(48+i,*pair,*f[:2],*(.712768189823743*(1+f[3:5])),sep=',')
