import sys
sys.path[:0]=['../../round810/local','../../round804/events','../../round796/causal']
import numpy as np
from run import V,phase,run,c,Path,hilbert,sosfiltfilt,butter,csv,lru_cache
from events import masks
from envelope import bounds
from detector import multiple,ticks
def path(law,tag,m):
    if tag=='old':
        p='792/mixing' if m!='.30' else '795/speeds'
        return Path('../../round'+p)/f"{law}_{dict(zip(['0','.30','.50'],['rest','.30','boost']))[m]}_.04_1_240.txt"
    p='809/translation' if tag!='0' else '802/center'
    return Path('../../round'+p)/f'{law}_{m}_.04_{tag}_240.txt'
def cases():
    for law in ['tour','balanced']:
        for tag in ['old','0','01','10','22']:
            for m in ['0','.30','.50']:
                if path(law,tag,m).exists():yield law,tag,m
@lru_cache(None)
def record(law,tag,m):
    a=np.loadtxt(path(law,tag,m))
    assert np.array_equal(a[:,0],np.arange(241))
    x=a[:,2:127];z=x@V
    p,d=run(z,24)
    assert np.max(abs(run(z[:107],24)[0][23:]-p[23:107]))<1e-10
    f=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
    h=phase(hilbert(sosfiltfilt(f,np.pad(z,((96,96),(0,0)),mode='reflect'),axis=0),axis=0)[96:-96])
    raw=phase(x.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5))
    return a,z,p-p[40],h-h[40],raw-raw[40],d
def save(name,rows):
    with open(name+'.csv','w') as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
def score(law,tag,m):
    a,z,p,h,q,d=record(law,tag,m)
    _,_,r,rh,_,rd=record(law,tag,'0')
    t=np.arange(len(p))
    assert np.all(np.diff(r[40:])>0)
    age=np.array([np.interp(p[i],r[40:i+1],t[40:i+1]-40,left=np.nan,right=np.nan) if i>=40 else np.nan for i in t])
    u=.739785923 if law=='tour' else c
    e=.7329040557936435 if law=='tour' else .7147721240304216
    for end in [200,240]:
        s=slice(40,end+1)
        late=slice(160,241)
        slope=lambda y,s=s: np.polyfit(t[s],y[s],1)[0]
        v=slope(a[:,1]);ratio=slope(p)/slope(r)
        target=lambda u:np.sqrt(1-(v/u)**2)
        err=age[s]-target(u)*(t[s]-40)
        peak=lambda y:np.max(abs(y))
        step=np.diff(p[23:end+1])
        fit,overlap=np.min(d[:end-22,:2],axis=0)
        valid=fit>=.8 and overlap>=.8 and np.min(step)>0 and np.max(step)<np.pi
        drift=peak(p[s]-h[s]);rest=peak(r[s]-rh[s])
        early=ratio-target(u)
        terminal=slope(p,late)/slope(r,late)-np.sqrt(1-(slope(a[:,1],late)/u)**2)
        yield dict(law=law,tag=tag,m=m,end=end,v=v,ratio=ratio,acErr=early,empErr=ratio-target(e),refRatio=slope(h)/slope(rh),drift=drift,restDrift=rest,raw=peak(q[s]-p[s]),age=peak(err),final=err[-1],missing=sum(np.isnan(err)),terminal=terminal,fit=fit,overlap=overlap,valid=int(valid),passed=int(valid and drift<.25 and rest<.25 and abs(early)<.003 and peak(err)<1))
def shifts(law,tag,m):
    if tag=='old':return
    a,_,p,*_=record(law,tag,m)
    b,_,q,*_=record(law,'old' if tag=='0' else '0',m)
    for end in [200,240]:
        s=slice(40,end+1)
        peak=lambda y:np.max(abs(y[s]))
        yield dict(law=law,tag=tag,m=m,end=end,x=peak(a[:,1]-b[:,1]),phase=peak(p-q),terminal=p[end]-q[end],centroidgap=peak(a[:,1]-a[:,127]),trackerCheck=peak(a[:,127]-b[:,1]) if tag=='0' else np.nan)
def subsample(law,tag,m,ts,g):
    a,z,p,*_=record(law,tag,m)
    x=a[:,2:127];stats={200:[],240:[]}
    block=[]
    for t in ts:
        idx=np.arange(1,len(t))[:,None]+np.arange(-7,1)
        block.append(np.where(idx>=0,t[idx.clip(min=0)],-1))
    u,inv=np.unique(np.concatenate(block),axis=0,return_inverse=True)
    valid=u>=0
    vals=multiple(np.where(valid[:,:,None],x[u],0.),valid)[inv.ravel(),:2]
    j=0
    for i,t in enumerate(ts):
        r=np.vstack([np.zeros(2),np.cumsum(vals[j:j+len(t)-1],axis=0)])
        j+=len(t)-1
        if i==0:assert np.max(abs(r-ticks(x[t])[:,:2]))<1e-6
        from events import angle
        w=np.r_[0.,np.cumsum(angle(z[t[1:]],z[t[:-1]]))]
        y=np.column_stack([w,r])
        for end in stats:
            s=t<=end;ref=p[t[s]]
            err=y[s]-ref[:,None]
            event=np.floor(y[s][-1]/(2*np.pi))-np.floor(ref[-1]/(2*np.pi))
            stats[end].append(np.stack([np.max(abs(err),axis=0),err[-1],event]))
    for end in stats:
        for k,method in enumerate(['mass','all','plane']):
            drift,final,event=np.array(stats[end])[:,:,k].T
            yield dict(law=law,tag=tag,m=m,cap=g,end=end,method=method,N=len(drift),maxdrift=max(drift),nslip=sum(drift>=np.pi),nfail=sum(drift>=.25),nwrong=sum(event!=0),meanend=np.mean(final))
def envelope(law,tag,m):
    _,z,p,*_=record(law,tag,m)
    for g in range(1,11):
        lo,hi=bounds(z[40:],p[40:],g)
        for end in [200,240]:
            j=end-40
            yield dict(law=law,tag=tag,m=m,end=end,cap=g,peak=max(-min(lo[:j+1]),max(hi[:j+1])),wrong=int(any(np.floor((p[end]+a[j])/(2*np.pi))!=np.floor(p[end]/(2*np.pi))for a in [lo,hi])))
if __name__=='__main__':
    assert len(list(cases()))==27
    for name,method in [('rates',score),('shifts',shifts),('bounds',envelope)]:
        save(name,[r for f in cases()for r in method(*f)])
    rng=np.random.default_rng(804)
    events=[]
    for g in [5,1,7,10]:
        ts=masks(g,rng)
        events.extend([r for f in cases() for r in subsample(*f,ts,g)])
    save('events',events)
