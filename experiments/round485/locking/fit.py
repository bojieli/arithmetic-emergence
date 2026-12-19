from run import *
import csv
def fit(y,dt,n):
    dims=y.shape
    y=y.transpose(0,2,3,1).reshape(-1,y.shape[1])
    t=np.arange(y.shape[1])
    nfft=4096
    w=2*np.pi*(27+np.argmax(abs(np.fft.rfft(y,nfft))[:,27:800],axis=1))/nfft
    for h in [.005,.001,.0002,.00004,.000008,.0000016,.00000032,.000000064,.0000000128]:
        trial=w[:,None]+h*np.arange(-5,6)
        ang=trial[:,:,None]*t
        c=np.cos(ang);s=np.sin(ang)
        dot=lambda a,b:(a*b).sum(axis=-1)
        cc=dot(c,c);ss=dot(s,s);cs=dot(c,s);yc=dot(c,y[:,None]);ys=dot(s,y[:,None])
        r=np.maximum(0,1-(ss*yc**2+cc*ys**2-2*cs*ys*yc)/np.maximum(cc*ss-cs*cs,1e-24)/dot(y,y)[:,None])
        r[trial<.04]=999
        ids=r.argmin(1)
        w=trial[np.arange(len(y)),ids]
    w=w.reshape(dims[0],2,7)
    r=np.sqrt(r.min(axis=1)).reshape(w.shape)
    x=2*np.pi*modes/256
    h=256/n
    k=4*np.sin(h*x/2)**2*(1+np.sin(h*x/2)**2/3)/h**2
    e=(2*np.sin(w*dt/2)/dt)**2
    def slope(num):
        Y=e[:,:,:num]
        X=k[:num]-k[:num].mean()
        return (Y*X).sum(2)/np.sum(X*X)
    v=slope(7); low=slope(5)
    intercept=e.mean(2)-v*k.mean()
    vg=(w[:,:,6]-w[:,:,4])/(x[6]-x[4])
    return w,r,np.sqrt(np.maximum(v,0)),np.sqrt(np.maximum(low,0)),intercept,vg
def analyze(f):
    with np.load(f) as a:
        y,e,v,E,n,dt,probe,warm=[a[k] for k in ['y','e','v','E','n','dt','probe','warm']]
    avg=e[:,max(0,len(e[0])-6):-1,1:].mean(1)
    frac=avg/np.maximum(avg.sum(1)[:,None],1e-40)
    print(f.stem,'mix',' '.join('%.4f'%x for x in np.median(frac,axis=0)))
    y=np.vstack((y,y.mean(0,keepdims=True)))
    if probe!=-1:return
    w,r,c,l,b,g=fit(y,dt,n)
    q=(r.max((1,2))<=.2)&(c.min(1)>0)&(l.min(1)>0)
    print('pass',q[:-1].sum(),'of',len(q)-1,'avg',q[-1],'c %.6f %.6f'%tuple(c[-1]),'low %.6f %.6f'%tuple(l[-1]),'res %.6g'%r[-1].max(),'vg %.4f %.4f'%tuple(g[-1]),'gap median %.5g'%np.median(abs(np.diff(c[:-1],axis=1))))
    for i in range(len(y)):
        writer.writerow([f.stem,i+1 if i!=len(y)-1 else 0,int(q[i]),*c[i],*l[i],*b[i],*g[i],r[i].max(),*w[i].ravel(),*r[i].ravel()])
if __name__=='__main__':
    with open('fits.csv','w') as out:
        writer=csv.writer(out)
        writer.writerow(['file','seed','passed','c1','c2','low1','low2','b1','b2','g1','g2','rmax']+[f'{key}{j}_{k}' for key in ['w','r'] for j in [1,2] for k in modes])
        for f in sorted(Path('traces').glob('*.npz')):analyze(f)
