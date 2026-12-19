from launch import *
from scipy.interpolate import PchipInterpolator
import csv
c=np.sqrt(.95)
def predict(raw,m):
 x=[0];v=0
 for i in range(len(raw)-1):
    d=0
    if m<2 and i>=18:
        old=v
        v+=(1-np.exp(-1/24))*(np.clip(raw[i-16],-.5,.5)-v)
        d=v+(m==0)*41*(v-old)
    if m==2 and i>=12:
        d=raw[i-8]+2.125*(raw[i-8]-raw[i-12])
    x.append(x[-1]+.25*np.clip(d,-.5,.5))
 return np.array(x)
def proper(z,m):
    x=z[:,m]
    vel=np.diff(x)/(.25*c)
    assert max(abs(vel))<1
    d=np.sqrt(1-vel**2)*.125
    def integrate(f):return np.r_[0,np.cumsum(d*(f[:-1]+f[1:]))]
    return integrate(z[:,m+6]),integrate(z[:,m+5])
rows=[]
for key in cases():
 h,a,r,sine=key
 if r==1 or not name(key).exists():continue
 q=np.load(name(key))['q'];s=np.load(name((h,a,1,0)))['q']
 pred=32*area(r)/c
 for m,label in enumerate(['phase','lag','short','fixed']):
    j=1+11*m
    t=q[:,0];x=q[:,j]
    for data in (s,q):
        err=max(abs(data[:,j]-predict(data[:,j+7],m)))
        assert err<1e-10,err
    tau,raw=proper(q,j);_,cal=proper(s,j)
    measured=PchipInterpolator(cal,s[:,0],extrapolate=False)(raw)
    assert np.isfinite(measured).all()
    ages=[];amp=[];stepping=[]
    for k in (1,3):
        ph=[]
        for z in (s,q):
            u=z[:,j+k]-1j*z[:,j+k+1];u/=u[0]
            ph.append(np.unwrap(np.angle(u)))
            amp.append(min(abs(u)));stepping.extend(np.diff(ph[-1]))
        ages.append(PchipInterpolator(ph[0],s[:,0],extrapolate=False)(ph[1]))
    assert np.isfinite(ages).all()
    for start in (0,200):
        w=np.arange(4*start,len(t))
        i,l=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10)
        i=w[i];l=w[l]
        base=dict(h=h,scale=a,r=r,sine=sine,tracker=label,start=start,pred=pred,xpred=c*pred,
           x240=x[960],xerr=x[960]-c*pred,read1=ages[0][960]-240,read2=ages[1][960]-240,
           err1=ages[0][960]-240-pred,err2=ages[1][960]-240-pred,analytic=tau[960]-240,
           measured=measured[960]-240,naive=raw[960]-240,
           vmax=max(abs(np.diff(x)))*4/c,amp=min(amp),lo=min(stepping),hi=max(stepping),
           margin=min(q[:,j+9]),ret=min(q[w,j+10]),clips=sum(abs(q[:,j+8])>.5),
           n=len(i),offsetOK=int(max(abs(z[960]-240-pred) for z in ages)<.05),xOK=int(abs(x[960]-c*pred)<.25))
        for method,ref in [('analytic',tau),('measured',measured),('naive',raw)]:
            d=ref[l]-ref[i]
            e,f=((np.array(ages)[:,l]-np.array(ages)[:,i])/d-1)*1e6
            peaks=np.max(np.abs([e,f,f-e]),axis=1)
            bad=int(np.count_nonzero(np.maximum.reduce([abs(e),abs(f),abs(f-e)])>500))
            base.update({method+'1':peaks[0],method+'2':peaks[1],method+'Pair':peaks[2],method+'Bad':bad})
        rows.append(base)
        if not start:
            print(h,a,r,sine,label,*[round(base[n],6) for n in ['err1','err2','xerr','analytic1','analytic2','analyticPair','measured1','measured2','naive1','ret','margin']])
if len(rows)==96:
 with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
