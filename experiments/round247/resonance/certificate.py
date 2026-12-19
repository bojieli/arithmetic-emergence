"""Interval signs in x=cos(q). No trigonometric function evaluations."""
import json
from pathlib import Path
from interval import D,I
def cheb(x,j):
    a,b=I(1),x
    for _ in range(j):a,b=b,2*x*b-a
    return a
def add(z,w):return z[0]+w[0],z[1]+w[1]
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def scale(a,z):return a*z[0],a*z[1]
K0=I('.20890894205034952')
def mode(x,n,ideal,strict):
    K=K0/n**2 if n>0 else I(D(0),(K0/n**2).h)
    L=lambda j:2*dim*(1-cheb(x,j))
    l=K*L(1)+(1+K0-K)*L(5)
    blend=(I('.8')*L(1)+I('.2')*L(4))
    filt=1-l/(12*(1+K0))
    f0=I('.2')*I('84.79318771573914').ln()-I('.8')
    f1=-f0/(1+I('.04')*f0) if ideal else I('.2')*I('35.209983648649875').ln()-I('.8')
    steps=[2+I('.04')*(r-l) for r in (f0,f1,f1,f0)]
    a,b,c,d=I(1),I(0),I(0),I(1)
    for r in steps:a,b,c,d=r*a-c,r*b-d,a,b
    co=(a+d)/2
    if strict:assert co.h<0 and co.l>-1 and b.h<0 and filt.l>0
    z=((co-a)/b,-(1-co**2).sqrt()/b)
    y=(I(1),I(0))
    states=[]
    for r in steps:
        states.append(y)
        z,y=y,add(scale(r,y),scale(-1,z))
    return co,states,l,blend,filt
def calc(x,n,ideal):
    a,u,l,d,t=mode(x,n,ideal,True)
    b,v,L,D,T=mode(cheb(x,2),n,ideal,True)
    s=(I(0),I(0))
    for x,y in zip(u,v):s=add(s,mul(mul(x,x),y))
    return dict(residual=b-2*a*a+1,cos1=a,cos2=b,re=s[0],im=s[1],full=t*t*T*(l+L/2),blend=t*t*T*(d+D/2))
def encode(v):return [str(v.l),str(v.h)]
def check(n,ideal,guess,width="1e-13"):
    l=D(guess)-D(width)
    r=D(guess)+D(width)
    wl=calc(I(l),n,ideal)['residual']
    wr=calc(I(r),n,ideal)['residual']
    vals=calc(I(l,r),n,ideal)
    assert (wl*wr).h<0 and vals['re'].h<0 and vals['im'].h<0
    assert vals['full'].l>0 and vals['blend'].l>0
    return dict(n=n,dim=dim,ideal=ideal,x=[str(l),str(r)],left=encode(wl),right=encode(wr),**{k:encode(v) for k,v in vals.items()})
dim=2
if __name__=='__main__':
    import model,math
    out=[]
    marks=[]
    for dim in (2,3):
        model.dim=dim
        for ideal in [True,False]:
            for n in range(4-dim,257):
                guess=str(math.cos(model.resonance(n,1)))
                result=check(n,ideal,guess)
                if n in (1,2,4,8,16,64,256):out.append(result)
                marks.append(result)
            guess=str(math.cos(model.resonance(1e20,1)))
            result=check(-256,ideal,guess,'2e-6' if dim==2 else '6e-7')
            out.append(result)
            marks.append(result)
            print(dim,ideal,result['re'],result['im'])
    bounds={k:[str(min(D(row[k][0]) for row in marks)),str(max(D(row[k][1]) for row in marks))] for k in ('cos1','cos2','re','im','full','blend')}
    Path('certified.json').write_text(json.dumps(dict(count=len(marks),bounds=bounds,selected=out),indent=2)+'\n')
