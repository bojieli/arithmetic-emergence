import numpy as np,csv
c=.712768189823743
with open('scores.csv','w') as f:
 w=csv.writer(f)
 w.writerow('source medium k h dt_h mode bias truth u b c rho age_pred rate full du db dc da df consistency late train power seed scalar'.split())
 for s in np.genfromtxt('inferred.csv',names=True,delimiter=',',dtype=None,encoding='utf8'):
    m,k,*tag,h=s[0].split('_')
    v=.5337 if tag[0]=='boost' else int(tag[0])/100
    rho=np.sqrt(1-(v/c)**2)
    u,b=s['u'],s['b']
    c0=np.sqrt(u/b) if u*b>0 else np.nan
    age=np.sqrt(1-u*b) if u*b<=1 else np.nan
    w.writerow([743 if tag[0]=='boost' else 746,m,k,h,.25 if 'fine' in tag else .5,s['mode'],s['bias'],v,u,b,c0,rho,age,s['rate'],s['full'],u-v,b-v/c**2,c0-c,s['rate']-rho,s['full']-rho,s['rate']-age,s['late'],s['train'],s['minsignal'],s['init'],s['scalar_rate']])
d=np.genfromtxt('scores.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
for mode in ['charged','scalar','joint']:
 for xy in [False,True]:
    for h in [.016,.008,.004,.002]:
        a=d[(d['mode']==mode)&(d['bias']==0)&((d['medium']==3)==xy)&(d['h']==h)]
        if mode!='charged' and h!=.002:continue
        print(mode,'xy',xy,'h',h,'count',len(a),'pass',sum(np.max(abs(np.stack([a[k] for k in ['du','dc','da','df']])),axis=0)<=.0015),*[f'{k} {np.max(abs(a[k])):.7f}' for k in ['du','dc','da','df','consistency','late']])
        if h==.002 and mode=='charged':
            for y in a:print(' ..',y['truth'],y['medium'],y['k'],*[f"{y[k]:.7f}" for k in ['u','b','c','rate','full','age_pred','late']])
for xy in [True,False]:
 s=d[(d['mode']=='charged')&(d['h']==.002)&((d['medium']==3)==xy)]
 print('initialization sensitivity',xy,'max',np.max(np.ptp(s['u'].reshape(-1,3),axis=1)))
a=d[(d['source']==746)&(d['mode']=='charged')&(d['h']==.004)&(d['bias']==0)]
for k in ['u','c','rate','full']:
 print('dt sensitivity',k,max(abs(a[a['dt_h']==.5][k]-a[a['dt_h']==.25][k])))
