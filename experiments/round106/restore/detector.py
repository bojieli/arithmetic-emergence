"""Receiver only. No input labels, mask, launch tick or source targets."""
from functools import lru_cache
from math import tau,tan,comb,log,fsum
from cmath import exp
h=.19671567867310397
R=[exp(-1j*tau*k/5) for k in range(5)]
def vertical(grad):
    # Sector-neutral W filter. Only displacement magnitude five is needed.
    x={5:1.};vals=[]
    for t in range(27):
        v=x.get(0,0.)
        if grad:v=(x.get(-1,0.)+2*v+x.get(1,0.))/4
        vals.append(v)
        y={}
        for i,w in x.items():
            for j in (-1,1,-5,5):y[i+j]=y.get(i+j,0.)+w*(.1 if abs(j)==1 else .4)
        x=y
    return vals
@lru_cache(None)
def powers(grad):
    v=vertical(grad)
    return [[comb(j,k)*(2/3)**k*(1/3)**(j-k)*v[j-k] for k in range(j)] for j in range(27)]
@lru_cache(None)
def weights(checker,start,grad):
    # P_j for a perturbation on one current slice only.
    v=powers(grad)
    old=[0.];cur=[1.]
    rows=[]
    for j in range(1,35-start):
        U=abs(checker[(start+j-2)%8])
        fp=.1*log(U*U)-.8
        if U<60:fp-=.2*1.9932388495541742*(U-35.207678554106884)/35.207678554106884
        beta=2+h*h*(fp-7.5)
        nxt=[0.]*(j+1)
        for k,q in enumerate(cur):
            nxt[k]+=beta*q
            nxt[k+1]+=h*h*7.5*q
        for k,q in enumerate(old):nxt[k]-=q
        rows.append([fsum(nxt[r]*v[r][k] for r in range(k+1,j+1))/(h*h) for k in range(j)])
        old,cur=cur,nxt
    return rows
def series(checker,start,mom,grad):
    if start==None:return [0.]*34
    return [0.]*start+[sum(a*b for a,b in zip(moment,mom)) for moment in weights(checker,start,grad)]
def decision(seq,earliest=0,cut=1e-8):
    last=None
    for i,z in enumerate(seq):
        if i<earliest:continue
        curr=None
        for j,u in enumerate(R):
            v=z*u
            if abs(v.real)>cut and abs(v.imag)<tan(tau/40)*abs(v.real):
                curr=j;break
        if curr!=None and curr==last:return i,curr
        last=curr
    return None,None
def transform(d):
    tA=next((j for j in range(8,34) if d[6*j+5]>.01),None)
    tB=next((j for j in range(8,34) if d[6*j+4]>.0005),None)
    gate=max(tA,tB)+1 if tA!=None and tB!=None else 34
    c=tuple(d[3:48:6])
    seq=[complex(d[i],d[i+1]) for i in range(0,204,6)]
    g=d[2:204:6]
    results={'raw':(seq,g,0)}
    results['gate']=(seq,g,gate)
    for a,name in enumerate(('full','patch','small')):
        r=204+78*a
        m=d[r:r+78:3]
        z=[complex(d[j+1],d[j+2]) for j in range(r,r+78,3)]
        s=[x-y for x,y in zip(seq,series(c,tB,z,False))]
        fg=[x-y for x,y in zip(g,series(c,tA,m,True))]
        if not a:results['open']=(s,fg,0)
        results[name]=(s,fg,gate)
    return tA,tB,results
