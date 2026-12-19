from crossing import *
def first(p,phi):
    x,q,r,_=p
    ix=np.searchsorted(np.maximum.accumulate(q),phi)
    if max(ix)>=len(x):return None
    b=ix-1
    return x[b]+(x[ix]-x[b])*(phi-q[b])/(q[ix]-q[b])
def estimate(obs,lo,hi,n,how):
    phi=np.arange(n*lo,n*hi+1)*tau/n
    y=[first(p,phi)for p in obs]
    s=poly(phi,y[0])[1]
    if how=='passage':
        dx=y[1]-y[2]
    else:
        (x,u,*_),(z,v,*_),(w,h,*_)=obs
        lag=z-w-s*(v-h)
        if how=='paired':
            dx=first((lag,u,None,None),phi)
        else:
            sel=(u>=phi[0])&(u<=phi[-1])
            dx=lag[sel]
            phi=u[sel]
    a=poly(phi,dx)[2]/(2*G)
    return dict(s=s,A=a,H=-a-2*s*s,err=-a/(H0+2*s*s)-1)
def main():
    rr=[ids for end,rep,ids in masks()if end==240]
    out=[];check=[]
    for k in keys:
        zz=tracks(k,rr)
        for rep in [-1]+list(range(100)):
            local=[q[rep+1]for q,_ in zz]
            for g,p in zip([0,G,-G],local):
                x,u,*_=p
                for lo,hi in [(3,9),(2,10)]:
                    target=np.arange(lo,hi+1)*tau
                    changes=((u[:-1,None]<target)&(u[1:,None]>=target)).sum(0)
                    nneg=sum((np.diff(u)<0)&(u[:-1]>=lo*tau)&(u[:-1]<=hi*tau))
                    check.append(dict(k=k,rep=rep,g=g,lo=lo,repeated=sum(changes>1),miss=sum(changes==0),reversal=nneg))
            modes={'local':local}
            if rep>=0:
                modes['thin']=[r[rep]for _,r in zz]
                modes['independent']=[q[1+(rep+i)%100]for i,(q,_) in enumerate(zz)]
            for mode,obs in modes.items():
                for lo,hi in [(3,9),(2,10)]:
                    for n in [1,8]:
                        for how in ['passage','paired','all']:
                            if mode=='independent' and how!='passage':continue
                            row=estimate(obs,lo,hi,n,how)
                            out.append(dict(k=k,rep=rep,lo=lo,mode=mode,n=n,how=how,**row))
    write('first.csv',out);write('repeats.csv',check)
    for k in keys:
        for lo in [3,2]:
            q=[z for z in check if z['k']==k and z['lo']==lo and z['rep']!=-1]
            print('crossings',k,lo,'repeated, missing, negative increments',sum(z['repeated']for z in q),sum(z['miss']for z in q),sum(z['reversal']for z in q))
            for n in [1,8]:
                for how in ['passage','paired','all']:
                    a=[z for z in out if (z['k'],z['lo'],z['n'],z['how'])==(k,lo,n,how)]
                    for mode in ['local','independent','thin']:
                        b=[z for z in a if z['rep']!=-1 and z['mode']==mode]
                        if not b:continue
                        err=np.array([z['err']for z in b])
                        print(k,lo,n,how,mode,'dense H err%',round(a[0]['H'],4),round(100*a[0]['err'],3),'sparse H med',round(np.median([z['H']for z in b]),4),np.round(np.percentile(100*err,[5,50,95]),2),sum(abs(err)<.02))
if __name__=='__main__':main()
