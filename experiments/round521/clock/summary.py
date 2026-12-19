from measure import *
tab=np.genfromtxt('fits.csv',delimiter=',',names=True,dtype=None,encoding=None)
for core in periods:
    for mode in ['kick','slow','boost']:
        d=tab[(tab['core']==core)&(tab['mode']==mode)]
        if not len(d):continue
        p=d[0]
        print(core,mode,'carrier',p['cf'],'radial',p['cr'],'T',p['T'],'R2 loss',p['R2']-p['R2fast'])
        for name,v in [('win',d[:18:3]),('trend',d[:3]),('all',d[:18]),('moving',d[18:19]),('centroid',d[19:20]),('stride',d[20:37])]:
            print(name,*[('%s %.6g–%.6g'%(k,np.nanmin(v[k]),np.nanmax(v[k])) if np.isfinite(v[k]).any() else k+' undefined') for k in ['T','cf','cr']], 'invalid',np.isnan(v['cr']).sum())
        if core=='mixed': print('short vs long',d[15]['T'],d[-1]['T'],d[15]['cf'],d[-1]['cf'])
