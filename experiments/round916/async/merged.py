from async916 import *
def joined(records):
    X,Y=np.concatenate([p[[2,0],int(j>0):] for j,p in enumerate(records)],axis=1)
    idx=np.argsort(X)
    return X[idx],Y[idx]
def mapped(p,xy,n,mode):
    x,y=xy
    w,a,m,b=p
    if mode=='map':return interp(x,y,b,n)-a
    if mode=='anchor':return interp(x,y,b,n)-interp(x,y,m,n)-(a-w)
    if mode=='index':return (interp(x,np.arange(len(x)),b,n)-interp(y,np.arange(len(y)),a,n))*y[-1]/(len(y)-1)
def scoremap(ids,p,targets,n,mode):
    X,Y=joined(p if len(np.intersect1d(ids[1],ids[2]))==1 else p[:2])
    out=[mapped(q,(X,Y),n,mode) for q in p]
    z=[interp(q[0],d,p[0][0],4)-out[0] for q,d in zip(p[1:],out[1:])]
    return scores(z,p[0],ids[0],targets)
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(916)
    for name in ['odd','even','five','block2']:
        data0=[]
        for j in range(30 if name.startswith('block') else 1):
            ids=grid(name,rng)
            p=signals(ids)
            data0.append((ids,p))
        for mode in ['map','anchor','index']:
            for n in [4,8,12,16,24]:
                s=[scoremap(ids,p,targets,n,mode)for ids,p in data0]
                print(name,mode,n,sum(u['timeOK']for u in s),np.round(np.median([[q[k]for k in ['time','timeR','phase','phaseR','timeR36']]for q in s],axis=0),4))
if __name__=='__main__':main()
