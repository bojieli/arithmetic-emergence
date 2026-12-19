import math,random,json
from pathlib import Path
def run(a,b,k,law='product',gain=.004):
    T=max(a,b)
    u={};prev={}
    def put(d,i,x):d[i]=d.get(i,0.)+x
    for t in range(T+1):
        if t==T-b:put(u,(a,0,0,0),1.)
        if t==T-a:
            for r,x in enumerate(k if isinstance(k,list) else [float(i==k) for i in range(5)]):
                if x:put(u,(0,b,r,0),x)
        v={i:-z for i,z in prev.items()}
        for i,z in u.items():
            if not z:continue
            x,y,r,w=i
            shift=x if law=='product' else (0 if law=='flat' else (x%2 if law=='parity' else -x))
            put(v,i,(1.72+gain*math.log(z*z))*z)
            for s in (-1,1):
                put(v,((x+s)%10,y,r,w),.04*z)
                put(v,(x,(y+s)%10,(r+s*shift)%5,w),.04*z)
                put(v,(x,y,r,(w+s)%9),.04*z)
        prev,u=u,v
    return math.fsum(u.get((a,b,r,0),0.) for r in range(5))
def contrast(a,b):
    x,y=.04**a,.04**b
    return .008*(x*math.log1p(y/x)+y*math.log1p(x/y))
rng=random.Random(2059)
rows=[]
for law,gain in [('product',.004),('flat',.004),('parity',.004),('reverse',.004),('product',0.)]:
    score=abstain=0;err=0.;tests=[]
    for a in range(5):
        for b in range(5):
            y=[run(a,b,k,law,gain) for k in range(5)]
            pick=max(range(5),key=y.__getitem__) if max(y)-min(y)>1e-12 else None
            actual={'product':a,'flat':0,'parity':a%2,'reverse':-a}[law]*b%5
            score+=pick==a*b%5;abstain+=pick is None
            assert (pick==actual if gain else pick is None)
            err=max(err,abs(max(y)-min(y)-(contrast(a,b) if gain else 0)))
            tests.append(dict(a=a,b=b,values=y,pick=pick))
    print(law,gain,score,abstain,err)
    rows.append(dict(law=law,gain=gain,correct=score,abstain=abstain,err=err,tests=tests))
noise=[]
for sd in (1e-9,1e-8,1e-7,1e-6,1e-5):
    hits=[]
    for t in rows[0]['tests']:
        hits.append(sum(max(range(5),key=lambda i:t['values'][i]+rng.gauss(0,sd))==t['pick'] for _ in range(1000)))
    print(sd,sum(hits),min(hits))
    noise.append(dict(sd=sd,hits=hits))
def baseline(d,x):
    return x*.04**d*sum(1.72+.008*math.log(x*.04**i) for i in range(d+1))
def signal(x,y):
    return .008*(x*math.log1p(y/x)+y*math.log1p(x/y))
coded=[]
for levels in [[.1,.3,.5,.7,.9],[.4]*5]:
  for a in range(5):
    for b in range(5):
        y=run(a,b,levels)
        base=baseline(b,1.)+sum(baseline(a,t) for t in levels)
        predictions=[base+signal(.04**b,t*.04**a) for t in levels]
        def decode(y):
            if max(predictions)-min(predictions)<1e-13:return None
            return min(range(5),key=lambda i:abs(predictions[i]-y))
        label=decode(y)
        assert label==(a*b%5 if levels[0]==.1 else None)
        probs=[]
        if label is not None:
            for sd in [1e-10,1e-9,1e-8,1e-7]:
                probs.append(sum(decode(y+rng.gauss(0,sd))==label for j in range(1000)))
        coded.append(dict(a=a,b=b,levels=levels,label=label,y=y,expected=predictions,hits=probs))
print([sum(x['hits'][j] for x in coded[:25]) for j in range(4)])
print(min(b-a for x in coded[:25] for a,b in zip(x['expected'],x['expected'][1:])))
Path("results.json").write_text(json.dumps(dict(coded=coded,rows=rows,noise=noise),indent=2)+"\n")
