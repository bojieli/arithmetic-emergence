from step import *
for w in [5760,11520]:
    for q,key in zip(['W','M','P','414'],['l','m','p','414']):
        prefix=Path('../../round1061')
        files=[list(prefix.glob(f'*/{key}_{w}_{s}.npz'))for s in [1,-1]]
        if not all(len(x)==1 for x in files):
            print(q,w,'awaiting measurements')
            continue
        d=np.load(f'future_{q}_{w}.npz')
        p,m=[np.load(f[0])['e']*1e6 for f in files]
        for name,z in [('odd',(p-m)/2),('even',(p+m)/2)]:
            assert len(z)==len(d[name])
            print(q,w,name,'pred',summary(w,d[name])[:4].round(3),'measured',summary(w,z)[:4].round(3),'residual',summary(w,z-d[name])[:2].round(3))
