from pathlib import Path
import sys, numpy as np
from functools import lru_cache
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round941/intrinsic')
from integrate import emit,table,iso,coeff,V
@lru_cache(None)
def rest(q,site):
    _,cal=table(site,'project','ellipse')
    return emit(iso(q,site),q,cal,coeff)
def path(tag,q,n,site):
    return Path(f'../../round{tag}_{q}200_.04_{n}_2.npy')
def read_age(x,q,site):
    _,cal=table(site,'project','ellipse')
    z=emit(x,q,cal,coeff)
    b=rest(q,site)
    assert min(np.diff(z,axis=0).ravel())>0 and min(np.diff(b,axis=0).ravel())>0
    a=np.column_stack([CubicSpline(b[:,j],np.arange(len(b)),extrapolate=False)(z[:,j]) for j in [0,1]])
    return (a-np.arange(len(a))[:,None])*1e6
def load(tag,q,n,site):
    x=np.load(path(tag,q,n,site))[:,site]
    assert x.shape==(n+1,125)
    a=read_age(x,q,site)
    assert np.isfinite(a[:-7]).all()
    return a
def free(t,starts,weights,depth):
    t=np.asarray(t)
    b=np.zeros_like(t,dtype=float);db=b.copy()
    for start,weight in zip(starts,weights):
        for tau,sign in [(start,-1),(start+120,1)]:
            u=np.clip(.5+(t-tau)/60,0,1)
            b+=weight*sign*u**3*(10+u*(-15+6*u))
            db+=weight*sign*.5*u**2*(1-u)**2
    return b*depth,db*depth
def point(t,starts,weights,depth,h=1):
    def rhs(u,state):
        X,v,_=state
        b,db=free(u+X,starts,weights,depth)
        return [v,-(1-v*v)*(1+v)*db/(1+b),(1+b)*np.sqrt(1-v*v)-1]
    sol=solve_ivp(rhs,[0,t[-1]],np.zeros(3),rtol=1e-11,atol=1e-14,max_step=h,t_eval=t)
    assert sol.success
    return sol.y[2]*1e6
def cases():
    return [('full',['860/memory/pulse','865/reverse/reverse'],'lm',1080,[300],[1],.0031655),
        ('weak',['856/weak/negative','856/weak/positive'],'lm',720,[300],[1],.000791375),
        ('echo',['872/echo/echo','872/echo/opposite'],'lmp',720,[180,300,390],np.loadtxt('../../round872/echo/weights.txt'),.0031655),
        ('return',['875/return/return','875/return/inverse'],'lm',720,[180,390],[1,-1],.0031655)]
def stats(values,y,t,start,end,n):
    d=values-y[:,None]
    c=values[:,1]-values[:,0]
    out=dict(pred=y[n],atStart=c[start],during=c[end]-c[start],after=c[n]-c[end],total=c[n])
    for name,a in zip(['raw','fixed'],d.T):
        for label,l,h in [('pre',max(0,start-80),start),('pass',start,end),('post',end,end+80),('tail',n-80,n)]:
            b=a[l:h+1]
            out[name+label+'RMS']=np.mean(b*b)**.5
            out[name+label]=np.mean(b)
            out[name+label+'Rate']=np.polyfit(t[l:h+1],b,1)[0]
            out[name+label+'End']=b[-1]
    return out
def main():
    rows=[]
    for case,names,qs,n,starts,w,e in cases():
        t=np.arange(n+1);start=starts[0]-30;end=starts[-1]+150
        p=np.array([point(t,starts,w,z*e)for z in [1,-1]])
        assert np.max(abs(p[0]-point(t,starts,w,e,.5)))<1e-3
        print(case,'point',p[:,-1],'odd and even',np.diff(p[::-1,-1])/2,p[:,-1].mean())
        for site in [1,0]:
            vals=np.array([[load(name,q,n,site)for q in qs]for name in names])
            for sign,vec in [('plus',[1,0]),('minus',[0,1]),('odd',[.5,-.5]),('even',[.5,.5])]:
                y=np.array(vec)@p
                a=np.einsum('i,ijkt->jkt',vec,vals)
                for j,q in enumerate(qs):
                    for kind in ['absolute','diff']:
                        if kind=='diff' and not j:continue
                        z=a[j] if kind=='absolute' else a[j]-a[0]
                        target=y if kind=='absolute' else y*0
                        record=stats(z,target,t,start,end,n-8)
                        rows.append(dict(case=case,site=site,sign=sign,q=q,kind=kind,**record))
                        if site and sign in ['odd','even']:
                            print(sign,q,kind,'pre / during / after, end errors, last mean and rate raw and corrected',np.round([record[s]for s in ['atStart','during','after','rawpassEnd','fixedpassEnd','rawtail','fixedtail','rawtailRate','fixedtailRate']],2))
    import csv
    with open('results.csv','w') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    for site in [1,0]:
        for kind in ['absolute','diff']:
            z=[r for r in rows if r['site']==site and r['kind']==kind and r['sign']in ['plus','minus']]
            print(site,kind,len(z),'pooled pre RMS/ passage RMS/end /post End/ tail mean & rate',np.round([[np.mean([q[s+j]**2 for q in z])**.5 for j in ['preRMS','passRMS','passEnd','postEnd','tail','tailRate']]for s in ['raw','fixed']],2))
if __name__=='__main__':main()
