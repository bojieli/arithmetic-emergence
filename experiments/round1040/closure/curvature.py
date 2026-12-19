from motion import *
def metric(t,x):
    p=np.polyfit(t-np.mean(t),x,2)
    return p[2],2*p[0]
for site in [990,969]:
    y=parity(site)[0]
    u=record(945,'high')
    g=train(site)[0]
    q=F(record(947,'high'),947,120,c/C)
    for lo,hi in [(400,720),(430,690),(480,680),(480,720),(400,560),(560,720)]:
        t=np.arange(lo,hi+1)
        x,a=metric(t,y[t])
        k=(metric(t,u[t])[1]-a)/x
        z=predict(q,g,k)
        print(site,lo,hi,'k',k,'return',vals(z),'arithmetic weights change',np.linalg.solve(np.stack([vals(predict(qstep(t),g,k))[1:]for t in [450,660]],axis=1),-vals(z)[1:]))
