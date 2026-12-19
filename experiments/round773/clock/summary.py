import numpy as np
def read(path):return np.genfromtxt(path+'.csv',names=True,dtype=None,encoding='utf8',delimiter=',')
d=read('passive');b=read('ledger');g=read('correction')
for t in (440,720):
 for D in (200,240):
    lo=390 if t==440 else 480
    pick=lambda a:a[(a['T']==t)&(a['D']==D)&(a['lo']==lo)]
    y=pick(d)
    a=y[(y['kind']=='MW')&(y['r']==36)&(y['law']=='tour')&(y['h']==.04)&(y['name']=='measured')]
    print('T,D',t,D,'ratios',*[f"{key}={a[key][1]/a[key][0]:.6f}"for key in ['raw','age','probe','total','pred']])
    for law,h in [('tour',.04),('tour',.08),('uniform',.04)]:
        z=y[(y['kind']=='MW')&(y['law']==law)&(y['h']==h)&(y['name']=='measured')]
        if not len(z):continue
        z0=z[z['r']==36]
        print(law,h,'raw_err',z0['raw_err'],'age_err',z0['age_err'],'aperture max drift',np.ptp(z['age_err'].reshape(-1,2),axis=0),'H-only err age',z0['age']-z0['probe'])
        if law=='tour' and h==.04:
            z1=y[(y['kind']=='MW')&(y['law']==law)&(y['h']==h)&(y['name']=='spherical')&(y['r']==36)]
            print('sphere delta',z1['total']-z0['total'])
    f=pick(b);f=f[(f['kind']=='MW')&(f['r']==36)&(f['law']=='tour')&(f['h']==.04)&(f['span']==41)]
    print('phase estimators','harmonic vs age',f['harmonic']-a['age'],'age minus raw',a['age']-a['raw'])
    c=pick(g);c=c[(c['r']==36)&(c['law']=='tour')&(c['h']==.04)]
    print('velocity sensitivity',np.ptp(c['age_err'].reshape(-1,2),axis=0))
    if t==440:
        ww=y[(y['kind']=='WW')&(y['law']=='tour')&(y['h']==.04)&(y['r']==36)&(y['name']=='measured')&(y['side']==0)]
        print('M-W same source raw and age differences, left',a['raw'][0]-ww['raw'][0],a['age'][0]-ww['age'][0])
for T in [440,720]:
    y=d[(d['T']==T)&(d['kind']=='MW')&(d['r']==36)&(d['law']=='tour')&(d['h']==.04)&(d['name']=='measured')&(d['lo']==(390 if T==440 else 480))]
    for target in ['raw','age']:
        for pred in ['probe','total','pred']:
            err=y[target]-y[pred]
            print(T,target,pred,'rms max',np.mean(err**2)**.5,max(abs(err)))
for w in (241,297):
    s=b[(b['kind']=='MW')&(b['r']==36)&(b['law']=='tour')&(b['h']==.04)&(b['span']==41)&(b['lo']==w)]
    print('front',w,'obs',s['obs'],'empty',s['probe'],'residual',s['obs']-s['probe'])
