from pathlib import Path
import csv,runpy
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.linalg import norm
wave=runpy.run_path('../blind/wave.py')
t=np.arange(6145)*.5
late=t>=1200
assert late.sum()==3745
# independent values of pulse train
lobes={'unequal':[(128,375,.83),(603,184,.48),(869,231,.36)],
       'balanced':[(128,375,.83),(603,415,-.75)],
       'rapid':[(128,88,.7),(270,120,-.6),(424,99,.91),(670,104,-.54),(830,78,.55)]}
def inputs(key):
 X,W=np.polynomial.legendre.leggauss(18)
 A=np.zeros_like(t);F=A.copy()
 for start,width,a in lobes[key]:
    u=t-start
    span=np.minimum(width,np.maximum(0.,u))
    q=span[:,None]*(X+1)*np.pi/width
    A+=a*span*.25*((1-np.cos(q))*W).sum(axis=1)
    F+=np.where((u>0)&(u<width),a*.5*(1-np.cos(u*2*np.pi/width)),0.)
 da=max(abs(A-wave['field'](t,key,True)))
 df=max(abs(F-wave['field'](t,key)))
 offset=sum(round(a*100)*d for _,d,a in lobes[key])/10000
 assert da<1e-11 and df<1e-14 and abs(.02*A[-1]-offset)<1e-12
 print(key,offset,da,df)
 return .02*A
def load(model,h,key,sign):return np.load(f'../blind/data/1_{model}_{h}_{key}_{sign}.npz')['q']
def phase(q):
 y=[]
 for ch,m in zip('ab',[.4156269377774534,.3594356706798569]):
    z=q[ch+'r']+q['d'+ch+'i']/m+1j*(q[ch+'i']-q['d'+ch+'r']/m)
    p=np.unwrap(np.arctan2(z.imag,z.real))
    y.append(p-p[0])
    assert np.min(np.abs(z))>.05*abs(z[0]) and np.diff(p).min()>0 and np.diff(p).max()<np.pi
 return y
def assess(estimate,truth):
 f=estimate[late];y=truth[late]
 return [norm(f-y)/norm(y),*[norm(d)/norm(x) for d,x in zip((f-y).T,y.T)],norm(y)/np.sqrt(y.size),norm(f-y)/np.sqrt(y.size)]
def save(label,rows):
 with open(label+'.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
fit=[];actual=[]
for key in lobes:
 offset=inputs(key)
 forecast=np.load('../tangent/'+key+'.npz')
 assert np.array_equal(forecast['t'],t)
 for h in [.5,1]:
    odd={}
    for model in ['five','full']:
        ref=load(model,h,0,0)
        invert=[PchipInterpolator(p,ref['t'],extrapolate=False) for p in phase(ref)]
        errors={}
        for sign in [1,-1]:
            q=load(model,h,key,sign);assert np.array_equal(t,q['t'])
            age=np.column_stack([inv(p) for p,inv in zip(phase(q),invert)])
            T=t+sign*offset
            e=errors[sign]=age-T[:,None]
            z=np.stack([e[:,0],e[:,1],e[:,1]-e[:,0]])
            assert np.isfinite(z).all() and np.diff(T).min()>.48
            # Every longer secant of >=134 half-steps can split at step 67.
            peaks=np.zeros(3)
            for lag in range(1,134):
                duration=T[lag:]-T[:-lag]
                use=duration>=32-1e-10
                if use.any():peaks=np.maximum(peaks,np.max(abs((z[:,lag:]-z[:,:-lag])[:,use]/duration[use]),axis=1)*1e6)
            ret=min(min(a['inner']/a['non'][0]) for a in [ref,q])
            ret=min(ret,*[min(a['inner']/a['non']) for a in [ref,q]])
            agepk=np.max(abs(z))
            actual.append(dict(case=key,h=h,model=model,sign=sign,a=peaks[0],b=peaks[1],pair=peaks[2],age=agepk,ret=ret,ok=int(max(peaks)<=500 and agepk<=.05 and ret>=.5)))
        odd[model]=.5*(errors[1]-errors[-1])
    for pred,target in [('tangent','five'),('tangent','full'),('five','full')]:
        estimate=forecast['e'] if pred=='tangent' else odd['five']
        L,a,b,zero,rms=assess(estimate,odd[target])
        fit.append(dict(case=key,h=h,pred=pred,target=target,L=L,a=a,b=b,zeroRMS=zero,rms=rms,ok=int(L<=.2)))
        print(key,h,pred,target,*np.round([L,a,b,zero,rms],7))
save('fits',fit);save('actual',actual)
for r in actual:
 if r['h']==.5: print(r['case'],r['model'],r['sign'],np.round([r['a'],r['b'],r['pair'],r['age'],r['ret']],5),r['ok'])
