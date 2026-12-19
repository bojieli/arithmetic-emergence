from motion import *
# kinematic curvature measured independently on coasting segments by quadratic regression.
def metric(t,x):
    p=np.polyfit(t-np.mean(t),x,2)
    return p[2],p[1],2*p[0]
for n in [945,969,990,1004]:
    if n==945:q=record(n,'high')
    else:q=parity(n)[0]
    u=record(945,'high')
    for lo,hi in [(400,720),(430,690),(480,680),(480,720),(400,560),(560,720)]:
        t=np.arange(lo,hi+1)
        a=metric(t,q[t])
        w=metric(t,u[t])
        print(n,lo,hi,np.round(a,10),'k from Δa/x',round(1.e6*(w[2]-a[2])/a[0],5))
# Cubic-spline trajectory residual test 
g,k,*_=train()
q=F(record(947,'high'),947,120,c/C)
f=predict(q,g,k)
x=parity(1006)[0]
print('R1006 relative to adjusted uniform and harmonic estimate')
for l,h in [(200,399),(400,579),(580,719),(720,799),(800,960)]:
    t=np.arange(l,h+1)
    print(l,h,'RMS raw, harmonic, gain-only',*[np.mean((x[t]-a[t])**2)**.5 for a in [q,f,g*q]])
