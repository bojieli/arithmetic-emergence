import sys,csv
sys.path[:0]=['../../round950/age','../../round941/intrinsic']
import ages
from integrate import *
def rms(x):return np.mean(np.square(x),axis=0)**.5
@lru_cache(None)
def windows(q,unit):
    a,y=train_data(q)
    c=coord(train_data(unit)[0])
    p=phase(a,'project')
    ep=.001
    diff=lambda fn:(fn(a+ep*y)-fn(a-ep*y))/(2*ep)
    f=lambda a:V.features(a)[:,1:]
    dh=diff(lambda a:phase(a,'project'))
    dz=CubicSpline(p,np.column_stack([c,f(a)]))(p,1)*dh[:,None]
    Z=np.column_stack([dz[:,0],diff(f)-dz[:,1:]])
    pairs=np.searchsorted(c,(np.arange(32,250.1,.5)[:,None]+np.array([0,10]))*2*np.pi)
    return np.array([obs(c[i:j],Z[i:j])for i,j in pairs])
@lru_cache(None)
def weights(src,unit,n):
    assert unit in src
    z=np.vstack([windows(s,unit)for s in src])
    y=z[:,0];x=z[:,1:1+n];norm=rms(x)
    b=np.linalg.lstsq(x/norm,y,rcond=.001)[0]/norm
    return np.r_[b,np.zeros(5-n)]
def model(kind,q):
    if kind=='own':return 'l',coeff(q)
    if kind=='raw':return 'l',np.zeros(5)
    if kind.startswith('out'):
        src='lmp'.replace(q,'')
        u=src[0]
        return u,weights(src,u,int(kind[-1]))
    return kind[0],weights(kind,kind[0],5)
@lru_cache(None)
def align(q,site,u,tag,n):
    a=iso(q,site) if not tag else record(tag,q,site,n)
    b=iso(q,site)
    c=coord(iso(u,site))
    p=phase(a,'project')
    d=interp(phase(b,'project'),np.column_stack([c,V.features(b)[:,1:]]),p)
    assert min(np.diff(p))>0 and min(np.diff(d[:,0]))>0
    return d[:,0],V.features(a)[:,1:]-d[:,1:],c
def signal(q,site,kind,tag,n):
    u,b=model(kind,q)
    c,x,z=align(q,site,u,tag,n)
    den=1+x@b
    assert min(den)>0
    return np.stack([c,c[0]+cumulative_trapezoid(1/den,c,initial=0)],1),z
@lru_cache(None)
def inverse(q,site,kind):
    r,_=signal(q,site,kind,'',1080)
    return [CubicSpline(y,np.arange(len(y)),extrapolate=False) for y in r.T]
def rate(kind):
    i=[];s=[];o=[];by={q:[]for q in 'lmp'};wm=[]
    for tags,n,qs,intervals in suite():
        allsigned=[]
        for tag in tags:
            rates=[]
            for q in qs:
                r,c=signal(q,0,kind,tag,n)
                rate=scored(np.arange(n+1),r,c[:n+1],intervals)
                i.extend(rate);by[q].extend(rate);rates.append(rate)
            rates=np.array(rates)
            d=rates[1:]-rates[:1]
            s.extend(d.reshape(-1,2));allsigned.append(d)
        odd=allsigned[0] if len(tags)==1 else (allsigned[0]-allsigned[1])/2
        wm.extend(odd[0]);o.extend(odd.reshape(-1,2))
    return np.array([rms(x)for x in [i,s,o,wm,*by.values()]])
@lru_cache(None)
def point(tag,n,starts,weights,depth):
    return ages.point(np.arange(n+1),starts,weights,depth)
def archive(site,kind):
    rows=[]
    for case,tags,qs,n,starts,w,e in ages.cases():
        for tag,sign in zip(tags,[1,-1]):
            prediction=point(tag,n,tuple(starts),tuple(w),sign*e)
            vals=[]
            for q in qs:
                r,c=signal(q,site,kind,tag,n)
                values=(np.stack([f(a) for f,a in zip(inverse(q,site,kind),r.T)],1)-np.arange(n+1)[:,None])*1e6
                assert np.isfinite(values[:-7]).all()
                if kind=='own':
                    assert np.max(abs(values[:-7]-ages.load(tag,q,n,site)[:-7]))<1e-4
                vals.append(values)
                for diff in range(1+(q!='l')):
                    x=values-vals[0] if diff else values
                    stats=ages.stats(x,prediction*(1-diff),np.arange(n+1),starts[0]-30,starts[-1]+150,n-8)
                    rows.append(dict(case=case,tag=tag,site=site,kind=kind,q=q,diff=diff,**stats))
    return rows
def main():
    kinds=['own','lmp','out5','out1','out3','p','m','l','lm','lp','mp']
    for src in ['l','m','p','lm','lp','mp','lmp']:
        b=weights(src,src[0],5)
        err=[]
        for q in 'lmp':
            z=windows(q,src[0]);err.append(rms(z[:,0]-z[:,1:]@b)/rms(z[:,0]))
        print('fit',src,'coef',b.round(6),'training or transfer relative tangent errors',np.round(err,4))
    for kind in kinds:
        print('rate',kind,'individual signed odd wmOdd W M P raw corrected',rate(kind).T.round(3))
    rows=[]
    for site in (1,0):
        for kind in kinds:
            data=archive(site,kind);rows.extend(data)
            print('age',site,kind,'absolute passage clearance tail slope, W M P tail, diff tail, R875 even bias W M')
            for pre in ['raw','fixed']:
                def sel(qs,metric='tail',d=0,cs=None):
                    return [r[pre+metric]for r in data if r['diff']==d and r['q'] in qs and (cs is None or r['case']==cs)]
                print(pre,np.round([rms(sel('lmp',k))for k in ['passRMS','passEnd','tail','tailRate']]+[rms(sel(q))for q in 'lmp']+[rms(sel('mp',d=1))]+[np.mean(sel(q,cs='return'))for q in 'lm'],2))
    with open('ages.csv','w')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
