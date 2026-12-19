from pathlib import Path
import hashlib,csv,sys
import numpy as np
from scipy.stats import rankdata,kendalltau
def verify():
    for line in Path('predictions.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
def measurement(f):
    if not f.exists():return None
    if sum(1 for _ in f.open())<20001:return None
    d=np.loadtxt(f)
    assert d.shape==(20001,11) and np.all(np.isfinite(d)) and np.array_equal(d[:,0],np.arange(0,10000001,500)),f
    t=d[:,0];E=d[:,5:8]*4*np.pi
    ref=np.median(E[(t>=30000)&(t<=40000)],axis=0)
    blocks=E[1:].reshape(-1,200,3).mean(1)
    cross=np.flatnonzero(blocks[:,1]<.9*ref[1])
    return [*ref,*blocks[-1],blocks[-1,1]/ref[1],100000*(cross[0]+1) if len(cross) else -1]
def ranktest(pred,frac):
    m=pred.shape[1]
    y=rankdata(-frac)
    assert np.std(y)>0
    q=pred-pred.mean(axis=0)
    d=y-y.mean()
    den=np.linalg.norm(q,axis=0)*np.linalg.norm(d)
    rho=d@q/den
    rng=np.random.default_rng(665)
    p=(1+np.count_nonzero(d[np.argsort(rng.random((100000,len(d))),axis=1)]@q>=d@q-1.e-10,axis=0))/100001
    adj=p.copy()
    idx=np.argsort(p[1:])+1
    adj[idx]=np.minimum(1,np.maximum.accumulate(np.arange(m-1,0,-1)*p[idx]))
    tau=np.array([kendalltau(y,q[:,j]).statistic for j in range(m)])
    return rho,tau,p,adj
def evaluate():
    verify()
    pred=list(csv.DictReader(open('prediction.csv')))
    assert len(pred)==16
    names=[k for k in pred[0] if k.startswith('rank_')]
    ranks=np.array([[float(r[k]) for k in names] for r in pred])
    cases=[r['case'] for r in pred]
    records=[measurement(Path(c+'_1e-05_.05.txt')) for c in cases]
    missing=[c for c,r in zip(cases,records) if r is None]
    if missing:
        print('Pending',len(missing),'of 16. No terminal scores computed.')
        print(*missing)
        return
    raw=np.array(records)
    frac=raw[:,6]
    print('case rankQuartic actualRank ref50 ref100 ref150 late50 late100 late150 retention firstUnder90')
    for r,c,k,a in zip(raw,cases,ranks[:,0],rankdata(-frac)):
        print(c,int(k),a,*['%.9g'%x for x in r])
    rho,tau,p,adjusted=ranktest(ranks,frac)
    print('predictor rho tau p pAdjusted lateE100rho top4minusBottom4')
    for j,k in enumerate(names):
        o=np.argsort(ranks[:,j],kind='stable')
        d=frac[o[:4]].mean()-frac[o[-4:]].mean()
        q=np.corrcoef(rankdata(-raw[:,4]),ranks[:,j])[0,1]
        print(k,*['%.7g'%v for v in [rho[j],tau[j],p[j],adjusted[j],q,d]])
    print('Primary passed',rho[0]>0 and p[0]<.05)
    print('Top4 mean',frac[:4].mean(),'bottom4 mean',frac[-4:].mean(),'overall mean',frac.mean(),'std',frac.std())
if __name__=='__main__':evaluate()
