from sparse import *
import json
def archive():
    data=np.load('../compact/archive.npz')['raw']
    rng=np.random.default_rng(606)
    for i,q in enumerate(json.load(open('../compact/archive.json'))['cases']):
        L,R=[complex(*q[k]) for k in ('left','right')]
        t=rng.integers(121)
        gain=rng.uniform(.8,1.2)
        yield gain*data[t:t+361,:,i],t,L,R,gain,q['distance']
if __name__=='__main__':
 m=Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290))
 s={}
 for x,t,L,R,g,D in archive():
    for tag,(d,l,r,b,y,i,h,margin) in sparse(m,x):
        s.setdefault(tag,[]).append([abs(i-t-400),d-D,h/g-1,max(abs(l-L),abs(r-R)),margin])
 for tag,a in s.items():
    e=abs(np.array(a))
    print(tag,'max t D g A',*e.max(axis=0)[:4],'margin min',min(e[:,4]),'hits',sum(np.all(e[:,:4]<[1,1,.01,.02],axis=1)))
    if tag in ['three','axial','single']:print(np.array(a))
