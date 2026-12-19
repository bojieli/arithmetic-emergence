from scores import *
def stats(tag,w,s):
    z,B=load(tag,w,s)
    late=z[880*s:]
    m=z[450*s]
    u=late-m
    print(tag,w,'raw second,after magnitude,after scalar,after alignment, H2 min,max, second min/max adjusted')
    p=u.mean(0)
    seq=p[0]-B/2+.046*np.cumsum(np.r_[0,p[6:]])
    print(*np.round(np.r_[seq,u[:,1].min(),u[:,1].max(),(u[:,0]+.046*u[:,1]).min()-B/2,(u[:,0]+.046*u[:,1]).max()-B/2],4))
    # find strongest two-frame convex combination with zero slope
    if u[:,1].min()<0<u[:,1].max():
        i,j=np.where((u[:,1,None]<0)&(u[None,:,1]>0))
        coeff=u[j,1]/(u[j,1]-u[i,1])
        value=coeff*u[i,0]+(1-coeff)*u[j,0]-B/2
        k=value.argmax()
        print('witness',i[k]+880*s,j[k]+880*s,coeff[k],value[k])
for tag in ['weak','mixed','pure']:
    for w in [80,100,120,140,160,240]:
        stats(tag,w,2 if w==240 else 1)
