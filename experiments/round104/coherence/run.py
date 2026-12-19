from array import array
from cmath import exp
from itertools import product
from math import tau,cos,tan,fsum,sqrt,sin
from statistics import fmean
from pathlib import Path
from symcases import full as settings
from masks import mask
from gpu import keys,modes
import json,hashlib
COS=[cos(tau*z/5) for z in range(5)]
E=[exp(-1j*tau*j/5) for j in range(5)]
gate=tan(tau/40)
h=.19671567867310397
def first(n,mode,phase):
    total=0j
    for x,j in product(range(-5,5),repeat=2):
        v,delay=mask(n,mode,phase,x,5*j,1)
        if not delay:total+=cos(v)*E[j%5]
    return total*.05*h*h/200
def aggregate(raw):
    for i in range(0,len(raw),502):
        d=raw[i:i+502];r=[0.]*32
        for v in range(100):
            j=(v//10)%5
            z=d[5*v:5*v+5];s=sum(z)
            for k,t in enumerate(z):
                r[5*j+k]+=t;r[25+j]+=abs(5*t-s)
        r[30:32]=d[500:502]
        yield from r
def records(n,m):
    if m:x=array('d',Path(f'{n}_{m}.bin').read_bytes())
    else:
        base=Path(f'../../round102/trigger/{n}.bin').read_bytes()
        assert hashlib.sha256(base).hexdigest()==Path(f'{n}_clean.sha256').read_text().split()[0]
        x=array('d',aggregate(array('d',base)))
    assert len(x)==288*34*32
    out={}
    pos=0
    for key in product(range(8),range(-1,5),range(-1,5)):
        z=[];v=[];g=[]
        for j in range(34):
            y=x[pos:pos+32];pos+=32
            # Centering removes residual mean × rounded Fourier weights.
            z.append(sum(sum((y[5*r+t]-y[5*r])*COS[t] for t in range(5))*E[r] for r in range(5))/500)
            v.append(sum(y[25+r]*E[r] for r in range(5))/2500)
            g.append(y[30]-y[31])
        out[key]=(z,v,g)
    return out
def decide(seq,cut=1e-8):
    last=None
    for i,z in enumerate(seq):
        winner=None
        for k,e in enumerate(E):
            u=z*e
            if abs(u.real)>cut and abs(u.imag)<gate*abs(u.real):
                winner=k;break
        if winner!=None and winner==last:return i,winner
        last=winner
    return None,None
def grad(g,i):
    if i==None or i<7:return None
    return abs(2*tau*1.01*400*fmean(g[i-7:i+1])/.4-1)
def analyze(n,m,data,base,method):
    preds=[first(n,m,j)*(2*fmean(map(abs,COS)) if method else 1) for j in range(8)]
    rows=[]
    for key,(z,v,g) in data.items():
        j,a,b=key;live=min(a,b)>=0
        seq=data[key][method]
        t,k=decide(seq)
        u,l=decide(base[key][method])
        early=abs(seq[8+j]-(preds[j] if b>=0 else 0))
        lag=t-j-9 if t!=None else None
        ok=live and k==a*b%5 and lag>=1
        err=grad(g,t);matched=grad(g,u)
        row=dict(phase=j,a=a,b=b,t=t,k=k,lag=lag,ok=ok,announced_error=err,matched=matched,final=grad(g,33),peak=max(map(abs,seq)),
                 first_residual=early,early_peak=max(map(abs,seq[8+j:11+j])))
        if live:
            # Counterfactual extra run. This is not the stipulated receiver.
            alone=data[j,-1,b][method]
            c,d=decide([x-y for x,y in zip(seq,alone)])
            row['subtracted']=d==a*b%5 and c>=10+j
            row['same_as_B']=(t,k)==decide(alone) and k!=None
        rows.append(row)
    active=[r for r in rows if min(r['a'],r['b'])>=0]
    silent=[r for r in rows if min(r['a'],r['b'])<0]
    good=[r for r in active if r['ok']]
    return dict(n=n,m=m,name=settings[m][0],scale=settings[m][1],method=['projection','MAD'][method],
                right=len(good),abstain=sum(r['k']==None for r in active),false=sum(r['k']!=None for r in silent),
                false_no_B=sum(r['k']!=None and r['b']<0 for r in silent),first=max(r['first_residual'] for r in rows),
                first_max=max(map(abs,preds)),pre_peak=max(r['early_peak'] for r in active),
                premixed=sum(r['k']!=None and r['lag']<=1 for r in active),
                both=sum(r['announced_error']!=None and r['announced_error']<.02 for r in good),
                matched=sum(r['matched']<.02 for r in active),matched_max=max(r['matched'] for r in active),
                last=sum(r['final']<.02 for r in active),sub=sum(r['subtracted'] for r in active),
                copied=sum(r['same_as_B'] for r in active),rows=rows)
def run():
    for line in Path('protocol.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    out=[]
    for n,ids in modes.items():
        base=records(n,0)
        for m in ids:
            data=base if m==0 else records(n,m)
            for d in (0,1):
                r=analyze(n,m,data,base,d);out.append(r)
                print(n,m,d,r['right'],r['abstain'],r['false'],r['both'],r['matched'],r['sub'],r['copied'],r['premixed'],f"{r['first']:.2g}",flush=True)
    return out
if __name__=='__main__':Path('results.json').write_text(json.dumps(run(),separators=(',',':'),allow_nan=False)+'\n')
