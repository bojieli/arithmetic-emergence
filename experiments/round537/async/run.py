from infer import *
import csv,time
from scipy.optimize import minimize_scalar
def baseline(s):
    # For each cell, align raw x with reference by squared distance
    tt=np.arange(.6,3.41,.1)
    u=s(tt)[:,0]
    def score(o):
        x=s(tt-o)
        return np.mean((x-u[:,None,:])**2,axis=(0,2))
    arr=np.arange(-.5,.501,.025)
    return arr[np.array([score(z) for z in arr]).argmin(0)]
rows=[]
start=time.time()
for kind in ['mixed','wave']:
    for dt in [.0125,.00625]:
        seq=trajectory(kind,dt)
        print(kind,dt,'trajectory',time.time()-start,flush=True)
        for step,sigma,factor,skew in ([(.05,0,1,0)] if dt>.01 else [(.05,0,1,0),(.05,1e-5,1,0),(.1,0,1,0),(.05,0,1.1,0),(.05,0,1,.001),(.05,1e-4,1,0)]):
            panel=[]
            for i in range(8):
                s,truth,d=observe(seq,i,step,sigma,skew)
                ctrl=baseline(s) if step==.05 and sigma==0 and factor==1 and skew==0 and dt<.01 else truth*np.nan
                try:o,initial,final,a,bmin,rank=fit(s,factor)
                except ValueError:
                    print('invalid',i);continue
                panel.append([abs(o-truth)[1:],abs(ctrl-truth)[1:]])
                for j in range(1,20):
                    rows.append([kind,dt,step,sigma,factor,skew,i,j,truth[j],o[j],ctrl[j],initial,final,a,bmin,rank])
            if panel:
                print('panel',step,sigma,factor,skew,'median 95 max',np.percentile(np.array(panel)[:,0],[50,95,100]),'control',np.median(np.array(panel)[:,1]),'rms before after',initial,final,'rank',rank,'cond',a/bmin,flush=True)
        del seq
with open('rows.csv','w') as f:
    w=csv.writer(f);w.writerow('kind dt step sigma factor skew i j truth fit ctrl initial final smax smin rank'.split());w.writerows(rows)
