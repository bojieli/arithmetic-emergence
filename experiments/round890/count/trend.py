from count import *
def trailing(x,z,width):
    # Causal integral evaluated at x and x−width
    y=np.full_like(z,np.nan)
    lo=np.nonzero(np.isfinite(z))[0][0]
    u=x[lo:];v=z[lo:];dx=np.diff(u)
    assert min(dx)>0
    integ=np.r_[0,np.cumsum(.5*(v[1:]+v[:-1])*dx)]
    i=np.flatnonzero(u>=u[0]+width)
    l=u[i]-width;j=np.searchsorted(u,l,side='right')-1
    h=l-u[j]
    y[i+lo]=(integ[i]-integ[j]-v[j]*h-.5*h*h*(v[j+1]-v[j])/dx[j])/width
    return y
def rates(x,z):
    v=np.nan_to_num(z,nan=0.)
    hi=np.arange(len(x))+1
    lo=np.searchsorted(x,x-16*np.pi)
    def mean(a):
        s=np.r_[0,np.cumsum(a)]
        return (s[hi]-s[lo])/(hi-lo)
    num=mean(x*v)-mean(x)*mean(v)
    den=mean(x*x)-mean(x)**2
    return np.divide(num,den,where=(den>0)&np.isfinite(z[lo])&(lo>0),out=np.full_like(x,np.nan))
def analyze(p,n):
    x=p[0]
    z=compare(p,8,3)[0] if n==-3 else compare(p,4)[0]
    if n>0:z=trailing(x,z,n*2*np.pi)
    return z,rates(x,z)
def main():
    target=ref.age('m')[1]-ref.age('l')[1]
    rate=phases(ref.t)[0,-1]/1080
    rows=[]
    for kind in ['charged','oriented']:
        for mask,j,t in masks():
            p=phases(t,kind=kind)
            for n in [0,1,2,-3]:
                y,v=analyze(p,n)
                ix=np.searchsorted(t,[720,900,1080],side="right")-1+min(n,0)
                if mask=='dense':
                    for i in ix:
                        a,b=analyze(p[:,:i+1-min(n,0)],n)
                        assert abs(a[-1+min(n,0)]-y[i])<1e-9 and abs(b[-1+min(n,0)]-v[i])<1e-9
                u=v[ix]*1e6
                rows.append(dict(kind=kind,mask=mask,j=j,n=n,alarm=int(u[0]>0>u[1] and u[2]<0),lead=int(y[ix[0]]>0>y[ix[-1]]),r1=u[0],r2=u[1],r3=u[2],**evaluate(t,y*1e6/rate,target)))
        for mask in ['dense','stride2','stride3','gap2','gap5']:
            for n in [0,1,2,-3]:
                r=[z for z in rows if (z['kind'],z['mask'],z['n'])==(kind,mask,n)]
                print(kind,mask,n,'pass alarm lead sign near',*[sum(z[q]for z in r)for q in ['alarm','lead','sign','near']],'median alarm, rates, rms, flips, final',np.round(np.median([[z[q]for q in ['r1','r2','r3','a','b','c','rms','flips','final']]for z in r],axis=0),2))
    store('trend.csv',rows)
if __name__=='__main__':main()
