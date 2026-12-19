exec(open('analyse.py').read().split('for family in')[0])
for fam in ['pure','mixed','weak']:
    for h,dt in [(1,.025),(.5,.0125)]:
        base=f'{fam}_{h}_{dt}_pde_'
        ref=np.load(base+'0.npz'); t=ref['t'][:1501]
        Z=ref['Z'][:1501]
        spline=CubicSpline(ref['t'],np.unwrap(np.angle(ref['Z'][:,0])))
        S=.5*t*t*spline(t,1)
        phi=(Z[:,2]/Z[:,0]).imag
        line(base+'spline',compare(t,S,phi-S))
        for H in ([2e-6,1e-6,.001,.0005] if h==1 else [.001,.0005]):
            phases=np.array([np.unwrap(np.angle(np.load(base+str(sign*H)+'.npz')['Z'][:,0])) for sign in [1,-1]])
            P=(phases[0]-phases[1])/(2*H)
            even=phases.mean(0)-(spline(t+.5*H*t*t)+spline(t-.5*H*t*t))/2
            odd=.5*(spline(t+.5*H*t*t)-spline(t-.5*H*t*t))/H
            line(base+str(H),np.r_[compare(t,S,P-phi),compare(t,odd,P-odd),compare(t,odd,even/H)])
