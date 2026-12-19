"""Separate observation and simulation. Endpoints are opaque random tokens."""
import random,json,itertools
from pathlib import Path
def simulator(p,mode,seed):
    rng=random.Random(seed);ids={}
    def observe(word):
        x=y=z=0
        for op in word:
            if abs(op)==1:x+=op
            else:
                k=dict(linear=x,flat=0,parity=x%2,defect=x+int(x==9))[mode]
                y+=op//2;z=(z+k*(op//2))%p
        key=x,y,z
        if key not in ids:ids[key]=rng.getrandbits(128)
        return ids[key]
    return observe
def learn(ask):
    alphabet=(1,-1,2,-2)
    starts=[(),(1,),(2,),(-1,),(-2,)]
    empty=ask(())
    for n in range(1,5):
        for w in itertools.product(alphabet,repeat=n):
            if any(a==-b for a,b in zip(w,w[1:])) or ask(w)==empty:continue
            if not all(ask(s+w+(a,))==ask(s+(a,)+w) for s in starts for a in alphabet):continue
            period=next((k for k in range(1,21) if ask(w*k)==empty),None)
            if not period:continue
            def identify(a,b):
                return next((k for k in range(period) if all(ask(s+(a,b))==ask(s+(b,a)+w*k) for s in starts)),None)
            swaps={(a,b):identify(a,b) for a in (2,-2) for b in (1,-1)}
            if None not in swaps.values():return w,period,swaps
    return None
def predict(rule,word):
    w,p,swaps=rule
    u=list(word);k=0
    while True:
        for j,(a,b) in enumerate(zip(u,u[1:])):
            if a==-b:del u[j:j+2];break
            if (a,b) in swaps:
                k=(k+swaps[a,b])%p;u[j:j+2]=[b,a];break
        else:return tuple(u),k
def rect(a,b):
    x=(1 if a>0 else -1,)*abs(a);y=(2 if b>0 else -2,)*abs(b)
    return x+y+tuple(-v for v in x+y)
rows=[];baseline={}
for mode in ('linear','flat','parity','defect'):
 for p in (7,12,17):
    ask=simulator(p,mode,100+p)
    training={}
    def obs(w):
        if w not in training:training[w]=ask(w)
        return training[w]
    rule=learn(obs)
    if mode=="linear":baseline[p]=training
    if mode=="defect":assert training==baseline[p]
    row=dict(mode=mode,p=p,queries=len(training),accepted=bool(rule))
    if rule:
        w,period,swaps=rule
        assert period==p
        row.update(word=w,period=period,swaps=list(swaps.values()))
        rng=random.Random(998)
        for label,words in [('rect',[rect(a,b) for a in range(-15,16) for b in range(-15,16) if abs(a)>=5 and abs(b)>=5]),('random',[tuple(rng.choices((1,-1,2,-2),k=96)) for i in range(1000)])]:
            good=0
            for u in words:
                assert u not in training
                base,k=predict(rule,u)
                good+=ask(u)==ask(base+w*k)
            row[label]=[good,len(words)]
    print(row);rows.append(row)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
