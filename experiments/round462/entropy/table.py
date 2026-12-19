import numpy as np
for kind in ('','flat_','isotropic_','backward_'):
    a=np.genfromtxt(kind+'scores.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    for rule in ('orig','rev'):
        f=a[(a['rule']==rule)&(a['dt']==.05)]
        g=a[(a['rule']==rule)&(a['dt']==.1)]
        print(kind or 'base',rule, 'energy/echo/hidden max,max,min','%.4g %.4g %.4g'%(f['energy_err'].max(),f['echo'].max(),f['hidden'].min()))
        for k in ['Sdiff','S1diff','S2diff','iprdiff','peakdiff','spatialdiff']:
            print(k,'median %.6f, positive %d, median dt change %.6g'%(np.median(f[k]),sum(f[k]>0),np.median(abs(g[k]-f[k]))))
        print('both',sum(f['both']),'seedwise',sum((f['iprdiff']>0)&(f['Sdiff']>0)))
        assert (f['energy_err']<g['energy_err']).all()
