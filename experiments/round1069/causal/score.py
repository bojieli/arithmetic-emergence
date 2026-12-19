import numpy as np
D=np.genfromtxt('records.csv',delimiter=',',names=True,dtype=None,encoding=None)
def metrics(x):
    return np.array([x[i].max()for i in ['gap','rms','peak']]+[np.abs(x[i]).max()for i in ['end','late','choice','total']])
for site in [1,0]:
 print('site',site,'kind method nValid nReversed nAliased seedsPass worstDelta maxGap RMS peak end late choice total')
 for kind in ['phase','random','wide','alternate','2','4','5','6','7','8','16','17','cycle']:
    a=D[(D['site']==site)&(D['kind']==kind)]
    for j in [0,1,2]:
        x=a[(a['method']==j)&(a['turns']<.5)&(a['minDelta']>0)]
        m=a[a['method']==-1]
        bad=a[(a['method']==j)&(a['turns']>.5)]
        if not len(x):
            if j==1:print(kind,j,0,len(m),len(bad), 'aliased turns range',a['turns'].min(),a['turns'].max())
            continue
        passed=(x['rms']<=10)&(x['peak']<=50)
        n=sum(np.count_nonzero((x['seed']==s)&passed)==15 for s in np.unique(a['seed']))
        print(kind,j,len(x),len(m),len(bad),n,x['minDelta'].min().round(4),metrics(x).round(4))
        if kind in ('phase','random','wide'):
            for q in 'lmp':
                u=x[x['q']==q]
                if not len(u):continue
                v=u[np.argmax(u['rms'])]
                print(q,'worst rms',v['r'],v['name'],v['seed'],'median worst rms, peak, late change, total',np.r_[np.median(u['rms']),np.max(u['rms']),np.max(u['peak']),np.max(abs(u['late'])),np.max(abs(u['total']))].round(4))
        if kind=='phase' and j==1:
            for r in [945,947,970]:
                for q in 'lmp':
                    u=x[(x['q']==q)&(x['r']==r)&(x['name']=='high')]
                    print(r,q,'max',metrics(u).round(3),'n',u['n'].min(),u['n'].max(),'std choice',u['choice'].std().round(3))
