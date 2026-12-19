# round420: reference radial stationary solutions from round412's own radial.py (unmodified import),
# used (a) to reproduce round412's d=3 control numbers and (b) to export radial profiles that the grid
# solver reads as initial data.  Run from /public-tools/dim412 so that `from radial import *` works.
import sys, os
os.environ.setdefault('OMP_NUM_THREADS','8')
sys.path.insert(0,'/public-tools/dim412')
from radial import *

def solve_fixedJ(d,R,h,J,W0=12):
    G=Grid(d,R,h); Y,u=guess(G,J,W0); Y=np.clip(Y,.05,None)
    s=newton(G,Y,u,J=J,maxit=400)
    return G,s

def cont_to_w(d,R,h,J0,W0,wt):
    G=Grid(d,R,h); Y,u=guess(G,J0,W0); Y=np.clip(Y,.05,None)
    s=newton(G,Y,u,J=J0,maxit=400); assert s is not None
    w=s['w']; cur=s
    while abs(wt-w)>1e-12:
        dw=np.clip(wt-w,-.003,.003)
        while True:
            t=newton(G,cur['Y'],cur['u'],w=w+dw,maxit=60)
            if t is not None and np.abs(t['u']).max()>1e-6 and np.abs(t['u']-cur['u']).max()<.3*np.abs(cur['u']).max(): break
            dw/=2; assert abs(dw)>1e-7
        cur=t; w+=dw
    return G,cur

def dump(G,s,fn):
    Y,u=s['Y'],s['u']
    with open(fn,'w') as f:
        for i in range(G.n):
            f.write('%.12g '%G.r[i]+' '.join('%.14g'%v for v in Y[i])+' '+' '.join('%.14g'%v for v in u[i])+'\n')

if __name__=='__main__':
    what=sys.argv[1]
    if what=='control':
        for (R,h) in [(150,0.5),(150,0.25),(400,0.5),(400,0.25),(400,0.125)]:
            G,s=solve_fixedJ(3,R,h,38.39578,14)
            q=summary(G,s)
            print('CTRL',fmt(q),flush=True)
            if (R,h)==(400,0.125): dump(G,s,'/public-tools/grid420/prof_d3_J38.4.txt')
    elif what=='trans':
        # the two round406 continuation labels 1.6 and 1.7 (d=3)
        for (lab,wt) in [('1.6',0.3617771),('1.7',0.3548355),('1.5',0.37),('1.8',0.345),('1.9',0.34),('2.1',0.32),('2.3',0.30)]:
            for (R,h) in [(150,0.5),(300,0.25)]:
                G,s=cont_to_w(3,R,h,53.8,11,wt)
                q=summary(G,s); print('TRANSREF lab=%s R=%g h=%g '%(lab,R,h)+fmt(q),flush=True)
                if (R,h)==(300,0.25): dump(G,s,'/public-tools/grid420/prof_d3_lab%s.txt'%lab)
    elif what=='d4':
        for J in [1600,2200,3000,6000]:
            G,s=solve_fixedJ(4,200,0.25,J,12)
            if s is None: print('FAIL d=4 J=%g'%J,flush=True); continue
            q=summary(G,s); print('D4REF J=%g '%J+fmt(q),flush=True)
            dump(G,s,'/public-tools/grid420/prof_d4_J%g.txt'%J)
    elif what=='d2':
        for J in [1.0,5.0,20.0]:
            G,s=solve_fixedJ(2,200,0.25,J,12)
            if s is None: print('FAIL d=2 J=%g'%J,flush=True); continue
            q=summary(G,s); print('D2REF J=%g '%J+fmt(q),flush=True)
            dump(G,s,'/public-tools/grid420/prof_d2_J%g.txt'%J)
    elif what=='branch':
        import numpy as _np
        for d,R,h,Js in [(3,300,0.25,_np.geomspace(2,3000,60)),
                         (4,200,0.25,_np.geomspace(1500,60000,40)),
                         (2,200,0.25,_np.geomspace(0.05,200,40))]:
            prev=None
            for J in Js:
                G=Grid(d,R,h)
                if prev is not None:
                    s=newton(G,prev[0],prev[1],J=J,maxit=300)
                else: s=None
                if s is None:
                    Y,u=guess(G,J,12); Y=_np.clip(Y,.05,None); s=newton(G,Y,u,J=J,maxit=400)
                if s is None:
                    for W in (6,20,30,40,60):
                        Y,u=guess(G,J,W); Y=_np.clip(Y,.05,None); s=newton(G,Y,u,J=J,maxit=400)
                        if s is not None: break
                if s is None: print('BR d=%d J=%.6g FAIL'%(d,J),flush=True); prev=None; continue
                q=summary(G,s); prev=(s['Y'],s['u'])
                print('BR d=%d '%d+fmt(q),flush=True)
    elif what=='d3set':
        for J in [20.,38.39578,53.752918,56.371795,70.,93.46,135.,200.,400.]:
            G,s=solve_fixedJ(3,300,0.25,J,14)
            if s is None: print('FAIL d=3 J=%g'%J,flush=True); continue
            q=summary(G,s); print('D3REF J=%g '%J+fmt(q),flush=True)
            dump(G,s,'/public-tools/grid420/prof_d3_J%g.txt'%J)
