# Peak finding in the block-averaged charge density dumped by grid.cu (cg=<blk> cgfile=...).
# File layout: int32 header [d, n, cg, ncoarse, 0,0,0,0] then frames of
#   float32 t, then 3*ncoarse float32: <|psi|^2>, charge density, phi, each block-SUMMED (not averaged).
# For each frame: number of connected regions above a threshold in charge density, and for the largest
# few, their charge (sum of rho over the region times the cell volume) and rms radius about their own
# centroid.  Periodic box.
import sys, numpy as np
from collections import deque

def frames(fn):
    a=np.fromfile(fn,dtype=np.int32,count=8)
    d,n,cg,nc=int(a[0]),int(a[1]),int(a[2]),int(a[3])
    m=(n+cg-1)//cg
    rec=1+3*nc
    raw=np.fromfile(fn,dtype=np.float32,offset=32)
    k=len(raw)//rec
    raw=raw[:k*rec].reshape(k,rec)
    for i in range(k):
        t=float(raw[i,0]); f=raw[i,1:].reshape(3,nc)
        yield d,n,cg,m,t,f

def label(mask,shape):
    lab=-np.ones(mask.size,dtype=np.int64)
    idx=np.flatnonzero(mask)
    s=np.array(shape); st=np.ones(len(shape),dtype=np.int64)
    for k in range(len(shape)-2,-1,-1): st[k]=st[k+1]*shape[k+1]
    cur=0; groups=[]
    inmask=mask.ravel()
    for start in idx:
        if lab[start]>=0: continue
        q=deque([start]); lab[start]=cur; g=[start]
        while q:
            i=q.popleft()
            co=[(i//st[k])%s[k] for k in range(len(shape))]
            for k in range(len(shape)):
                for dd in (-1,1):
                    c2=list(co); c2[k]=(c2[k]+dd)%s[k]
                    j=int(sum(c2[k2]*st[k2] for k2 in range(len(shape))))
                    if inmask[j] and lab[j]<0: lab[j]=cur; q.append(j); g.append(j)
        groups.append(np.array(g)); cur+=1
    return lab,groups

def analyse(fn,frac=0.25,maxframes=None,stride=1):
    out=[]
    fr=list(frames(fn))
    if maxframes: fr=fr[::max(1,len(fr)//maxframes)]
    for d,n,cg,m,t,f in fr[::stride]:
        shape=tuple([m]*d)
        rho=f[1].reshape(shape)            # block-summed charge (times h^d already? no: raw sum of density)
        a2=f[0].reshape(shape)
        tot=rho.sum()
        import os as _os
        thr=max(frac*rho.max(), float(_os.environ.get('THRMULT','0'))*rho.mean())
        if rho.max()<=0: out.append((t,0,0,0,0,0)); continue
        mask=(rho>thr)
        lab,groups=label(mask,shape)
        info=[]
        for g in groups:
            w=rho.ravel()[g]
            if w.sum()<=0: continue
            co=np.array([[(i//(m**(d-1-k)))%m for k in range(d)] for i in g],dtype=float)
            # periodic centroid
            cen=[]
            for k in range(d):
                ang=2*np.pi*co[:,k]/m
                cen.append((np.arctan2((w*np.sin(ang)).sum(),(w*np.cos(ang)).sum())%(2*np.pi))*m/(2*np.pi))
            dd=co-np.array(cen); dd=(dd+m/2)%m-m/2
            r2=(w*(dd**2).sum(1)).sum()/w.sum()
            info.append((w.sum(),np.sqrt(r2)*cg,len(g),cen))
        info.sort(key=lambda x:-x[0])
        out.append((t,len(info),tot,info[:4],a2.max(),rho.max()))
    return out,(d,n,cg,m)

if __name__=='__main__':
    import os
    H=float(os.environ.get('H','0.5'))
    for fn in sys.argv[1:]:
        try: res,geo=analyse(fn,frac=float(__import__('os').environ.get('FRAC','0.25')),maxframes=12)
        except Exception as e: print('ERR',fn,e); continue
        d,n,cg,m=geo
        hd=H**d
        print('## %s d=%d n=%d cg=%d m=%d h=%g  (charges = block sums * h^d)'%(fn,d,n,cg,m,H))
        for t,ng,tot,info,a2m,rm in res:
            s='t=%7.1f npeak=%3d Jtot=%.5g maxa2=%.4g'%(t,ng,tot*hd,a2m)
            for (q,r,nv,cen) in info:
                s+=' | J=%.4g r=%.3g nv=%d'%(q*hd,r*H,nv)
            print(s)
