from family import *
def outgoing(w,Y,j,h,om):
    W=np.sqrt(weights)
    mu,V=np.linalg.eigh(M(j)*W[:,None]/W)
    def D(s):
        k=np.sqrt((w*j+s)**2-mu*Y**2+0j)
        z=np.exp(2j*np.arcsin(k*h/2))
        return (V*z)@V.conj().T*W/W[:,None]
    a=D(om);b=D(-np.conj(om)).conj()
    return np.block([[a+b,1j*(a-b)],[-1j*(a-b),a+b]])/2
def adjust(A,w,h,om):
    D=np.zeros((9*n,9*n),complex)
    for j in range(1,5):
        u=slice((2*j-1)*n,(2*j+1)*n)
        D[u,u]=outgoing(w,A[-1,0].mean(),j,h,om)-outgoing(w,A[-1,0].mean(),j,h,0)
    L=A.size-9*n
    return sp.block_diag((sp.csr_matrix((L,L)),D/h**2),format='csc')
