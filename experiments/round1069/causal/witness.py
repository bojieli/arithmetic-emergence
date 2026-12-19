from study import *
from scipy.integrate import cumulative_trapezoid as integ
def stress(r,limit):
    a,x=load(r,'p','high',1)
    dense=batch(a,x,'p')[:,1]
    p=phase(x)
    A,v=lookup(build_table(a),p).T
    h=np.linalg.norm(x.reshape(-1,25,5)@carrier,axis=1)/(1+x.mean(1))-v
    e=.046e6*integ(h,A,initial=0)
    B=np.zeros(len(x))
    prev=np.zeros(len(x),dtype=int)
    for j in range(1,len(x)):
        i=np.arange(max(0,j-7),j)
        i=i[p[j]-p[i]<=limit]
        z=B[i]+.046e6*(h[j]+h[i])*(A[j]-A[i])/2-e[j]+e[i]
        k=np.argmin(z)
        B[j]=z[k]
        prev[j]=i[k]
    i=[len(x)-1]
    while i[-1]>0:i.append(prev[i[-1]])
    i=np.array(i[::-1])
    y=stream(a,x[i])[:,1]
    d=(y-dense[i])*1e6
    assert abs(B[-1]-d[-1])<1e-4
    print(r,limit,len(i),np.max(np.diff(p[i])),np.mean(d*d)**.5,d[-1])
    if limit==3.1:np.savetxt(f'stress{r}.txt',i,fmt='%d')
for r in cases:
 for limit in [1.25,1.6,2.1,2.51,3.1]:stress(r,limit)
