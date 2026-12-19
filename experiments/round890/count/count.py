import numpy as np,sys,csv
from functools import lru_cache
sys.path.insert(0,'../../round860/memory')
import score as ref
sys.path.insert(0,'../../round810/local')
from detector import ticks
def store(path,rows):
    with open(path,'w') as f:
        d=csv.DictWriter(f,fieldnames=list(rows[0]));d.writeheader();d.writerows(rows)
@lru_cache(None)
def samples(tag,q):
    a=np.load(f'../../round860/memory/{tag}_{q}200_.04_1080_2.npy')
    assert a.shape==(1081,2,125)
    return a
def detector(signal,kind):
    if kind=='learned':return ticks(signal)[:,1]
    if kind=='oriented':
        y=signal-signal.mean(axis=1,keepdims=True)
        a=y[0]/np.linalg.norm(y[0]);b=y[1]-a*(a@y[1]);b/=np.linalg.norm(b)
        z=(y@a+1j*(y@b))[:,None]
    if kind=='charged':
        z=signal.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
    return np.r_[0.,np.cumsum(np.angle(np.sum(z[1:]*z[:-1].conj(),axis=1)))]
def phases(ids,site=0,kind='charged',tag='pulse'):
    return np.array([detector(samples(r,q)[ids,site],kind) for q in ['l','m'] for r in ['isolated',tag]])
def lagrange(x,y,u,n,delay=0):
    # emitted at j, estimates event j-delay using j-n+1 through j inclusive
    v=np.full_like(u,np.nan)
    j=np.arange(n-1,len(u))
    ix=j[:,None]+np.arange(1-n,1)
    xi=x[ix];yi=y[ix]
    d=xi[:,:,None]-xi[:,None,:]
    num=(u[j-delay,None]-xi)[:,None,:]
    k=np.arange(n);d[:,k,k]=1
    w=num/d;w[:,k,k]=1
    v[j-delay]=np.sum(np.prod(w,axis=2)*yi,axis=1)
    return v
def compare(p,n=4,delay=0):
    w,a,m,b=p
    assert min(np.diff(w))>0 and min(np.diff(m))>0
    return lagrange(m,w,b,n,delay)-a,b-lagrange(w,m,a,n,delay)
def ordinal(p,n=4,delay=0):
    w,a,m,b=p
    # Ordinal units represent equal intervals only for a regular record.
    i=np.arange(len(w),dtype=float)
    return lagrange(m,i,b,n,delay)-lagrange(w,i,a,n,delay)
def masks():
    rng=np.random.default_rng(890)
    yield 'dense',0,ref.t
    for n in [2,3]:
        yield 'stride'+str(n),0,ref.t[::n]
    for n in [2,5]:
        for j in range(100):
            yield 'gap'+str(n),j,np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,n+1,1080))],1080))
def evaluate(t,y,target):
    good=np.isfinite(y)
    s=(t>=720)&good
    slopes=[]
    for i in [540,720,900]:
        v=(t>=i)&(t<=i+180)&good
        slopes.append(np.polyfit(t[v],y[v],1)[0])
    a,b,c=slopes
    obs=y[s]
    switches=t[s][:-1][np.diff(np.sign(obs))!=0]
    return dict(a=a,b=b,c=c,sign=int(a>0>b and c<0),near=int(np.max(abs(slopes-np.array([17.20091541,-24.64987994,-17.19310484])))<4),rms=np.mean((obs-target[t[s]])**2)**.5,early=obs[0],last=obs[-1],end=int(obs[0]>0>obs[-1]),flips=len(switches),final=switches[-1] if len(switches) else np.nan)
def report():
    y=ref.age('m')[1]-ref.age('l')[1]
    p0=phases(ref.t)
    rw,rm=p0[[0,2],-1]/1080
    print('evaluator w,m',rw,rm)
    rows=[];paths={'frame':ref.t,'ref':y}
    for site in [0,1]:
        for kind in ['charged','learned','oriented']:
            if site and kind!='charged':continue
            for mask,j,t in masks():
                if (site or kind!='charged') and mask!='dense':continue
                p=phases(t,site,kind)
                if mask=='dense':
                    print(site,kind,'min isolated step',np.min(np.diff(p[[0,2]])),'pulse minus isolated after 540',np.min(p[1::2,540:]-p[::2,540:]),np.max(p[1::2,540:]-p[::2,540:]))
                    for m in [75,500,721,920,1022]:
                        short=phases(t[:m],site,kind)
                        assert np.max(abs(short-p[:,:m]))<1.e-9
                        assert np.max(abs(compare(short)[0][3:]-compare(p)[0][3:m]))<1.e-9
                    if site==1:
                        for a,(q,r) in zip(p,[(q,r)for q in ['l','m'] for r in ['isolated','pulse']]):
                            assert max(abs(a-ref.get(r,q)[:,1,6]))<1e-8
                if min(np.diff(p[[0,2]]).ravel())<=0:continue
                def save(name,z):
                    val=z*1e6
                    if not site and kind=='charged' and mask=='dense':paths[name]=val
                    rows.append(dict(site=site,counter=kind,mask=mask,j=j,method=name,**evaluate(t,val,y)))
                for n,d in [(2,0),(3,0),(4,0),(6,0),(8,0),(4,1),(8,3)]:
                    A,B=compare(p,n,d)
                    tag=str(n)+('d'+str(d) if d else '')
                    save('W'+tag,A/rw);save('M'+tag,B/rm)
                    save('avg'+tag,(A/rw+B/rm)/2)
                    if not d and n in [2,4]:
                        save('index'+tag,ordinal(p,n)*1080/(len(t)-1))
                w,a,m,b=p
                save('raw',(b-m)/rm-(a-w)/rw)
                save('whole',((b//(2*np.pi)-m//(2*np.pi))/rm-(a//(2*np.pi)-w//(2*np.pi))/rw)*2*np.pi)
    store('scores.csv',rows)
    np.savetxt('paths.csv',np.stack(list(paths.values())).T,delimiter=',',header=','.join(paths),comments='',fmt='%.10g')
if __name__=='__main__':report()
