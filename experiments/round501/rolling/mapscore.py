exec(open('analyse.py').read().split('for family in')[0])
for fam in ['pure','mixed','weak']:
    for h,dt in [(1,.025),(.5,.0125)]:
        d=np.load(f'{fam}_{h}_{dt}_pde_0.npz')
        t=d['t'][:1501]
        ref=CubicSpline(d['t'],np.unwrap(np.angle(d['Z'][:,0])))
        for H in [.001,.0005]:
            m=np.array([np.unwrap(np.angle(np.load(f'{fam}_{h}_{dt}_map_{s*H}.npz')['Z'][:,0])) for s in [1,-1]])
            for tag,tmap in [('exact',lambda x:t/(1-.5*x*t)),('linear',lambda x:t+.5*x*t*t)]:
                expected=np.array([ref(tmap(s*H)) for s in [1,-1]])
                odd=(expected[0]-expected[1])/2
                diff=m-expected
                line(f'{fam}_{h}_{H} '+tag,np.r_[compare(t,odd,(diff[0]-diff[1])/2),compare(t,odd,diff.mean(0)),abs(diff).max()])
