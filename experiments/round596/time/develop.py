from invert import *
c=Fit()
folder=Path('../../round590/compact')
cases=json.load(open(folder/'sealed.json'))['cases']
data=np.load(folder/'blind.npz')['raw']
for i,p in enumerate(cases):
 D=p['distance'];L,R=[complex(*p[k]) for k in ('left','right')]
 t=[0,30,60,90,120][i]
 x=data[t:t+361,...,i]
 e=c.search(x)
 print(i,'order',np.argsort(e)[:5],'truth',t,'ratio',np.partition(e,1)[1]/e.min())
 phase=c.context(x,t,1,band=(.68,.92))
 all=c.context(x,t,1)
 for j in [0,1]:
    for r in [slice(None),0,1]:
        ctx=c.context(x,t,j,r)
        for full in [False,True]:
            d,g,err=c.affine(ctx,slice(None) if full else [0,1,2,3,4,9,10,13,14])
            print(i,j,str(r),full,'errors',d-D,g-1,*[max(abs(l-L),abs(b-R)) for l,b,_,_ in [c.invert(m,d,g) for m in [phase,all]]])
