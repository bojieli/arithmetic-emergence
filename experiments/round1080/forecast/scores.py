import numpy as np,sys
def load(tag,w,s):
    d=np.load(f'{tag}_{w}_{s}.npz')
    return d['z'],float(d['bound'])
def limits(constraints):
    lo,hi=-np.inf,np.inf
    for a,b in constraints:
        if b>0:hi=min(hi,-a/b)
        elif b<0:lo=max(lo,-a/b)
        elif a>0:raise ValueError('impossible')
    return lo,hi
def evaluate(tag,w,s):
    z,bound=load(tag,w,s)
    mid=450*s; ix=slice(880*s,None)
    mean=z[ix].mean(0)
    a,b=mean[:2]
    x,y=z[mid,:2]
    u=mean[3]
    k=np.arange(800*s,960*s+1)
    mm=np.vstack([z[mid,:2],z[ix,:2]-z[mid,:2]])
    mm[:,0]-=bound/2
    errs=mm[:,0]+.046*mm[:,1]
    print('forecast',tag,w,s,'xmid,xend,slope,overlap,bound,projected,H,corrected,path,error%,cfit',*np.round([z[mid,5],z[-1,5],np.polyfit(k,z[k,5],1)[0],mean[2],bound,a,b,a+.046*b,u,100*((a+.046*b)/u-1),(u-a)/b],7))
    print('split',tag,w,s,'first A,H,corr; second A,H,corr,max; admissible c',*np.round([*mm[0],errs[0],*mm[1:].mean(0),errs[1:].mean(),max(errs[1:]),*limits(mm)],6))
    print('mechanism',tag,w,s,'first amp,scalar,align, second amp,scalar,align, velocity cost, path loss, midpath loss',*np.round([*z[mid,6:],*(mean[6:]-z[mid,6:]),mean[4],bound-u,bound/2-z[mid,3]],5))
    return [*mm,[a-1.01*u,b],[-a+.99*u,-b]]
if __name__=='__main__':
    allc=[]
    for w in map(int,sys.argv[1:]):
        constraints=[]
        for tag in ['weak','mixed','pure']:
            constraints.extend(evaluate(tag,w,2 if w==240 else 1))
        print('pooled at',w,*limits(constraints))
        allc.extend(constraints)
    print('overall',*limits(allc))
