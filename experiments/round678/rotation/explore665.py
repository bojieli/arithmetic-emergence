import csv
import numpy as np
from pathlib import Path
from scipy.stats import rankdata
prev=Path('../../round665/rotation')
p=list(csv.DictReader((prev/'prediction.csv').open()))
X=-np.array([[float(row[k]) for k in ('quartic','overlap','drive')] for row in p])
X[:,1]*=-1
names='QOD'
def corr(a,b):
    return np.corrcoef(a,b)[0,1]
def endpoints(fn):
    z=np.loadtxt(fn)
    assert z.shape==(20001,11) and np.all(z[:,0]==np.arange(0,10000001,500))
    t=z[:,0];E=4*np.pi*z[:,5:8]
    baseline=np.median(E[(t>=30000)&(t<=40000)],axis=0)
    last=E[t>9900000].mean(0)
    return np.r_[last[1]/baseline[1],last[1],last[0]/baseline[0],last[2]/baseline[2],E[t>9000000,1].mean()/baseline[1],last[1]/np.median(E[(t>=50000)&(t<=100000),1]),baseline[1]]
def projector(x):
    a=np.column_stack([np.ones(len(x)),x])
    return np.eye(len(x))-a@np.linalg.pinv(a)
def partial(x,y,t,nuis):
    P=projector(x[:,nuis])
    s=P@x[:,t]
    return s,P@y,P
def fit(x,y):
    return np.linalg.lstsq(np.column_stack([np.ones(len(x)),x]),y,rcond=None)[0]
def loo(x,y,inds,scale):
    out=np.zeros(len(y));coefs=[]
    for i in range(len(y)):
        tr=np.arange(len(y))!=i
        a=x[tr][:,inds];b=x[i,inds]
        if scale=='rank':
            b=np.sum(a<b,axis=0)+.5
            a=rankdata(a,axis=0)
        if scale=='square':
            b=np.r_[b,b*b]
            a=np.column_stack([a,a*a])
        c=fit(a,y[tr]);coefs.append(c)
        out[i]=c@np.r_[1,b]
    return out,np.array(coefs)
def evaluate(Y):
    n=len(X)
    rng=np.random.default_rng(678)
    permutations=np.argsort(rng.random((100000,n)),axis=1)
    print('predictors Q=-E4 O=overlap D=-drive')
    print('rank correlation matrix',np.corrcoef(rankdata(X,axis=0).T))
    print('endpoint tested controls partial partialPermP(one two) delete-min delete-max VIF')
    out=[]
    for j,label in enumerate(['fraction','absolute','E50frac','E150frac','late1M','early50_100k','baseline']):
        y=Y[:,j];z=rankdata(y);x=rankdata(X,axis=0)
        for target,controls in [(0,[1]),(0,[2]),(0,[1,2]),(1,[0,2]),(2,[0,1])]:
            a,b,P=partial(x,z,target,controls)
            rho=corr(a,b)
            r=b[permutations]@P.T
            null=r@a/(np.linalg.norm(a)*np.linalg.norm(r,axis=1))
            pos=(1+sum(null>=rho-1e-12))/(1+len(null))
            two=(1+sum(abs(null)>=abs(rho)-1e-12))/(1+len(null))
            jack=[]
            for i in range(n):
                tr=np.arange(n)!=i
                jack.append(corr(*partial(rankdata(X[tr],axis=0),rankdata(y[tr]),target,controls)[:2]))
            print(label,names[target],''.join(names[k] for k in controls),*['%.6g'%v for v in [rho,pos,two,min(jack),max(jack),np.var(x[:,target])/np.var(a)]])
        print(label,'LOO scale model RMSE MAE medianAbs Spearman QcoefMin QcoefMax')
        for scale in ['raw','rank','square']:
            for inds in [[],[0],[1],[2],[1,2],[0,1],[0,2],[0,1,2]]:
                if scale!='raw' and not inds:continue
                pred,c=loo(X,y,inds,scale)
                err=pred-y
                print(label,scale,''.join(names[k] for k in inds) or 'null',*['%.7g'%v for v in [np.mean(err*err)**.5,np.mean(abs(err)),np.median(abs(err)),corr(rankdata(y),rankdata(pred)) if inds else np.nan,c[:,1].min() if 0 in inds else np.nan,c[:,1].max() if 0 in inds else np.nan]])
                if not j and scale=='raw':out.append(pred)
    np.savetxt('heldout.txt',np.column_stack([Y[:,0]]+out),header='retention null Q O D OD QO QD QOD')
if __name__=='__main__':
    Y=np.array([endpoints(prev/(r['case']+'_1e-05_.05.txt')) for r in p])
    evaluate(Y)
