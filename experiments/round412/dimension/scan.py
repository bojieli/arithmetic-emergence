# scan of fixed-charge stationary lumps over d, J, initial width; prints one line per attempt
import sys,os
os.environ['OMP_NUM_THREADS']='1'
from radial import *
from multiprocessing import Pool
def job(a):
    d,J,W,R,h=a
    try:
        G=Grid(d,R,h);Y,u=guess(G,J,W)
        if Y.min()<0.05:Y=np.clip(Y,0.05,None)
        s=newton(G,Y,u,J=J,maxit=400)
        if s is None:return 'FAIL d=%g J=%g W=%g R=%g h=%g'%(d,J,W,R,h)
        return 'OK W0=%g it=%d '%(W,s['it'])+fmt(summary(G,s))
    except Exception as e:
        return 'ERR d=%g J=%g W=%g R=%g h=%g %r'%(d,J,W,R,h,e)
Js={1:np.geomspace(.003,30,13),2:np.geomspace(.03,300,13),2.5:np.geomspace(.3,300,10),3:np.geomspace(2,2000,13),3.5:np.geomspace(5,5000,10),3.75:np.geomspace(5,5000,10),
    4:np.geomspace(5,50000,17),5:np.geomspace(5,5e6,19)}
jobs=[(d,J,W,R,h) for d in Js for J in Js[d] for W in [2.,5.,12.,30.] for R,h in [(200,.25),(100,.125)]]
if __name__=='__main__':
    with Pool(100) as p:
        for o in p.imap_unordered(job,jobs):print(o,flush=True)
