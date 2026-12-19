from validate import *
from run import ids
from events import angle
for law,tag,m in cases():
    if tag in ('old','0'):continue
    a,z,p,*_=record(law,'0',m)
    a0,b0=map(int,tag)
    i,j,k=np.indices((5,5,5)).reshape(3,125)
    perm=25*((i-a0)%5)+5*((j-b0)%5)+(k-a0*j)%5
    assert np.array_equal(perm[ids],ids[perm])
    x=a[:,2:127][:,perm]
    z1=x@V
    q=run(z1,24)[0];q-=q[40]
    cp=np.max(abs(q[40:]-p[40:]))
    y=np.cumsum(angle(z[40:-1],z[41:]))
    y1=np.cumsum(angle(z1[40:-1],z1[41:]))
    errplane=np.max(abs(ticks(x[40:])[:,:2]-ticks(a[40:,2:127])[:,:2]))
    print(law,tag,m,cp,np.max(abs(y-y1)),errplane)
