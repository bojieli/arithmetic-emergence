import sys
sys.path.insert(0,'../../round926/reference')
from one import *
def panels(ids):
    s=readings(ids,'l')
    return [(q,w,y0)for _,w,q,y in s for y0 in y]
def draw(rng):
    return rng.uniform(-1,1,(10,5))*np.array([.02,1e-4,1e-4,1e-5,1e-4])
def stamp(w,b,kind):
    x=w+b[0]+b[1]*w
    if kind=='quadratic':x+=b[2]*w*w/480
    if kind=='late':x+=b[3]*np.maximum(w-90,0)
    if kind=='cubic':x+=b[4]*w**3/(3*240**2)
    return x
def calibrate(q,u,y,model,ref,turns=12):
    if model==0:return u,np.zeros(3)
    stop=np.searchsorted(y,turns*2*np.pi)
    if stop>=len(y):raise ValueError('not enough observations')
    k=slice(np.searchsorted(y,2*np.pi),stop)
    w0=interp(ref[q],ref['l'],y[k],16)
    assert np.all(np.isfinite(w0))
    a=np.column_stack([np.ones(len(w0)),w0,w0*w0/480])
    b=np.zeros(3)
    b[:model+1]=np.linalg.lstsq(a[:,:model+1],u[k]-w0,rcond=None)[0]
    assert np.all(1+b[1]+u*b[2]/240>0)
    return 2*(u-b[0])/(1+b[1]+np.sqrt((1+b[1])**2+b[2]*(u-b[0])/120)),b
def estimate_one(s,model,ref,turns=12):
    curves=[];pars=[]
    for q,u,y in s:
        w,b=calibrate(q,u,y,model,ref,turns)
        X=interp(ref['l'],ref['c'],w,16);Y=interp(ref[q],ref['c'],y,16)
        if not curves:target=X
        valid=np.isfinite(X)&np.isfinite(Y)
        x=X[valid];d=(Y-X)[valid]
        assert np.all(np.diff(x)>0)
        curves.append(interp(x,d,target,4))
        pars.append(b)
    v=np.array(curves)
    return v[6:]-v[5]-v[1:5]+v[0],target,np.array(pars)
def distort(s,b,kind):
    return [(q,stamp(w,z,kind),y)for (q,w,y),z in zip(s,b)]
def row(s,model,ref,ids,targets,dist,turns=12,check=False):
    z,x,b=estimate_one(s,model,ref,turns)
    err=np.abs((b-dist)*[1,1e6,1e6]).max(0)
    if check:
        for cut in [380,540,640]:
            short=[]
            for (q,u,y),i in zip(s,[ids[0]]+[ids[1]]*4+[ids[2]]+[ids[3]]*4):
                j=i.searchsorted(cut);short.append((q,u[:j],y[:j]))
            zp,xp,bp=estimate_one(short,model,ref,turns)
            assert np.max(abs(bp-b))<1e-12
            val=np.isfinite(zp)
            assert np.max(abs(zp-z[:,:len(xp)])[val])<1e-9
    return dict(off=err[0],gain=err[1],quad=err[2],**scores(z,[x],ids[0],targets))
def summary(rows):
    for tag in dict.fromkeys(u['case']for u in rows):
        a=[q for q in rows if q['case']==tag]
        print(tag,'gain quad max',np.round(np.max([[z['gain'],z['quad']]for z in a],0),6),end=' ');show(a)
def targets0():
    f,r=data()
    return contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
def main():
    targets=targets0();ref=calibration([donor(k)for k in 'lm'])
    rng=np.random.default_rng(933)
    rows=[];audit=[]
    for j in range(100):
        ids=schedules('drop',rng,j);s=panels(ids);b=draw(rng)
        for (q,w,y),i in zip(s,[ids[0]]+[ids[1]]*4+[ids[2]]+[ids[3]]*4):
            stop=y.searchsorted(24*np.pi)
            audit.append((i[stop],stop-y.searchsorted(2*np.pi),max(abs(y[:stop]-np.unwrap(np.angle(base(q)))[i[:stop]]))))
        for kind,models in [('clean',[0,1,2]),('affine',[0,1,2]),('quadratic',[0,1,2]),('late',[1,2]),('cubic',[2])]:
            pars=b.copy() if kind!='clean' else b*0
            if kind!='quadratic':pars[:,2]=0
            obs=distort(s,pars,kind)
            for model in models:
                rows.append(dict(case=kind+str(model),j=j,**row(obs,model,ref,ids,targets,pars[:,:3],check=j<3)))
    print('startup crossing, count, phase mismatch',np.min(audit,axis=0),np.max(audit,axis=0))
    store('scores.csv',rows);summary(rows)
if __name__=='__main__':main()
