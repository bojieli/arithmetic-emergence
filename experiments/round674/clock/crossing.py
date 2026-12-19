from ratios import *
def read(x,rule='linear',count=8):
    a=x[:,2]-x[:,0]
    y=x[:,1]
    low,highv=min(y),max(y)
    u=(y-low)/(highv-low)
    levels=np.linspace(.1,.9,count)
    records=[]
    for sign in (1,-1):
        for j,v in enumerate(levels):
            bins=np.flatnonzero((sign*(u[:-1]-v)<0)&(sign*(u[1:]-v)>=0))
            for k in bins:
                weight=(v-u[k])/(u[k+1]-u[k])
                if rule=='linear':
                    amp=a[k]+weight*(a[k+1]-a[k])
                elif rule=='nearest':
                    amp=a[k+int(weight>=.5)]
                elif rule=='post':
                    amp=a[k+1]
                else:raise ValueError
                records.append((k+weight,(j if sign==1 else 2*count-1-j),amp))
    order=np.array(sorted(records))
    assert np.all(np.diff(order[:,1])%(2*count)==1)
    p=2*count
    start=int(np.argmax(order[:,1]==0))
    n=(len(order)-start)//p
    z=order[start:start+n*p,2]
    return high(z,2*np.pi/p)/(2*np.pi/p),n
if __name__=='__main__':
 raw=np.load(P/'blind.npz')['raw']
 for rule in ('linear','nearest','post'):
    for mode in ('orig','even','third','gap','warped','affine'):
        ratios=[];times=[];failed=0
        for j,x in enumerate(raw.transpose(2,0,1)):
            i=np.arange(len(x))
            obs={'orig':x,'even':x[::2],'third':x[::3],'gap':np.delete(x,[84,229,300],axis=0),'warped':CubicSpline(i,x)(i+4*np.sin(np.pi*i/(len(x)-1))),'affine':3*x+7}[mode]
            try:z,n=read(obs,rule)
            except (AssertionError,ValueError):
                failed+=1;continue
            std=estimate(x)
            ratios.append([z,z-std[1]])
            times.append(n)
        print(rule,mode,failed,'errors',np.round(np.array(ratios)[:,1],7) if ratios else '-',times)
