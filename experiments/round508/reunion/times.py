from chart import *
for w in [.394591845,.407]:
 for S,prefix in [(300,''),(450,'tail_'),(450,'')]:
    T=2*S+240;L=T+60
    d=np.load(f'{prefix}open_{w}_120_0.02_1_0.05_{L}_{T}.npz')
    r=np.load(f'{prefix}rest_{w}_0_0_1_0.05_{L}_{T}.npz')
    t=d['t'];v=savgol_filter(d['e150'],41,3,delta=.5,deriv=1)
    proper=cumulative_trapezoid(np.sqrt(1-v*v),t,initial=0)
    f=phase(r['Worigin']);g=phase(d['We150']);pred=CubicSpline(t,f)(proper)
    print('clock',w,'S',S,'extension',prefix,'rest phase offset',f[-1]-w*T)
    print('time | error mrad | amplitude shift (%) | centroid offset | excess width (%)')
    for i in [120,S,S+120,2*S,2*S+120,T]:
        k=i*2
        print(i,*(round(y,5) for y in [1e3*(g[k]-pred[k]),100*(abs(d['We150'][k]/r['Worigin'][k])-1),d['e150'][k],100*(d['width'][k]/r['width'][k]-1)]))
