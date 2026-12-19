from array import array
import json,math,hashlib
from pathlib import Path
from itertools import product
from statistics import fmean
from plan import *
from detector import *
def records(n,c,p,i):
    d=array('d',Path(f'{n}_{c}_{p}_{i}.bin').read_bytes())
    assert len(d)==438*288 and all(map(math.isfinite,d))
    return {key:d[j*438:j*438+438] for j,key in enumerate(product(range(8),range(-1,5),range(-1,5)))}
def error(g,t,c):
    if t==None or t<7:return None
    return abs(2*tau*1.01*(.2*c)**2*fmean(g[t-7:t+1])/.4-1)
def summarize(rows):
    live=[r for r in rows if r['live']];blank=[r for r in rows if not r['live']]
    def gradok(e):return e!=None and e<.02
    return dict(right=sum(r['right'] for r in live),false=sum(r['k']!=None for r in blank),
             silent=sum(r['k']==None for r in live),both=sum(r['right'] and gradok(r['error']) for r in live),
             matched=sum(gradok(r['matched']) for r in live),maxmatched=max((r['matched'] for r in live if r['matched']!=None),default=None),
             early=sum(r['k']!=None and r['t']<=10+r['j'] for r in live),late=sum(r['k']!=None and r['t']>=30 for r in live),
             peakblank=max(r['peak'] for r in blank))
def analyze(n,c,p,i,base):
    controls=records(n,c,p,i)
    allrows={};obs=[]
    for key,d in controls.items():
        j,a,b=key
        tA,tB,results=transform(d)
        t0=base[key]
        obs.append((tA,tB,a,b,j))
        for method,(s,g,gate) in results.items():
            t,k=decision(s,gate);live=min(a,b)>=0
            row=dict(j=j,a=a,b=b,tA=tA,tB=tB,t=t,k=k,live=live,right=live and k==a*b%5 and t>=j+10,error=error(g,t,c),
                     matched=error(g,t0,c),peak=max(map(abs,s)))
            allrows.setdefault(method,[]).append(row)
    return dict(n=n,c=c,p=p,i=i,setting=settings[i],
        Aoff=sum(x!=(j+10 if a>=0 else None) for x,y,a,b,j in obs),
        Boff=sum(y!=(j+8+(i==11) if b>=0 else None) for x,y,a,b,j in obs),
        scores={k:summarize(v) for k,v in allrows.items()},rows=allrows['full'])
def compute(n,c,p,ids):
    base={k:decision(transform(v)[2]['raw'][0])[0] for k,v in records(n,c,p,0).items()}
    out=[]
    for i in ids:
        r=analyze(n,c,p,i,base);out.append(r)
        s=r['scores']
        def display(name):return '/'.join(str(s[name][k]) for k in ('right','false','both','matched'))
        print(n,c,p,i,r['Aoff'],r['Boff'],*(display(k) for k in ('raw','gate','open','full','patch','small')),flush=True)
    return out
if __name__=='__main__':
    for line in Path('protocol.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    out=[]
    for (n,c,p),ids in trials.items():out+=compute(n,c,p,ids)
    Path('results.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
