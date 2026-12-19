from masks import *
from scipy.interpolate import make_interp_spline
def emit(x,q,cal,weights):
    p=phase(x,'project')
    if np.any(np.diff(p)<=0):raise ValueError('alias')
    fields=interp(*cal[q],p)
    delta=V.features(x)[:,1:]-fields[:,1:]
    g=delta@weights(q)
    c=fields[:,0]
    assert np.min(np.diff(c))>0 and np.min(1+g)>0
    return np.stack([c,c[0]+cumulative_trapezoid(1/(1+g),c,initial=0)],1)
def scored(ids,r,c,windows,turn=False):
    out=[]
    for lo,hi in windows:
        selector=r[:,0]/(2*np.pi) if turn else ids
        use=(selector>=lo)&(selector<=hi)
        assert np.sum(use)>4
        z=c[use];a=r[use]-z[:,None]
        wt=np.r_[np.diff(z),0]+np.r_[0,np.diff(z)]
        u=z-np.average(z,weights=wt)
        out.append((wt*u)@a/((wt*u)@u)*1e6)
    return np.array(out)
def evaluate(cached,cal,rng,cap,turn=False,detail=False):
    raw=[];signed=[];joint=[]
    for names,N,qs,windows in suite():
        if turn:windows=[(35,46),(39,46)]+([(47,58),(58,69)] if N==1080 else [])
        rec=[]
        for tag in names:
            row=[]
            for q in qs:
                ids=gap(rng,N,cap)
                c,g=cached[tag,q]
                a=c[ids]
                r=np.stack([a,a[0]+cumulative_trapezoid(g[ids],a,initial=0)],1)
                row.append(scored(ids,r,cal['l'][1][ids,0],windows,turn))
            rec.append(row)
        x=np.array(rec)
        s=x[:,1:]-x[:,:1]
        j=s[0] if len(rec)==1 else (s[0]-s[1])/2
        if detail:print(names[0],np.round(j,3))
        raw.extend(x.reshape(-1,2));signed.extend(s.reshape(-1,2));joint.extend(j.reshape(-1,2))
    return np.array([V.rms(x)for x in [raw,signed,joint]])
def cache(cal,fn):
    values={}
    for names,N,qs,windows in suite():
        for tag in names:
            for q in qs:
                x=record(tag,q,0,N)
                a=emit(x,q,cal,fn)
                b=emit(x[:507],q,cal,fn)
                assert max(abs(a[:len(b)]-b).ravel())<1e-9
                d=interp(*cal[q],phase(x,'project'))
                c=d[:,0];g=1/(1+(V.features(x)[:,1:]-d[:,1:])@fn(q))
                for k in [2,3,5]:
                    ids=gap(np.random.default_rng(13),N,k)
                    th=emit(x[ids],q,cal,fn)
                    assert np.max(abs(th[:,1]-c[0]-cumulative_trapezoid(g[ids],c[ids],initial=0)))<1e-8
                values[tag,q]=c,g
    return values
def main():
    cal=tables(np.arange(1081))
    for fn in [V.coeff,coeff]:
        rng=np.random.default_rng(942)
        cached=cache(cal,fn)
        for turn in [False,True]:
            print(fn.__module__,turn,evaluate(cached,cal,rng,0,turn,True))
            for cap in [-1,2,3,5]:
                a=np.array([evaluate(cached,cal,rng,cap,turn)[2]for _ in range(100)])
                print(cap,sum(a[:,1]<a[:,0]/2),np.round(np.percentile(a,[5,50,95],axis=0),3))
    for q in 'lmp':
        z=iso(q)
        idx=np.arange(1001)
        for scale in [.9968345,1.0031655]:
            obs=scale*(1+make_interp_spline(np.arange(len(z)),z,k=7)(idx*scale))-1
            a=emit(obs,q,cal,coeff)
            print(q,scale,scored(idx,a,cal['l'][1][idx,0],[(540,900)]),'target',1e6*(scale-1))
if __name__=='__main__':main()
