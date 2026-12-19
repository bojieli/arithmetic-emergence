from scores import *
for w in [80,100,120,140,160,240]:
    s=2 if w==240 else 1
    for tag in ('weak','mixed','pure'):
        z,cap=load(tag,w,s)
        dl=np.diff(z[:,:2],axis=0)
        dl[np.abs(dl)<1e-200]=0
        late=z[880*s:]
        t=np.arange(880*s,960*s+1)
        avg=late.mean(0)
        u,v=avg[:2]
        c=limits([(u-1.01*avg[3],v),(-u+.99*avg[3],-v)])
        before=limits(np.vstack((z[450*s,:2]-[cap/2,0],dl-[8000,0],-dl-[1.e6,0])))
        def margin(x):
            return (late[:,0]*1.e-6+np.min(late[:,1,None]*x,axis=1)*1.e-6+t-1.008*np.sqrt(t*t-(t-(660*s+w/2))**2)).min()
        print(tag,w,'prior',*before,'margin',margin(before),'path 1% prior',*c,'margin',margin(c))
