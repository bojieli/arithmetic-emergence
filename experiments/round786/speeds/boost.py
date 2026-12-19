from modes import *
def distribution(label):
    z=np.load('../../round494/moving/'+label+'.npz')
    A=z['A']
    r=c*.02*np.arange(len(A))
    i,j=np.indices((5,5));opp=((-i)%5*5+(-j)%5).ravel()
    s=np.arange(25)
    lookup=np.searchsorted(s[s<=opp],np.minimum(s,opp))
    t=np.clip((416-r)/16,0,1)
    weight=(r*t**3*(10+t*(-15+6*t)))**2
    W=[]
    for m in range(1,5):
        v=m*(A[:,2*m-1]+1j*A[:,2*m])
        H=v.T@(weight[:,None]*v.conj())
        p=np.exp(4j*np.pi*m*np.arange(5)/5)
        W.append(np.kron(H[lookup,:][:,lookup],np.outer(p,p.conj())).real)
    return np.array(W)/np.trace(sum(W))
_,b=table(771)
for label in ['weak','mixed','pure']:
 W=distribution(label)
 z=np.load('../../round494/moving/'+label+'.npz')
 w=float(z['w'])
 for h in [.02,.04,.08]:
    K=operator(b,h,mu,V)
    H=V.T@W[0]@V
    wt,p=np.linalg.eigh(K)
    p0=np.diag(p.T@H@p)/np.trace(H)
    B=p0@wt
    C=1/(p0@(1/wt))
    k=w/np.sqrt(3)/c
    lam,O=np.linalg.eigh(M+k*k*np.diag(1/(1/b).mean(0)))
    C0=np.diag(O.T@W[0]@O)/np.trace(W[0])
    fre=np.sqrt(lam)
    rms=np.sqrt(C0@lam-(C0@fre)**2)
    kg=np.diag(O.T@np.diag(1/(1/b).mean(0))@O)
    print(label,h,'muweight',np.trace(H),'coherent separate rms',np.sqrt(B),np.sqrt(C),np.sqrt(p0@(np.sqrt(wt)-np.sqrt(B))**2),'freqRMS',rms,'v/c finite',k*(C0@(kg/fre))/c,'v/c boost',.5*B/c**2,'neutral',np.sqrt(operator(b,h,0,U[:,:1])[0,0]))
