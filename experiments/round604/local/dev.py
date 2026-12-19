from points import *
import json
def cases():
    data=np.load('../compact/dev.npz')['raw']
    rng=np.random.default_rng(604)
    for i,q in enumerate(json.load(open('../compact/prior563.json'))['cases']):
        L,R=[complex(*q[k]) for k in ('left','right')]
        for t in (0,60,120):
            gain=rng.uniform(.8,1.2)
            yield gain*data[t:t+361,:,i],t,L,R,gain
I=np.eye(4)
sets={'three':P[:2], 'cross':I[[2]]-I[[3]],'axial':I[[0,2]],'single':I[[2]],'all':I}
if __name__=='__main__':
    m=Model((260,))
    for tag,M in sets.items():
        s={}
        for x,t,L,R,g in cases():
            for j,b in [(0,None),(1,None),(2,None),(3,None),(1,(.68,.92)),(1,(.3,.95))]:
                ctx=m.context(x,M,t,j,b)
                for mask in [0,1]:
                    l,r,*_=m.inputs(ctx,260,g,mask)
                    s.setdefault((j,b,mask),[]).append(max(abs(l-L),abs(r-R)))
        for k in sorted(s,key=lambda v:max(s[v]))[:4]:
            print(tag,k,'mean/max',np.mean(s[k]),max(s[k]))
