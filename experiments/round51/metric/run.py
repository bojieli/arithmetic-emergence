from collections import defaultdict
from pathlib import Path
import gzip,math,json
here=Path(__file__).resolve().parent
def read():
    d=defaultdict(lambda:defaultdict(list))
    for name in ('base.gz','more.gz'):
        for line in gzip.open(here/name,'rt'):
            L,h,dt,w,C,S,t,*values=map(float,line.split())
            row=d[L,h,dt,w][C,S]
            assert len(row)==t
            row.append(values)
    for key,r in d.items():
        for val in r.values():assert len(val)==round(80/key[2])+1
    return d
def crossings(y,dt):
    out=[]
    for i in range(1,len(y)-2):
        if y[i]<0<=y[i+1]:
            a,b,c,d=y[i-1:i+3]
            def f(x):return -a*x*(x-1)*(x-2)/6+b*(x+1)*(x-1)*(x-2)/2-c*x*(x+1)*(x-2)/2+d*x*(x+1)*(x-1)/6
            l,r=0.,1.
            for _ in range(43):
                mid=(l+r)/2
                if f(mid)<0:l=mid
                else:r=mid
            out.append(dt*(i+mid))
    return out
def test(key,data,c,s,channel):
    L,h,dt,w=key
    def seq(j,k):return [u[channel] for u in data[j,k]]
    x,y=seq(c,s),[-z for z in seq(-c,s)]
    a,v=seq(c,0),seq(0,s)
    if channel==0:
        onset=round((w-5)/h)
        assert x[:onset]==a[:onset] and y[:onset]==a[:onset]
    free=crossings(a,dt)
    assert len(free)>10
    results=[]
    for raw in (False,True):
        p=[j-(0 if raw else k) for j,k in zip(x,v)]
        n=[j+(0 if raw else k) for j,k in zip(y,v)]
        up,down=crossings(p,dt),crossings(n,dt)
        for t in (20,40,60,80):
            T=round(t/dt)+1
            i=min(sum(z<=t for z in a1) for a1 in (free,up,down))-1
            pos,neg=up[i]-free[i],down[i]-free[i]
            den=sum(z*z for z in a[:T])
            signal=math.sqrt(sum((r-u)**2+(q-u)**2 for r,q,u in zip(p[:T],n,a))/(2*den))
            odd=math.sqrt(sum((r-q)**2 for r,q in zip(p[:T],n))/(4*den))
            results.append(dict(raw=raw,t=t,index=i,free_crossing=free[i],plus=pos,minus=neg,mean=(pos+neg)/2,antisymmetric=(pos-neg)/2,
             signal=signal,bound=odd/signal if signal else None,
             core=min(u[2]/u[3] for sign in (1,-1) for u in data[sign*c,s][:T])))
    return dict(L=L,h=h,dt=dt,w=w,c=c,s=s,channel=channel,period=(free[-1]-free[0])/(len(free)-1),windows=results)
if __name__=='__main__':
    groups=read()
    out=[]
    for key,curves in groups.items():
        if (1.,-.003) in curves:
            for c in (1.,.4):
                assert all(a[0]==-b[0] and a[1]==-b[1] for a,b in zip(curves[c,-.003],curves[-c,.003]))
        assert all(not any(row) for row in curves[0.,0.])
        for c,s in curves:
            if c<=0 or not s:continue
            for ch in (0,1):
                row=test(key,curves,c,s,ch);out.append(row)
                a=row['windows'][3]
                if ch==1:print(key,c,s,*('% .7g'%a[k] for k in ('plus','minus','mean','signal','bound','core')))
    (here/'results.json').write_text(json.dumps(out,indent=2)+'\n')
