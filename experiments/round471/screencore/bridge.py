import core as c
from evo import *
N=int(sys.argv[1]);c.mu=s.MU;c.nq=20
p=np.load('c'+str(N)+'_0.33.npz')
r=p['r'];X=p['X']
base=c.fitkernel
def mix(X,N,jac=False):
    c.mode='cw';f,F,*A=base(X,N,jac)
    c.mode='mass';g,K,*B=base(X,N,jac)
    for j in F:F[j]=(1-d)*F[j]+d*K[j]
    if jac:A[0]=(1-d)*A[0]+d*B[0]
    return (1-d)*f+d*g,F,*A
c.fitkernel=mix
a=0;step=.125
while a<1:
    d=min(1,a+step)
    print('mix',d,flush=True)
    z=c.solve(X,.33,r,.25)
    if z is None:
        step/=2
        if step<.003:break
        continue
    X=z;a=d
if a==1:
    tag='mbridge'+str(N)
    np.savez_compressed(tag+'_0.33.npz',X=X,r=r,w=.33)
    evo(['mass',tag,'0.33','.25','.05','1200','60','150'])
