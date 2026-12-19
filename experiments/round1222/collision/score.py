from full import cases
from kg import lin
import numpy as np,csv
from scipy.interpolate import PchipInterpolator,CubicSpline
from numpy.polynomial import Polynomial as P
S=P([0,0,0,10,-15,6])
c=np.sqrt(.95)
def primitive(t,func):
    u=np.clip((c*t-96)/32,0,2)
    G=func.integ()
    return np.where(u<=1,G(u),2*G(1)-G(2-u))*32/c
def pulse(t):
    u=np.clip((c*t-96)/32,0,2)
    return S(np.minimum(u,2-u))
def init(folder,key):
    return np.load(folder+'/%s_%s_%s.npz'%key)['z']
rows=[]
def score(h,delta,form,scale,q,r):
    t=q[:,0];assert len(t)==1025 and np.allclose(t,np.arange(1025)/4)
    g=delta*S
    tau=t+primitive(t,2*g+(g*g if form==1 else 0*g))
    ages=[];amp=1;steps=[];err=[];splerr=[]
    for j in (2,4):
        def f(y):
            z=y[:,j]-1j*y[:,j+1]
            return z/z[0]
        a,b=f(q),f(r)
        p,u=np.unwrap(np.angle(a)),np.unwrap(np.angle(b))
        amp=min(amp,min(abs(a)),min(abs(b)))
        steps.extend(np.diff(p));steps.extend(np.diff(u))
        age=PchipInterpolator(u,r[:,0],extrapolate=False)(p)
        assert np.isfinite(age).all()
        ages.append(age)
        splerr.append(max(abs(age-CubicSpline(u,r[:,0])(p))))
        fref=CubicSpline(r[:,0],np.log(abs(b))+1j*u)
        err.append(max(abs(a-np.exp(fref(tau)))))
    dt=np.array(ages)-tau
    info=dict(h=h,delta=delta,form=['sum','product','matched'][form],scale=scale,
        offset=tau[960]-240,res1=dt[0,960],res2=dt[1,960],complex1=err[0],complex2=err[1],
        amplitude=amp,low=min(steps),high=max(steps),spline=max(splerr))
    if scale:
        assert max(abs(q[:,7]-(1+2*delta*pulse(t))))<1e-12
        info.update(background=max(abs(q[:,6]-q[:,7])),center=max(abs(q[:,8])),ret=min(q[:,9]),drift=max(abs(q[:,1]/q[0,1]-1)))
    else:info.update(background=0,center=0,ret=0,drift=0)
    for t0 in (0,200):
        w=np.where(t>=t0)[0]
        i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1.e-10)
        i=w[i];j=w[j]
        e,f=1e6*(dt[:,j]-dt[:,i])/(tau[j]-tau[i])
        er=np.vstack([e,f,f-e])
        bad=(np.max(abs(er),axis=0)>500).sum()
        peaks=er[np.arange(3),np.argmax(abs(er),axis=1)]
        result=dict(**info,start=t0,first=peaks[0],second=peaks[1],pair=peaks[2],bad=bad,n=len(i),passed=int(bad==0 and amp>.05 and min(steps)>0 and max(steps)<np.pi))
        rows.append(result)
        print(h,delta,info['form'],scale,t0,*[round(x,7) for x in (info['res1'],info['res2'],*peaks,bad,info['complex1'],info['complex2'])])
for h,delta,form in lin():
    if delta:score(h,delta,form,0,init('linear',(h,delta,form)),init('linear',(h,0,0)))
for h,scale,delta in cases():
    if delta:score(h,delta,0,scale,init('full',(h,scale,delta)),init('full',(h,scale,0)))
with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
