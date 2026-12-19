from study import *
def bound(x,table,gap):
    p=phase(x)
    A,v=lookup(table,p).T
    h=np.linalg.norm(x.reshape(-1,25,5)@carrier,axis=1)/(1+x.mean(1))-v
    assert np.diff(A).min()>0 and 1+.046*h.min()>0
    dH=.046e6*np.diff(A)*(h[:-1]+h[1:])/2
    H=np.r_[0,np.cumsum(dH)]
    B=np.zeros((len(A),2))
    for j in range(1,len(A)):
        i=np.arange(max(j-7,0),j)
        i=i[(p[j]-p[i])<=gap] if gap>0 else i[j-i<=-gap]
        assert len(i)>0 and np.max(p[j]-p[i])<np.pi
        v=B[i]+(.046e6*(A[j]-A[i])*(h[j]+h[i])/2-H[j]+H[i])[:,None]
        B[j]=v[:,0].min(),v[:,1].max()
    return np.round([np.abs(B).max(),B[-1,0],B[-1,1]],4)
for r in cases:
    for name in (['high']if r==970 else ['high','low']):
        for q in 'lmp':
            a,x=load(r,q,name,1)
            print(r,q,name,*[bound(x,build_table(a),g)for g in (-2,-3,-4,-7,1.25,1.60,2.10,2.51)])
