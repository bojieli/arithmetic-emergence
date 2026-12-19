# frequency continuation of the rotating-lump branch in d dimensions: J(w), E(w)
import sys,os
os.environ['OMP_NUM_THREADS']='1'
from radial import *
from multiprocessing import Pool
start={1:(.0139,12),2:(1.39,12),2.5:(13.9,12),3:(112.47,5),3.25:(250,8),3.5:(1077,12),3.75:(2320,12),4:(5000,12),4.5:(30000,12),5:(232080,12),6:(1.5e7,12)}
def run(a):
    d,R,h,sgn=a;out=[]
    G=Grid(d,R,h);J0,W=start[d]
    s=None
    for JJ,WW in [(J0,W),(J0,8.),(J0*2,W),(J0*4,15.)]:
        Y,u=guess(G,JJ,WW);Y=np.clip(Y,.05,None);s=newton(G,Y,u,J=JJ,maxit=400)
        if s is not None and summary(G,s)['rms']<40:break
    if s is None:return ['FAIL start d=%g'%d]
    w=s['w'];dw=.004*sgn;prev=None;cur=(s['Y'],s['u'])
    out.append('d=%g sgn=%d '%(d,sgn)+fmt(summary(G,s)))
    while 0.02<w+dw<m-1e-5 and abs(dw)>2e-6 and len(out)<400:
        if prev is None:Yg,ug=cur
        else:
            f=dw/prevdw;Yg=cur[0]+f*(cur[0]-prev[0]);ug=cur[1]+f*(cur[1]-prev[1])
        t=newton(G,Yg,ug,w=w+dw,maxit=40)
        if t is None or np.abs(t['u']).max()<1e-6 or np.abs(t['u']-cur[1]).max()>.3*np.abs(cur[1]).max()+1e-3:
            dw/=2;continue
        prev=cur;prevdw=dw;cur=(t['Y'],t['u']);w+=dw
        q=summary(G,t);out.append('d=%g sgn=%d '%(d,sgn)+fmt(q))
        if q['rms']>.45*G.R:break
        if sgn>0:dw=min(dw*1.3,.004,(m-w)*.25)
        else:dw=max(dw*1.3,-.004)
    return out
if __name__=='__main__':
    jobs=[(d,R,h,sgn) for d in start for sgn in (1,-1) for R,h in [(200,.25),(400,.25),(200,.125)]]
    with Pool(len(jobs)) as p:
        for o in p.imap_unordered(run,jobs):
            for l in o:print(l,flush=True)
