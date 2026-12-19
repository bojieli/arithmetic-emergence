import sys,numpy as np,csv
from pathlib import Path
from functools import lru_cache
from scipy.signal import butter,sosfiltfilt,hilbert
from bank import open_bank
sys.path.insert(0,'../../round796/causal')
from run import V,phase,run
from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location('vol','../../round847/volume/score.py')
vol=module_from_spec(spec);spec.loader.exec_module(vol)
U=.713625356
t=np.arange(241)
windows=(40,60)
tags=['.48','.40']
sgn=['.0003','-.0003']
def prefix(m,g):
    return f'balanced_{m}_.02_{g}_240'
def current(m,g):
    return (Path('../../round847/volume') if g=='0' else Path('.'))/prefix(m,g)
def control(m,g):
    return (Path('../../round806/finest') if m=='0' else Path('../../round844/speed') if g=='0' else Path('../../round846/response'))/(prefix(m,g)+'.txt')
def series(x,s):
    z=s@V
    q=phase(s.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5))
    p,d=run(z,24)
    f=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
    filt=sosfiltfilt(f,np.pad(z,((96,96),(0,0)),mode='reflect'),axis=0)
    h=phase(hilbert(filt,axis=0)[96:-96])
    assert np.isfinite(h).all()
    return x,h,p,q,d
def regress(raw,lo):
    x,h,p,q,d=raw
    s=slice(lo,241-lo)
    z=(t[s]-120)/100
    v,w,wc,wq=np.polyfit(z,np.stack([x[s],h[s],p[s],q[s]],axis=1),1)[0]/100
    B=np.stack([np.ones_like(z),z,z*z],1)
    H=np.stack([np.cos(200*w*z),np.sin(200*w*z)],1)
    M=np.c_[B,H,H*z[:,None]]
    Y=np.column_stack([x,h,p,q])[s]
    fit=lambda matrix:np.linalg.lstsq(matrix,Y,rcond=None)[0][2]/10000
    ab,cb,_,_=fit(B);a,c,cc,cq=fit(M)
    a=2*a;ab=2*ab
    f=d[lo-23:241-lo-23,0];ov=d[lo-23:241-lo-23,1]
    st=np.diff(p[lo-1:241-lo])
    return dict(v=v,w=w,wc=wc,wq=wq,a=a,plain=ab,c=c,plainC=cb,causal=cc,charge=cq,
        fit=f.min(),low=sum(f<.8),overlap=ov.min(),valid=int(f.min()>=.8 and ov.min()>=.8 and st.min()>0 and st.max()<np.pi))
def metrics(r,z,plus,minus):
    odd=lambda key:(plus[key]-minus[key])/.0006
    v=z['v'];w=r['w'];ratio=np.sqrt(1-(v/U)**2)
    ap=v*v-U*U
    cp=w*v*ratio
    ae=odd('a')/ap-1
    ce=odd('c')/cp-1
    te=z['w']/w-ratio
    return dict(v=v,w=w,ratio=z['w']/w,rateErr=te,a=odd('a'),predA=ap,accErr=ae,
        aPlainErr=odd('plain')/ap-1,c=odd('c'),predC=cp,phaseErr=ce,
        cPlainErr=odd('plainC')/cp-1,cCausalErr=odd('causal')/(r['wc']*v*ratio)-1,
        cChargeErr=odd('charge')/(r['wq']*v*ratio)-1,conditional=ce-.5*ae,
        passed=int(abs(ae)<.02 and abs(ce)<.05),joint=int(abs(te)<.003 and abs(ae)<.02 and abs(ce)<.05),
        valid=min(b['valid']for b in [r,z,plus,minus]),minFit=min(b['fit']for b in [r,z,plus,minus]))
@lru_cache(None)
def axis(m,g):
    a=np.loadtxt(control(m,g))
    assert a.shape==(241,136)
    return series(a[:,1],a[:,2:127])
def archive(m,g):
    b=current(m,g)
    a=np.loadtxt(str(b)+'.txt')
    assert a.shape==(241,148) and np.array_equal(t,a[:,0])
    assert np.isfinite(a).all()
    f=control(m,g)
    common=np.max(abs(np.loadtxt(f)-a[:,:136])) if f.exists() else np.nan
    if f.exists():assert common<=1e-7
    bank=open_bank(str(b)+'.npy')
    assert bank.shape==(241,125,721) and np.isfinite(bank).all()
    error=np.max(abs(vol.sample(bank,a[:,1])-a[:,2:127]))
    assert error<1e-7
    rows=[]
    for tr,col in vol.columns.items():
        x=a[:,col]
        y=series(x,vol.sample(bank,x))
        for lo in windows:
            rows.append(dict(k=m,g=g,tr=tr,lo=lo,**regress(y,lo)))
    print('verified',m,g,common,error,flush=True)
    return rows,dict(k=m,g=g,common=common,interp=error)
def main():
    hist=[];checks=[];summary=[];interim=[];controls=[]
    for m,g in [('0','0')]+[(m,g)for m in tags for g in ['0']+sgn]:
        if all(Path(str(current(m,g))+s).is_file()for s in ('.txt','.npy')):
            rows,q=archive(m,g)
            hist.extend(rows);checks.append(q)
    vol.write('history.csv',hist);vol.write('checks.csv',checks)
    H={(z['k'],z['g'],z['tr'],z['lo']):z for z in hist}
    for m in tags:
        for lo in windows:
            old=None
            if all(control(m,g).exists()for g in sgn):
                old=[regress(axis(k,g),lo) for k,g in [('0','0'),(m,'0'),(m,sgn[0]),(m,sgn[1])]]
                controls.append(dict(k=m,lo=lo,tr='axis',**metrics(*old)))
                if m=='.48':assert abs(controls[-1]['accErr']-({40:-.055772,60:-.07889608}[lo]))<1e-7
            for tr in vol.columns:
                r,z=H['0','0',tr,lo],H[m,'0',tr,lo]
                if old:interim.append(dict(k=m,lo=lo,tr=tr,**metrics(r,z,*old[2:])))
                if all((m,g,tr,lo) in H for g in sgn):
                    metrics0=metrics(r,z,*(H[m,g,tr,lo]for g in sgn))
                    summary.append(dict(k=m,lo=lo,tr=tr,**metrics0))
                    if tr=='axis' and old:
                        assert max(abs(metrics0[k]-controls[-1][k]) for k in ['rateErr','accErr','phaseErr'])<1e-7
    for name,rows in [('controls',controls),('interim',interim),('matched',summary)]:
        vol.write(name+'.csv',rows)
        print(name,'k lo tr v rateErr accErr phaseErr plainA causalPhase conditional pass valid')
        for row in rows:
            if name=='matched' or row['tr'] in ['axis','K55']:
                print(*list(row.values())[:3],*(f"{row[k]:.8f}" for k in ['v','rateErr','accErr','phaseErr','aPlainErr','cCausalErr','conditional']),row['passed'],row['valid'])
if __name__=='__main__':main()
