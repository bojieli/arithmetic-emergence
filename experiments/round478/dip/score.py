import numpy as np,glob
from radial import M
def score(f):
    w=float(f[1:].split('_')[0])
    a=np.loadtxt(f,skiprows=1)
    t,F100,F200,X200,work,X100=a[:,-6:].T
    assert t[-1]==12000
    z=a[:,:100].reshape(len(t),2,5,5,2)
    for start in [4000,6000,8000]:
        q=t>=start; A=np.hanning(sum(q));A/=A.sum()
        def mean(x):return A@x[q]
        def deriv(x):return A@np.gradient(x,t)[q]
        P=[]
        for j in range(1,6):
            k=(2*j)%5
            U=np.linalg.eigh(M(k))[1]
            ang=np.exp(-2j*np.pi*k*np.arange(5)/5)/5
            Z=U.T@np.einsum('t,trxsj,s->rxj',A*np.exp(1j*j*w*t[q]),z[q],ang,optimize=True)
            P.append(-8*np.pi/5*(Z[...,0]*Z[...,1].conj()).real)
        P=np.array(P)
        print(f,start,*['%.7g'%x for x in [deriv(X100),deriv(X200),deriv(work),mean(F100),mean(F200),P[:,0].sum(),P[:,1].sum(),P[1,0,0],P[1,0,2],P[2,0].sum(),P[0,0].sum(),P[3:,0].sum()]])
print('run start X100 X200 work F100 F200 coherent100 coherent200 P2light P2third P3 P1 P4+5')
for f in sorted(glob.glob('q*.txt')):score(f)
