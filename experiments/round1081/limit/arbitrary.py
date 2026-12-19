from compare import *
from tight import trial
from scipy.optimize import linprog
@lru_cache(None)
def ceiling(w):return (w.best(w.times)[1]-w.times)*1e6
def minimax(rows):
    lp=linprog([0,1],A_ub=np.c_[rows[:,1],-np.ones(len(rows))],b_ub=-rows[:,0],bounds=[(None,None),(0,None)])
    assert lp.success
    ids=np.flatnonzero(-lp.ineqlin.marginals>1e-8)
    return lp.x[0],lp.x[1],ids,-lp.ineqlin.marginals[ids]
def test(label,w,x,u):
    print(label)
    t=w.times
    D=(np.mean(w.W(450))-450)*1e6
    # Any exact candidate obeys all prefixes. Allow up to 500 microtime additional per reading
    # in this step so bounds also apply to readout perturbation problem below.
    raw,H=u.T
    J=H>0
    if not np.any(J):
        print('no upper coefficient bound');return
    cm=min((ceiling(w)[J]+500-raw[J])/H[J])
    cn=(raw[450]-500-D)/(-H[450])
    assert H[450]<0
    bound=np.minimum(raw+cn*H,raw+cm*H)*1e-6-.0005
    K=660+w.d/2
    clear=bound+t-(1+w.e)*np.sqrt(np.maximum(t*t-(t-K)**2,0))
    print('coefficient interval under 500 perturbation and minimum endpoint clearance margin',cn,cm,min(clear[880:]))
    assert min(clear[880:])>0 and cm>=cn
    z=u[880:]-u[450]-[D,0]
    rows=np.vstack([u[450]-[D,0],z])
    c,a,i,lam=minimax(rows)
    idx=np.r_[450,880:961]
    print('optimal c, excess, witnesses',c,a,idx[i],lam,'raw slope',rows[i])
    # Require post-clearance nonincrease at all times. For sup errors δ at both endpoints,
    # i≥1 → j constraint loses 2δ, initial age fixed gives δ.
    j,k=np.triu_indices(81,1)
    allrows=np.vstack([u[:]-np.c_[ceiling(w),np.zeros(len(t))],z/2,(z[k]-z[j])/2])
    c,a,i,lam=minimax(allrows)
    print('minimax sup c, δ, witnesses',c,a,i,lam,'rows',allrows[i])
    # Affine dual bound for any coefficient using tight incremental inequalities at exact locations.
    # Normalized period over all contiguous sampled-position segments.
    if 'original' in label:return
    v,r=w.W(t,x)
    A,R=trial(w,x,12)
    s=np.r_[0,np.cumsum(A-1+R)*1e6]
    residual=u-np.c_[s,np.zeros(len(t))]
    V=[]
    for h in range(35):
        b,c=([.046,0] [h],0) if h<=1 else minimax(np.array(V))[:2]
        y=residual@[1,b]
        pair=.5*(y-np.minimum.accumulate(y))
        if pair.max()>y.max():
            j=pair.argmax();i=y[:j].argmin();v=(residual[j]-residual[i])/2
        else:
            j=y.argmax();i=0;v=residual[j]
        if h>=2 and max(pair.max(),y.max())<c+1e-7:break
        V.append(v)
        if h==1 and V[0][1]*V[1][1]>=0:
            # enforce initial bounded master
            V.extend([residual[residual[:,1].argmin()],residual[residual[:,1].argmax()]])
    b,c,i,lam=minimax(np.array(V))
    assert h<34
    print('sampled path c, δ witnesses',b,c,np.array(V)[i],lam)
if __name__=='__main__':
 for case in cases():test(*case)
