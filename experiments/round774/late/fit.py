import numpy as np
from pathlib import Path
from scipy.integrate import cumulative_trapezoid as ct
from functools import lru_cache
c=.712768189823743
q=.8879636367810232
m=1.4458425181119008
def integral(f):return ct(f,initial=0)
@lru_cache(None)
def get(r,h,tag):
 T=(760 if r==769 else 720)
 path=Path(f'../../round{r}/'+('distances' if r==769 else 'late'))
 x=np.loadtxt(path/f'tour_{tag}_{h}_{T}_2.txt')
 return x.reshape(T+1,-1,3,x.shape[1])
def reg(t,phi,lo,hi,mode):
 mask=(t>=lo)&(t<=hi)
 x=(t[mask]-(lo+hi)/2)*2/(hi-lo)
 Q=[np.ones(len(x)),x,x**2]
 if mode!='bare':
    if mode[0]=='i':
        arg=np.polyfit(x,phi[0][mask],1)[0]*x
    elif mode[0]=='p':arg=phi[1][mask]
    elif mode[0]=='f':arg=np.polyfit(x,phi[1][mask],1)[0]*x
    elif mode[0]=='u':arg=.407*t[mask]
    for j in range(1+int(mode[1])):
        Q +=[x**j*np.cos(2*arg),x**j*np.sin(2*arg)]
 U=np.array(Q).T
 inv=np.linalg.pinv(U)
 w=np.zeros(len(t));w[mask]=inv[2]*8/(hi-lo)**2
 v=np.zeros(len(t));v[mask]=inv[1]*2/(hi-lo)
 def scores(y):
    res=y[mask]-U@(inv@y[mask])
    return w@y,v@y,np.mean(res**2)**.5
 return scores
def records(r,h,D,R):
 k=[28,36,42].index(R)
 if r==767:
    pair,a,b=[get(r,h,f'{s}{D}')[:,:,k,:]for s in ('mw','m','w')]
    single=np.stack([a[:,0],b[:,1]],axis=1)
    probe=np.stack([b[:,0],a[:,1]],axis=1)
    obs=(pair[:,:,3]-single[:,:,3])*np.array([1,-1])
    for j in range(2):
       yield ['M','W'][j],obs[:,j],obs.sum(axis=1),[single[:,j,6],pair[:,j,6]],c**3*[q,m][j]/D**2,probe[:,j,9]*c*c*[-1,1][j],-probe[:,j,7]*D/(c*[q,m][j]),c**3*(q+m)
 else:
    pair,iso=get(r,h,f'pair{D}')[:,:,k,:],get(r,h,'iso')[:,0,k,:]
    y=pair[:,0,3]-pair[:,1,3]
    yield 'WW',y,y,[iso[:,6],pair[:,:,6].mean(axis=1)],2*c**3*q/D**2,None,None,2*c**3*q
def pos_model(t,D,G,front=1):
 tau=D/c
 u=np.maximum(t-tau,0)
 a=G/D**2*(t>tau)
 for i in range(5):
    y=front*G/D**2*tau*u+integral(integral(a))
    a=G/(D-y)**2*(t>tau)
 return y
def fmt(*x):return ' '.join('%.8g'%z for z in x)
def calc(key):
 r,h,D,R,lo,hi=key
 for label,y,Y,phi,a,probe,f,G in records(r,h,D,R):
    t=np.arange(len(y))
    A=integral(integral(a*(D/(D-Y))**2))
    p=pos_model(t,D,G);b=pos_model(t,D,G,0)
    pp=integral(integral(a*(D/(D-p))**2))
    pb=integral(integral(a*(D/(D-b))**2))
    empty=integral(integral(probe)) if probe is not None else np.zeros_like(y)
    for mode in ['bare','i0','i1','i2','i3','f0','p0','p2','u2']:
        score=reg(t,phi,lo,hi,mode)
        val,v,err=score(y)
        g=score(A)[0];gc=score(pp)[0]
        yield [*key,label,mode,*[z*1e6 for z in [val,a,g,gc,score(pb)[0],score(empty)[0]]],100*(val/a-1),100*(val/gc-1),err,y[-1],v,score(p*a*D**2/G)[1]]
if __name__=='__main__':
 print('r h D R lo hi who mode acc fixed measured modeled zeroFront empty errFixed errModel residual closure v vModel')
 for r in [766,767,769]:
    for h in ['.04','.08']:
     for D in (range(200,321,20) if r==769 else [200,240]):
      for R in [28,36,42]:
       for lo,hi in ([(560,760),(600,760),(520,720),(540,740),(480,760),(580,740)] if r==769 else [(480,720),(520,720),(540,720),(560,720),(500,700)]):
        for row in calc((r,h,D,R,lo,hi)):
           print(*row[:8],fmt(*row[8:]))
