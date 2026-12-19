from probe import *
from scipy.sparse import csr_matrix
# Solve the unmodified nonlinear spatially uniform cell, including secular drift.
def trial(nw,k):
    N=125*nw
    V,g=graph(nw)
    L=csr_matrix((6*np.eye(N)-np.eye(N)[g].sum(0))/8)
    amplitudes=1.e-2*2.**(-np.arange(9))
    v=np.zeros((N,2*len(amplitudes)))
    v[0]=np.r_[amplitudes,-amplitudes]
    x=np.zeros_like(v)
    h=1/k
    # Express deviations directly to avoid precision loss near X=1
    def f(x):return -.5*(1+x)*(L@(x*(2+x)))
    X=[x.copy()]
    for j in range(160*k):
        a=f(x);b=f(x+h*v/2)
        c=f(x+h*v/2+h*h*a/4);d=f(x+h*v+h*h*b/2)
        x+=h*v+h*h*(a+b+c)/6
        v+=h*(a+2*b+2*c+d)/6
        if (j+1)%(2*k)==0:X.append(x.copy())
    u=np.stack(X)
    pos,neg=np.split(u,2,axis=2)
    S=(pos-neg)/(2*amplitudes)
    print('peak at six selected scales with gain 1.25',1.25*abs(u[:,:, [2,3,4,11,12,13]]).max(),flush=True)
    t,W=weights(nw)
    e,K=kernels(L.toarray())
    R=ranks(nw)
    true=K[1:3]/R[:,None]
    exact=design(levels(nw),t)[:,1:]@K/N
    def score(Z):
        c=np.einsum('it,tnk->ink',W,Z)
        pred=c[1:]/c[0]/R[:,None,None]
        return np.max(abs(pred-true[...,None]),axis=(0,1)),np.max(abs(Z-exact[...,None]),axis=(0,1))
    first=score(pos/amplitudes)
    sym=score(S)
    rich=(4*S[:,:,1:]-S[:,:,:-1])/3
    second=score(rich)
    third=score((16*rich[:,:,1:]-rich[:,:,:-1])/15)
    print('N k amplitudes first sym Richardson4 Richardson6 sym waveform Richmond4_wave Richmond6_wave',flush=True)
    for i,a in enumerate(amplitudes):
        print(N,k,a,first[0][i],sym[0][i],second[0][i-1] if i else '-',third[0][i-2] if i>1 else '-',sym[1][i],second[1][i-1] if i else '-',third[1][i-2] if i>1 else '-',flush=True)
    return S,u[:,:, [2,3,4,11,12,13]]
if __name__=='__main__':
 for nw in (1,5):
    for k in (8,16,32,64):u,raw=trial(nw,k)
    np.savez_compressed(f'pulses{125*nw}.npz',S=u[:,:,:6],raw=raw)
