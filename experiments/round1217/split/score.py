import numpy as np,csv
from scipy.interpolate import PchipInterpolator
rows=[]
def path(q,m):
    j=3+6*m
    x=q[:,j]
    pos=v=0
    for i in range(18,len(x)-1):
        old=v
        v+=(1-np.exp(-.25/6))*(np.clip(q[i-16,j+5],-.5,.5)-v)
        pos+=.25*np.clip(v+10.25*(v-old)/.25,-.5,.5)
        assert abs(x[i+1]-pos)<1e-9
    assert np.max(abs(np.diff(x)))<.25*np.sqrt(.95)
    return x,np.r_[0,np.sqrt(.25**2-np.diff(x)**2/.95).cumsum()]
def test(h,A,eta,solo):
    a,b=[np.loadtxt(f'{h}_{A}_{e}.dat') for e in (-1,eta)]
    assert a.shape==b.shape==(865,24)
    if A==1 and eta==0:
        ref=np.loadtxt(f'../../round1216/field/{h}_1.dat')
        err=np.max(np.abs(ref[:865,13:18]-b[:,3:8]))
        assert err<1e-10,err
    t=b[:,0]
    work=np.max(abs(b[:,1]-b[0,1]-b[:,2]))/b[0,1]
    ii,jj=np.triu_indices(321,1);ii+=512;jj+=512
    ages=[];paths=[];positions=[];stats={}
    for k in (1,2):
        m=k if solo else 0
        x,U=path(b,m)
        assert max(abs(a[:,3+6*m]))<1e-8
        positions.append(x)
        paths.append(U)
        j=3+6*m+1+2*(k-1)
        ph=[];amp=[]
        for q in (a,b):
            z=q[:,j]-1j*q[:,j+1]
            ph.append(np.unwrap(np.angle(z/z[0])))
            amp.append(min(abs(z/z[0])))
        inc=np.diff(ph,axis=1)
        reading=PchipInterpolator(ph[0],t,extrapolate=False)(ph[1])
        ages.append(reading)
        stats.update({f'v{k}':np.polyfit(t[512:833],x[512:833],1)[0]/np.sqrt(.95),
                      f'ret{k}':min(b[512:833,21+m]),f'amp{k}':min(amp),f'min{k}':inc.min(),f'max{k}':inc.max()})
    spans=np.array([u[jj]-u[ii] for u in paths])
    indicated=np.array([z[jj]-z[ii] for z in ages])
    errors=(indicated/spans-1)*1e6
    eligible=spans>=32
    both=eligible.all(axis=0)
    d=errors[:,both]
    e=np.vstack([d,d[1]-d[0]])
    delta=(spans[1,both]-spans[0,both])/spans[:,both].mean(axis=0)
    absolute=(indicated[1,both]-indicated[0,both])/spans[:,both].mean(axis=0)
    peaks=e[np.arange(3),np.argmax(abs(e),axis=1)]
    bad=((np.abs(e)>500)|~np.isfinite(e)).any(axis=0).sum()
    ok=bad==0
    for k in (1,2):
        own=errors[k-1,eligible[k-1]]
        stats[f'own{k}']=np.max(np.abs(own))
        stats[f'bad{k}']=np.count_nonzero((abs(own)>500)|~np.isfinite(own))
        ok &= stats[f'bad{k}']==0 and stats[f'ret{k}']>.5 and stats[f'v{k}']>.14 and stats[f'amp{k}']>.05 and stats[f'min{k}']>0 and stats[f'max{k}']<np.pi
    result=dict(h=h,A=A,eta=eta,path='separate' if solo else 'common',
                first=peaks[0],second=peaks[1],pair=peaks[2],bad=bad,n=both.sum(),passall=int(ok),
                properppm=max(abs(delta))*1e6,rawppm=max(abs(absolute))*1e6,
                xgap=positions[0][832]-positions[1][832],work=work,**stats)
    print(h,A,eta,result['path'],*[round(result[k],4) for k in ('first','second','pair','bad','n','passall','v1','v2','xgap','ret1','ret2','properppm','rawppm','own1','own2')])
    rows.append(result)
for h in (.25,.125):
 for A in (1,.0625):
    for eta in (0,.1,.25,.7):
        for solo in (False,True):test(h,A,eta,solo)
with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
