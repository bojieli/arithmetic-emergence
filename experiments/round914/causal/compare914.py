import sys
sys.path.insert(0,'../../round890/count')
from trend import *
from pathlib import Path
from scipy.interpolate import CubicSpline
from functools import lru_cache
root=Path('../../round899/phase')
t=np.arange(721)
tau=np.arange(281)+200/.712768189823743
scale=1e6/(phases(ref.t)[0,-1]/1080)
@lru_cache(None)
def raw(j,q):
    tag='ww' if q=='l' else 'mw'
    p=(root/f'{j}_{tag}200_.04_720_2') if j else Path('../../round840/source')/f'full_{tag}200_.04_720_2'
    bank=np.load(str(p)+'.npy')
    txt=p if j else Path('../../round791/uniform')/f'uniform_{tag}200_.04_720_2'
    truth=np.loadtxt(str(txt)+'.txt').reshape(721,2,3,10)[:,0,1,6]
    err=np.max(abs(detector(bank[:,1],'charged')-truth))
    print('R36 verified',j,q,err)
    assert err<1e-8
    return bank,truth
def data():
    f=[];r=[]
    for j in range(5):
        q=np.load(root/f'shift{j}.npz')['R']
        f.append((q[1,0]-q[0,0])*1e6)
        age=[]
        for k in 'lm':
            z=ref.get('isolated',k)[:,1,6]
            age.append(CubicSpline(z,ref.t,extrapolate=False)(raw(j,k)[1]))
        r.append((age[1]-age[0])*1e6)
    return np.array(f),np.array(r)
def line(x,y,i,j):
    u=x[i:j+1]-x[i:j+1].mean()
    return y[...,i:j+1]@u/(u@u)
def slopes(ids,z):
    y=CubicSpline(ids,z,axis=-1)(tau)
    return np.stack([line(t,y,a,b)for a,b in [(0,100),(100,200),(200,280)]]+[line(ids,z,ids.searchsorted(480),len(ids)-1)],axis=-1)
def contrast(x):return (x[1:,:3]-x[0,:3]).ravel()
def score(x,f):
    a=contrast(x);b=contrast(f)
    rms=np.sqrt(np.mean((a-b)**2))
    corr=np.corrcoef(a,b)[0,1]
    return rms,corr,int(rms<1 and corr>.8)
def collect(ids,det,site):
    iso=[detector(samples('isolated',k)[ids,site],det)for k in 'lm']
    return np.array([[iso[0],detector(raw(j,'l')[0][ids,site],det),iso[1],detector(raw(j,'m')[0][ids,site],det)] for j in range(5)])
def solve(ids,p,n):
    z,v=map(np.array,zip(*(analyze(w,n)for w in p)))
    keep=np.all(np.isfinite(z),axis=0)
    ix=np.flatnonzero(keep)
    assert ids[ix[0]]<tau[0] and ids[ix[-1]]>tau[-1]
    return slopes(ids[keep],z[:,keep]*scale),z,v
def alarm(ids,p,z,v,n):
    ends=np.array([380,480,560,720])
    ix=ids.searchsorted(ends,side='right')-1+min(n,0)
    return v[:,ix]*1e6
def diagnostics(ids,p,z):
    # Use the same evaluator time intervals to compute rate relative to W phase.
    # No age conversion or time label in the regression.
    a=[]
    for lo,hi in [(0,100),(100,200),(200,280)]:
        i,j=ids.searchsorted([tau[lo],tau[hi]])
        a.append(line(p[0,0],z,i,j-1)*1e6)
    return np.stack(a,axis=-1)
def main():
    f,r=data()
    forecast=slopes(t,f[:,1])
    truth=slopes(t,r)
    scalar=slopes(t,f[0,0])
    print('R899 ref',score(truth,forecast),'scalar',scalar)
    assert abs(score(truth,forecast)[0]-.39143786576)<1e-8
    rows=[]
    for det,site in [('charged',0),('oriented',0),('charged',1)]:
        p=collect(t,det,site)
        for n in [0,1,-3]:
            x,z,v=solve(t,p,n)
            end=721+min(n,0)
            f2=slopes(t[:end],f[:,1,:end]);r2=slopes(t[:end],r[:,:end]);scalar2=slopes(t[:end],f[0,0,:end])
            a=alarm(t,p,z,v,n)
            for k in [318,381,480,560,620]:
                cut=collect(t[:k],det,site)
                for j,q in enumerate(cut):
                    y,b=analyze(q,n)
                    assert np.max(abs(y[-1+min(n,0)]-z[j,k-1+min(n,0)]))<1e-9
                    assert np.max(abs(b[-1+min(n,0)]-v[j,k-1+min(n,0)]))<1e-9
            phase=diagnostics(t,p,z)
            print(det,site,n,'prediction',np.round(score(x,f2),5),'R36',np.round(score(x,r2),5),'phase regression',np.round(score(phase,f2),5),'bias',np.round(x.mean(0)-scalar2,3),'late contrast RMS',round(np.mean(((x[1:,3]-x[0,3])-(f2[1:,3]-f2[0,3]))**2)**.5,3))
            for j in range(5):
                rows.append(dict(det=det,site=site,n=n,j=j,**{f'{name}{i}':u for name,values in [('rate',x),('ref',r2),('pred',f2),('alarm',a),('phase',phase)]for i,u in enumerate(values[j])}))
                if det=='charged' and not site and not n:print(j,np.round(x[j],4),np.round(a[j],3))
    store('dense.csv',rows)
if __name__=='__main__':main()
