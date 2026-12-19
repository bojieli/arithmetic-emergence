import sys
sys.path.insert(0,'../../round922/latent')
import validate922 as v
sys.path.insert(0,'../../round939/scale')
import importlib.util as lib
def imp(tag,path):
    spec=lib.spec_from_file_location(tag,path);module=lib.module_from_spec(spec);spec.loader.exec_module(module);return module
V=imp("v939","../../round939/scale/validate.py")
import numpy as np
from functools import lru_cache
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
groups=[(['860/memory/pulse','865/reverse/reverse'],1080,'lm'),(['872/echo/echo','872/echo/opposite'],720,'lmp'),(['864/delay/early'],720,'lm'),(['856/weak/positive','856/weak/negative'],720,'lm')]
triple=[(['938/triple/pair','938/triple/inverse'],1080,'lmp')]
def phase(z,method):
    return V.phase(z) if method=='overlap' else v.projected(z)
def coord(z):
    y=v.zeta(z)
    h=np.unwrap(np.angle(y))
    if len(h)<2000:return v.smooth(y,h,h[-1])[0]
    pieces=[]
    for j in range(0,len(h),1000):
        lo=max(j-60,0);hi=min(j+1060,len(h))
        # Same absolute phase convention as the first piece.
        q=v.smooth(y[lo:hi],h[lo:hi],h[hi-1])[0]
        if j:q+=pieces[-1][-1]-q[j-lo-1]
        pieces.append(q[j-lo:j-lo+1000])
    return np.concatenate(pieces)
@lru_cache(None)
def iso(q,k=0):
    f='863/third' if q=='p' else '860/memory'
    return np.load(f'../../round{f}/isolated_{q}200_.04_1080_2.npy')[:,k]
@lru_cache(None)
def record(tag,q,k,n):
    return np.load(f'../../round{tag}_{q}200_.04_{n}_2.npy')[:,k]
def interp(x,y,u,n=16):
    j=np.searchsorted(x,u).clip(n//2,len(x)-n//2)
    ix=j[:,None]+np.arange(-n//2,n//2)
    xi=x[ix]
    w=xi[:,:,None]-xi[:,None,:]
    k=np.arange(n);w[:,k,k]=1
    A=(u[:,None]-xi)[:,None,:]/w;A[:,k,k]=1
    return np.einsum('ij,ijk->ik',np.prod(A,axis=2),y[ix])
@lru_cache(None)
def table(k,method,clock):
    z=iso('l',k)
    C=coord(z) if clock=='ellipse' else phase(z,method)
    fields={}
    for q in 'lmp':
        a=iso(q,k)
        fields[q]=phase(a,method),np.column_stack([C,V.features(a)[:,1:]])
    return C,fields
def obs(u,v):
    x=u-u[0];dx=np.diff(x)
    w=np.r_[dx,0]+np.r_[0,dx];w/=w.sum();z=x-w@x
    b=(z*w)@v[:,0]/((z*w)@z)
    f=w*x*(x[-1]-x)
    return np.r_[b,f@v[:,1:]/f.sum()]
def one(tag,q,k,n,ids,method='project',clock='ellipse',cal=None):
    C,fields=table(k,method,clock) if cal is None else cal
    a=record(tag,q,k,n)[ids];p=phase(a,method)
    if np.any(np.diff(p)<=0):raise ValueError('winding')
    ref=interp(*fields[q],p)
    x=V.features(a)[:,1:]-ref[:,1:]
    return C[ids],np.column_stack([ref[:,0]-C[ids],x])
def measure(ids0,method='project',clock='ellipse',k=0,cases=groups,cal=None):
    groups0=[]
    for names,n,qs in cases:
        windows=[(740,900),(900,1072)] if cases==triple else [(540,712),(600,712)]+([(720,900),(900,1072)] if n==1080 else [])
        ids=ids0[ids0<=n]
        all0=[]
        for tag in names:
            y=[]
            for q in qs:
                c,d=one(tag,q,k,n,ids,method,clock,cal)
                r=[]
                for lo,hi in windows:
                    mask=(ids>=lo)&(ids<=hi)
                    r.append(obs(c[mask],d[mask]))
                y.append(r)
            all0.append(y)
        groups0.append((names,qs,np.array(all0)))
    return groups0
def score(measured,coef=V.coeff,detail=False):
    r=[];s=[];e=[]
    for names,qs,rows in measured:
        a=rows[:,:,:,0]
        b=np.einsum('ijkf,jf->ijk',rows[:,:,:,1:],np.array([coef(q)for q in qs]))
        y=np.stack([a,a-b],axis=-1)*1e6
        d=y[:,1:]-y[:,:1]
        odd=(d[0]-d[1])/2 if len(names)>1 else d[0]
        if detail:print(names[0],np.round(odd,3))
        r.extend(y.reshape(-1,2));s.extend(d.reshape(-1,2));e.extend(odd.reshape(-1,2))
    return np.array([V.rms(v) for v in [r,s,e]])
def main():
    for q in 'lmp':print('R939',q,V.coeff(q))
    for k in [0,1]:
        for method in ['project','overlap']:
            for clock in ['ellipse','angle']:
                m=measure(np.arange(1081),method,clock,k)
                print(k,method,clock,score(m,detail=(method=='project' and clock=='ellipse')))
if __name__=='__main__':main()
