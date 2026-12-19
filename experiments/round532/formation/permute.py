from score import *
from fixed import adjust
def width(n):
    if n%20<=4:return 100
    return 80 if n%20<=6 else 120
D=[r for r in csv.DictReader(open('scores2.csv')) if r['model']=='central' and r['name'].startswith('random') and r['ch']=='1' and r['b']=='12000' and r['T']=='2000']
N=len(D)
assert N==16
S=np.array([width(int(r['name'][-3:])) for r in D])
Y=[np.load('test/'+r['name']+'.npz')['y'] for r in D]
def predict(L):
    return np.array([adjust('central',y[(y[:,0]>=12000-L)&(y[:,0]<12000),14].mean()) for y in Y])
def score(w):
    v=np.array([float(r['observed']) for r in D])
    ok=np.array([int(r['gate']) for r in D])
    frac=np.abs(w[None,:]/v[:,None]-1)
    peak=np.zeros_like(frac)
    for i,y in enumerate(Y):
        u,_=fields(y,1)
        i0=np.flatnonzero(u<12000)[-1]
        idx=np.flatnonzero((u>=12000)&(u<14000))
        peak[i]=np.max(abs((u[idx,None]-u[i0])*w-2*np.pi*(idx[:,None]-i0)),axis=0)
    return frac,(peak<1)&(frac<.001)&(ok[:,None]>0)
def summarize(L):
    w=predict(L)
    f,p=score(w)
    print(L,'ppm,pass',np.median(f.diagonal())*1e6,np.trace(p))
    return f,p
summarize(200)
summarize(500)
f,p=summarize(2000)
assert np.allclose(f.diagonal(),[float(r['frac']) for r in D]) and np.all(p.diagonal()==[int(r['passed']) for r in D])
R=np.random.default_rng(532)
for groups in ([np.arange(N)],[np.where(S==w)[0] for w in np.unique(S)]):
    idx=np.zeros((20000,N),int)
    for g in groups:idx[:,g]=g[np.argsort(R.random((len(idx),len(g))),axis=1)]
    rate=np.median(f[np.arange(N),idx],axis=1)
    passed=p[np.arange(N),idx].sum(axis=1)
    print(len(groups),'groups median ppm,pass tail_rate,tail_pass',np.median(rate)*1e6,np.median(passed),(np.count_nonzero(rate<=np.median(f.diagonal()))+1)/20001,(np.count_nonzero(passed>=np.trace(p))+1)/20001)
for r,s in zip(D,S):
    print(r['name'],s,r['gate'],r['passed'],*['%.7g'%float(r[k]) for k in ('power','pred','observed','frac','peak','amp','jitter')])
