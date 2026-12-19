from score import *
def fit(x):
    A,b=design(x,'common')
    return np.linalg.lstsq(A,b,rcond=None)[0]
def residual(x):
    return design(x,'fixed')[1]
d0=get([496,502],220,.1)
for dx,dt,w in [(2,.2,40),(2,.05,40),(1.5,.1,40),(2,.1,30),(2,.1,50)]:
    d=get([496,502],220,dt,h=dx,w=w)
    r={k:d0[k] for k in d}
    diff=residual(d)-residual(r)
    print('h dt w',dx,dt,w,'n',len(d),'rms',rms(diff),'max',max(abs(diff)),'coefficient change',fit(d)-fit(r))
for step in [.1,.05,'rich']:
    print('dt',step)
    d=get([496,502],220,step)
    print('all',fit(d),'compact',fit({k:v for k,v in d.items() if 'b' not in k[0]}))
    for phase in range(-2,3):
        allv=get([504],220,step,phase='all',pairs=['ab','ba'])
        print('phase',phase,fit({k:v for k,v in allv.items() if k[1]==phase}))
    for D in [220,260,300]:
        av=averaged(get([509],D,step,phase='all',pairs=['ab','ba']))
        print('D',D,'common',fit(av),'rel',*[fit({k:v for k,v in av.items() if k[0]==p}) for p in ['ab','ba']])
