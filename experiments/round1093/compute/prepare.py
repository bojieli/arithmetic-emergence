from sources import *
sys.path.insert(0,'../../round886/flow')
from flow import paths,T,moves,idx,bounds
N=125
rng=np.random.default_rng(1093)
origin=rng.choice(N,8,replace=False)
x=np.arange(125)
cycle=[]
for j in range(8):
    a=origin[j];p=[]
    for k in x:
        p.append(a)
        a=idx[j%4,a]
    assert a==origin[j]
    cycle.append(p)
families=['uniform','balanced','unbiased','slab','cycle','frozen']
cs=[.712768189823743,.45,.65,.90,1.10,1.45,.80,.974422906]
media=np.array([np.asarray([np.full((125,125),c*c)for c in cs]),T[moves[H[:,0,None],origin[None,:]].T],T[paths('unbiased',125,8,1093)],T[paths('slab',125,8,1094)],T[np.array(cycle)],T[np.repeat(origin[:,None],125,axis=1)]])
assert np.allclose(M@v,.129194*v,atol=1e-5)
scenarios=[]
for j,phase in enumerate(rng.permutation(125)[:56]):
    u=rng.uniform(-1,1,3)
    dist,delay,k=(9+.2*u[0],.24*u[1],.82+.02*u[2])if j<24 else (9+.35*u[0],.4*u[1],.82+.035*u[2])
    scenarios.append([phase,dist-delay,dist+delay,k])
np.savez_compressed('media.npz',media=media,v=v,ids=ids,scenarios=scenarios,families=families)
print('id,family,gaplo,gaphi,limitgap,c0lo,c0hi')
for j,t in enumerate(media.reshape(-1,125,125)):
    z=bounds(t if j//8 not in [0,5]else t[:2],2.5 if j//8 not in [0,5]else .04)[0]
    print(j,families[j//8],*z[:3],*(.712768189823743*(1+z[3:5])),sep=',')
