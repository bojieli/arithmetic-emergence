import os
from evo import *
import core as c
def high(mode,w,h,R,N,tag):
    p=np.load('l.'+str(w).split('.')[1]+'-4_1.npz' if w>.38 else 'd'+mode+'.5-120-6_'+str(w)+'.npz')
    r=(np.arange(round(R/h))+.5)*h
    n=p['X'].shape[2]
    X=np.array([[np.interp(r,p['r'],p['X'][:,k,j],right=(1. if j==0 else 0.)) for k in range(5)] for j in range(n)]).T
    c.mode=mode;c.mu=s.MU;c.nq=20
    X=np.pad(X,((0,0),(0,0),(0,2*N-n)))
    Z=c.solve(X,w,r,h)
    if Z is None:return
    np.savez_compressed(tag+f'_{w}.npz',X=Z,r=r,w=w)
    if h==.25:
        evo([mode,tag,str(w),'.25','.05','1200','60','150'])
def iso(mode,tag,w):
    path='_'.join([mode,tag,w,'.25','.05','1200','60','150'])
    E=np.loadtxt(path+'.txt',skiprows=1)[0,4]
    h=.25
    G=s.b.Grid(3,200,h)
    s.configure(G,s.MU,mode)
    z=np.load(os.environ.get('R445','../r445')+'/'+mode+'-1.0-200.0-0.25.npz')
    p=dict(Y=z['Y'],u=z['u'],w=float(z['w']),E=float(z['E']))
    for i in range(100):
        if abs(E-p['E'])<1e-7:break
        v=np.hstack([np.zeros_like(p['Y']),G.w[:,None]*p['u']]).ravel()
        om=p['w']
        J=om*np.sum(G.w[:,None]*p['u']**2)/5
        d=J+4*om**3/5*v@s.b.splu(s.b.sparse_hessian(G,p['Y'],p['u'],om)).solve(v)
        p=s.b.newton(G,p['Y'],p['u'],w=om+np.clip((E-p['E'])/d,-.003,.003))
    assert abs(E-p['E'])<1e-7
    print('matched',mode,tag,w,E,p['E'],p['w'],flush=True)
    evo([mode,'switch',str(p['w']),'.25','.05','1200','60','150'])
if __name__=='__main__':
    if sys.argv[1]=='iso':iso(*sys.argv[2:])
    else:high(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
