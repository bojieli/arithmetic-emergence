import numpy as np
def ticks(t,s):
    i=np.flatnonzero((s[:-1]>0)&(s[1:]<=0))
    u=t[i]+(t[i+1]-t[i])*s[i]/(s[i]-s[i+1])
    # Quadratic interpolation on uniformly spaced samples about extrema.
    pivot=np.flatnonzero((s[1:-1]-s[:-2])*(s[2:]-s[1:-1])<0)+1
    peak=s.copy()
    peak[pivot]-=(s[pivot+1]-s[pivot-1])**2/(8*(s[pivot-1]-2*s[pivot]+s[pivot+1]))
    a=np.maximum.reduceat(peak,i)[:-1]-np.minimum.reduceat(peak,i)[:-1]
    return u,a
def forecast(u,a,te,e,b,L,T,fixed=None):
    idx=np.arange(len(u))
    train=idx[(u>=b-L)&(u<b)]
    test=idx[(u>=b)&(u<b+T)]
    if len(train)<3 or len(test)<3:return np.array([np.nan]*7+[0]*3)
    def fit(i):return np.polyfit(u[i]-b,2*np.pi*i,1)
    w,p=fit(train)
    if fixed is not None:w,p=fixed,np.mean(2*np.pi*train-fixed*(u[train]-b))
    v,q=fit(test)
    err=w*(u[test]-b)+p-2*np.pi*test
    tr=train[:-1];ts=test[:-1]
    power=e[(te>=b)&(te<b+T)].min()/18.242752486263
    amp=a[ts].min()/np.median(a[tr])
    interval=np.abs(np.diff(u)[ts]/np.median(np.diff(u)[tr])-1).max()
    peak=np.abs(err).max()
    rate=abs(w/v-1)
    # Reject windows ending with no ticks or starting long after the holdout.
    covered=max(u[test[0]]-b,b+T-u[test[-1]])<1.2*np.median(np.diff(u)[tr])
    ok=covered and power>=.25 and amp>.2 and interval<.2 and rate<.001
    return np.array([w,v,peak,rate,power,amp,interval,*[ok and peak<th for th in (.1,1,2*np.pi)]])
windows=[(20000,10000,10000),(40000,10000,10000),(20000,10000,30000)]
def scores(t,s,te,e,end=50000):
    u,a=ticks(t,s)
    return np.array([forecast(u,a,te,e,*w) for w in windows+[(b,2000,2000) for b in range(12000,end,4000)]])
if __name__=='__main__':
    d=np.loadtxt('../../round490/standing/timing.txt.gz',skiprows=1)
    y=np.load('../../round490/standing/data/neutralLong.npz')['y']
    for k in [1,4,7]:
        print(k)
        r=scores(d[:,0],d[:,k],y[:,0],y[:,4],98000)
        print(r[:3],r[3:13,-3:].sum(0),r[13:,-3:].sum(0))
