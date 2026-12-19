from train994 import *
def report(q,b):
    k=kernels(q)
    x,y=design(k)
    A=np.column_stack([np.ones(len(x)),x/x.std(0)])
    C=np.linalg.lstsq(A,y,rcond=1.e-12)[0]
    res=y-A@C
    # dual weights that annihilate all five centered derivative columns and the constant.
    w=res/np.sum(abs(res)) *2
    scale=np.sum((1-y)*w)
    print('dual',q, 'sum residual',abs(w.sum()),'coeff cancellation',max(abs(w@A)),'response',scale)
    # unit peak budget via trapezoidal integral times 155...1811, includes 100-unit compact probe
    tt=np.arange(1601)/16-50
    p=(1-(tt/50)**2)**4;p*=16/p.sum()
    for label,z in [('dual',w),('span',None)]:
        r=x@b.T-y[:,None]
        if z is None:
            z=np.zeros(len(w));z[np.argmax(r[:,2])]=1;z[np.argmin(r[:,2])]=-1
        Z=np.zeros(len(w)*16);Z[::16]=z
        signal=np.convolve(Z,p)
        print(label,q,'peak',max(abs(signal)),'area',signal.sum()/16,'unit responses',z@r,'nominal microtime',np.round(z@r*3165.5/max(abs(signal)),3))
    # independent minimax solution with free constant gives exact minimum achievable span in probe family
    c=np.r_[np.zeros(6),1.]
    aa=np.vstack([A,-A])
    m=linprog(c,A_ub=np.column_stack([aa,-np.ones(len(aa))]),b_ub=np.r_[y,-y],bounds=(None,None),method='highs')
    assert m.success
    print('minimum span',q,2*m.fun,'active centers',np.flatnonzero(m.ineqlin.marginals) % len(x) +205)
if __name__=='__main__':
    b=np.load('parameters.npz')
    for q in 'lmp':report(q,b[q])
