import numpy as np,csv
from pathlib import Path
from launch import key,config
archive=Path('../../round1211/together')
def old(q):
    a=np.loadtxt(archive/'data'/key(q))
    assert np.array_equal(a[:,6:7],a[:,10:11]) and np.array_equal(a[:,9],a[:,13])
    return a[:,[0,1,2,6,9,7,8,11,12]]
def own(q):return np.loadtxt(Path('run')/key(q))
def arg(q):
    z=q[:,5::2]-1j*q[:,6::2]
    d=np.angle(z[1:]/z[:-1])
    assert (d>0).all() and (d<np.pi).all()
    return np.vstack([np.zeros(2),d.cumsum(axis=0)]),np.min(abs(z/z[0])),np.min(d),np.max(d)
def inv(x,y):
    # Piecewise cubic Hermite inverse with shape-preserving tangents.
    h=np.diff(x)
    r=.25/h
    m=np.zeros(len(x))
    m[1:-1]=3*(h[1:]+h[:-1])/((2*h[1:]+h[:-1])/r[:-1]+(h[1:]+2*h[:-1])/r[1:])
    m[0]=((2*h[0]+h[1])*r[0]-h[0]*r[1])/(h[0]+h[1])
    m[-1]=((2*h[-1]+h[-2])*r[-1]-h[-1]*r[-2])/(h[-1]+h[-2])
    assert y.min()>=0 and y.max()<x[-1]
    j=np.searchsorted(x,y,side='right')-1
    f=(y-x[j])/h[j]
    return (j+f*f*(3-2*f))*.25+h[j]*f*(1-f)*((1-f)*m[j]-f*m[j+1])
def audit(a,b,start=128,duration=32):
    rest,amp0,s0,f0=arg(a)
    run,amp,s1,f1=arg(b)
    assert np.array_equal(a[:,0],b[:,0]) and np.allclose(np.diff(a[:,0]),.25)
    end=833
    pos=b[:,3];t=b[:,0]
    u=np.diff(pos)/np.sqrt(.95)
    peak=max(abs(u))/.25
    assert peak<1
    tau=np.insert(np.sqrt(.25**2-u*u).cumsum(),0,0)
    age=np.array([inv(rest[:,i],run[:end,i]) for i in (0,1)])
    errors=[];lab=[];times=[]
    for i in range(4*start,end):
        j=np.arange(i+1,end)
        j=j[(tau[j]-tau[i])>=duration]
        if not len(j):continue
        ageDiff=age[:,j]-age[:,[i]]
        lab.append(1e6*(ageDiff-(t[j]-t[i]))/(tau[j]-tau[i]))
        errors.append(1e6*(ageDiff/(tau[j]-tau[i])-1))
        times.extend((i,l) for l in j)
    e=np.hstack(errors)
    e=np.vstack([e,e[1]-e[0]])
    ids=abs(e).argmax(axis=1)
    relative=e[np.arange(3),ids]
    fail=np.any(abs(e)>500,axis=0).sum()
    w=(t>=128)&(t<=208)
    tm=t[w]-t[w].mean()
    speed=tm@pos[w]/(tm@tm*np.sqrt(.95))
    work=max(abs(b[:,1]-b[0,1]-b[:,2]))/b[0,1]
    result=dict(speed=speed,first=relative[0],second=relative[1],gap=relative[2],bad=fail,n=e.shape[1],ret=min(b[w,4]),amp=min(amp,amp0),slow=min(s0,s1),fast=max(f0,f1),minLab=np.min(abs(np.hstack(lab))),maxwork=work,maxv=peak)
    return result, np.array(times), e
def show(r):
    return ' '.join(f'{v:.9g}' for v in r.values())
records=[]
with open(archive/'scores.csv') as file:
    for line in csv.DictReader(file):
        q=(float(line['h']),int(line['d']),1 if float(line['a'])==1 else float(line['a']),int(line['sign']),int(line['kind']))
        r,_,_=audit(old(q[:-1]+(0,)),old(q))
        records.append([abs(float(line[k])-r[k]) for k in r])
        assert int(line['passed'])==1 and r['bad']==0 and r['amp']>.05 and r['speed']>.14 and r['ret']>.5
print('measure order',' '.join(r.keys()))
print('archive records',len(records),'max difference',' '.join('%.5g'%x for x in np.max(records,axis=0)))
assert max(np.max(records,axis=0))<1e-5
out=[]
for h,d,amp,sign in config:
    prior=4 if h==.125 or amp!=1 or sign!=1 else 8
    here=(h,d,amp,sign)
    ref=(h,prior,amp,sign)
    a=own(here+(0,))
    rr=old(ref+(0,))
    print('rest',here,'energy',a[0,1],'max center',abs(a[:,3]).max(),'fractional drift',abs(a[:,1]/a[0,1]-1).max())
    for kind in (1,2):
        b=own(here+(kind,))
        oo=old(ref+(kind,))
        r,times,e=audit(a,b)
        s,samples,p=audit(rr,oo)
        assert np.array_equal(samples,times)
        assert r['speed']>.14 and r['amp']>.05 and r['ret']>.5 and r['bad']==0
        change=np.max(abs(e-p),axis=1)
        assert max(change)<1
        dx=max(abs(b[:,3]-oo[:,3]))
        dphi=np.max([abs(arg(b)[0]-arg(oo)[0]),abs(arg(a)[0]-arg(rr)[0])],axis=(0,1))
        dE=max(abs(b[:,1]-oo[:,1]))/b[0,1]
        da=max(abs(b[:,4]-oo[:,4]))
        print(here,kind,show(r))
        print('all rate diffs',change,'dx',dx,'dphi',dphi,'dE',dE,'dret',da)
        out.append(dict(h=h,div=d,ampScale=amp,sign=sign,kind=kind,**r,dx=dx,dphi1=dphi[0],dphi2=dphi[1],dE=dE,dret=da,dRate=max(change)))
        if h==.25 and d==8 and amp==sign==1:
            for i,j in times[np.argmax(abs(e),axis=1)]:print('peak times',i/4,j/4)
            for start,span in [(0,32),(128,8),(128,1)]:
                u,_,_=audit(a,b,start,span)
                print('control',start,span,show(u))
with open('audit.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
# Retrospective diagnostics. Determine all contiguous intervals with errors >500 ppm.
for h,d in ((.25,8),(.25,16),(.125,4)):
    for drive in (1,2):
        a,b=(own((h,d,1,1,j)) for j in [0,drive])
        # Independent launch energy on five labels and a direct onsite normalization.
        x=np.arange(-384,384,h)
        phi=2*np.pi*np.arange(5)/5
        u=.009208151015845567*np.exp(-.5*(x/12)**2)
        X=1+u[:,None]*(np.cos(phi)+np.cos(2*phi))
        P=u[:,None]*(np.sin(phi)*np.sin(np.pi/5)+np.sin(2*phi)*np.sin(2*np.pi/5))/np.sqrt(2)
        E=h*np.mean(np.sum((np.diff(X**2,axis=1,append=X[:,:1]**2)**2)/64+.5*P**2+.475*(np.diff(X,axis=0,append=X[:1])/h)**2,axis=0))
        assert abs(b[0,1]-E)<1e-15 and np.max(abs(b[0,5:]-[.009208151015845567/2,0]*2))<1e-15
        prior=8 if h==.25 else 4
        history=old((h,prior,1,1,drive))
        iw=np.argmax(abs(b[:,4]-history[:,4]))
        print('max aperture change',h,d,drive,b[iw,0],history[iw,3],b[iw,3],abs(b[iw,4]-history[iw,4]))
        _,inds,errs=audit(a,b,128,0)
        p=np.r_[0,np.sqrt(.25**2-np.diff(b[:,3])**2/.95).cumsum()]
        span=p[inds[:,1]]-p[inds[:,0]]
        overt=np.max(abs(errs),axis=0)>500
        i=np.argmax(span*overt)
        print('minimum-duration failure diagnostic',h,d,drive,'longest bad',span[i],inds[i]/4,'err',errs[:,i])
        _,inds,_=audit(a,b)
        p1,p2=inds.T
        raw=arg(b)[0]/(np.sin(np.array([1,2])*np.pi/5)/np.sqrt(2))
        ppm=((raw[p2]-raw[p1])/(p[p2]-p[p1])[:,None]-1)*1e6
        print('no rest calibration peaks',h,d,drive,np.max(abs(ppm),axis=0),max(abs(ppm[:,0]-ppm[:,1])))
