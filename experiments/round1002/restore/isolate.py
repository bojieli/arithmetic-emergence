from score1002 import *
def recurrence(q,hold,dt):
    a=states(q,hold,dt)['0.0']
    p=phase(a,'project')
    Z=V.mode(a,2)
    B=np.linalg.norm(Z,axis=1)
    # Track phase-matched values once each turn by interpolation over original observations
    n=np.arange(2,int(p[-1]/(2*np.pi))-1)
    t=CubicSpline(p,T)(2*np.pi*n)
    sel=t>=155
    x=CubicSpline(T,a)(t[sel])
    z=V.mode(x,2)
    v=np.linalg.norm(z,axis=1)
    m=x.mean(1)
    turns=2*np.pi/np.diff(t[sel])
    phi=np.polyfit(T,p,1)
    phi_std=np.std(p-np.polyval(phi,T))
    u=np.linalg.norm(x-x.mean(0),axis=1)
    print(q,hold,dt,'post155 phase-matched relative norm SD, mean channel SD, relative omega SD, projection phase detrended SD, channel RMS deviation',[round(i,9)for i in (np.std(v)/np.mean(v),np.std(m),np.std(turns)/np.mean(turns),phi_std,np.sqrt(np.mean(u*u)/125))])
for dt in [.0625,.04]:
    for q in 'lmp':
        for name in ['stripped','loaded']:recurrence(q,name,dt)
