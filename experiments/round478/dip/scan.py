from balance import *
import sys
h,N,tag=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
ws=[round(.38776+i*.00002,6) for i in range(21)]
start(h,500,ws,N,tag)
for w in ws:
    d=np.load(f'{tag}_{w}_{N}.npz')
    r,X=d['r'],d['X']
    A=X[-1]@coeff(N).T
    P=[]
    for j in range(2,N+1):
        mu,W=np.linalg.eigh(M(2*j))
        q=(j*w)**2-mu*X[-1,:,0].mean()**2
        assert not np.any((q>0)&((j*w)**2<mu))
        z=np.exp(2j*np.arcsin(h*np.sqrt(q+0j)/2))
        P.extend(8*np.pi/5*j*w*z.imag/h*abs((A[:,j]@W)*r[-1])**2)
    print('power',tag,w,sum(P),P[0],P[2],sum(P[5:10]),sum(P[10:]),flush=True)
