"""Two streams, asynchronous nearest-neighbour dynamics. Python 3.10+."""
import random, json, itertools, pathlib
from collections import Counter
from functools import lru_cache
if not __debug__: raise RuntimeError("Enable assertions")
# A,a head right. B,b head left. Lowercase denotes a trailing delimiter.
def rules(s):
    if s[0] in 'Bb':
        yield 0,'.'+s[1:],'+' if s[0]=='B' else 'L'
    if s[-1] in 'Aa':
        yield len(s),s[:-1]+'.','+' if s[-1]=='A' else 'R'
    for i,(x,y) in enumerate(zip(s,s[1:])):
        if (x in 'Aa' and y in 'Bb.') or (x=='.' and y in 'Bb'):
            yield i+1,s[:i]+y+x+s[i+2:],'X' if x+y=='AB' else ''

def run(s,rng,mode='random',trace=False):
    flags=set(); events=[]; records=[]; clock=0
    # Neither operand, expected output nor stopping time is supplied.
    while flags!={'L','R'}:
        enabled=list(rules(s))
        if mode=='parallel':
            # Only A.B conflicts: give the left contender priority.
            chosen=[]
            for move in sorted(enabled):
                if not chosen or move[0]>chosen[-1][0]+1:chosen.append(move)
        elif mode=='left': chosen=enabled[:1]
        elif mode=='right': chosen=enabled[-1:]
        else: chosen=[rng.choice(enabled)]
        assert chosen
        t=list(s); occupied=set(); emitted=[]
        for port,new,signal in chosen:
            for j in (port-1,port):
                if 0<=j<len(s) and s[j]!=new[j]:
                    assert j not in occupied
                    occupied.add(j); t[j]=new[j]
            if signal:
                emitted.append([port,signal])
                if signal in ('L','R'):flags.add(signal)
                else:events.append((clock,port,signal))
        s=''.join(t);clock+=1
        if trace:records.append([s,emitted])
    assert not list(rules(s)) and set(s)=={'.'}
    return events,clock,records

def prepare(word):return 'a'+word+'b'
def measure(events):
    h=Counter(e for _,_,e in events)
    return h['+'],h['X']
def inv(w):return sum(w[i]=='A' and w[j]=='B' for i in range(len(w)) for j in range(i+1,len(w)))
# Exhaustively compute terminal readouts along ALL interleavings.
@lru_cache(None)
def terminal(s):
    children=list(rules(s))
    if not children:
        assert set(s)=={'.'}
        return {(0,0,0,0):1}
    ans=Counter()
    for _,v,e in children:
        for totals,n in terminal(v).items():
            ans[tuple(x+(e==k) for x,k in zip(totals,'+XLR'))]+=n
    return dict(ans)

def device(x,y,rng):
    """Unary pulse ports. No length conversion, arithmetic or expected output."""
    s=prepare(x.replace('|','A')+y.replace('|','B'))
    output={'+':[], 'X':[]}
    flags=set()
    while flags!={'L','R'}:
        _,s,e=rng.choice(list(rules(s)))
        if e in output:output[e].append('|')
        elif e:flags.add(e)
    return ''.join(output['+']),''.join(output['X'])

def cascade():
    rng=random.Random(102)
    def add(x,y):return device(x,y,rng)[0]
    def mul(x,y):return device(x,y,rng)[1]
    triples=0
    for a,b,c in itertools.product(range(5),repeat=3):
        x,y,z='|'*a,'|'*b,'|'*c
        d=mul(x,add(y,z))
        assert d==add(mul(x,y),mul(x,z))=='|'*(a*(b+c))
        assert mul(mul(x,y),z)==mul(x,mul(y,z))=='|'*(a*b*c)
        assert add(add(x,y),z)==add(x,add(y,z))=='|'*(a+b+c)
        triples+=1
    return triples

def main():
    rng=random.Random(9127)
    paths=cases=0
    for a,b in itertools.product(range(6),repeat=2):
        d=terminal(prepare('A'*a+'B'*b))
        assert set(d)=={(a+b,a*b,1,1)}
        paths+=sum(d.values());cases+=1
    out={'exhaustive':dict(inputs=cases,states=terminal.cache_info().currsize,paths=paths)}
    modes=['parallel','random','left','right']
    checked=0
    for a,b in itertools.product(range(17),repeat=2):
        for mode in modes:
            ev,_,_=run(prepare('A'*a+'B'*b),rng,mode)
            assert measure(ev)==(a+b,a*b)
            checked+=1
    out['checks']=checked
    h=Counter()
    for where in itertools.combinations(range(10),5):
        w=''.join('A' if i in where else 'B' for i in range(10))
        ev,_,_=run(prepare(w),rng)
        assert measure(ev)==(10,inv(w))
        h[measure(ev)[1]]+=1
    out['shuffled_5_5']=dict(sorted(h.items()))
    out['capacity']=[]
    for size in [1,2,4,8,16,32]:
        ev,t,_=run(prepare('A'*size+'B'*size),rng,'parallel')
        assert measure(ev)==(2*size,size*size)
        memory=Counter(port for _,port,e in ev if e=='X')
        bus=Counter(tick for tick,_,e in ev if e=='X')
        out['capacity'].append(dict(size=size,rounds=t,full=sum(memory.values()),
            cap1=len(memory),cap4=sum(min(v,4) for v in memory.values()),
            single_bus=len(bus),max_local=max(memory.values()),peak=max(bus.values())))
    # Random input delays via vacant sites, and random interleavings
    for _ in range(300):
        a,b=rng.randrange(21),rng.randrange(21)
        w=''.join('.'*rng.randrange(4)+c for c in 'A'*a+'B'*b)
        ev,_,_=run(prepare(w),rng)
        assert measure(ev)==(a+b,a*b)
        ev,_,_=run(prepare(w),rng,'parallel')
        assert measure(ev)==(a+b,a*b)
    out['vacancy_trials']=300
    out['cascade_triples']=cascade()
    # Prefix vs actual stopping test.
    ev,t,frames=run(prepare('AAABBBB'),rng,'parallel',True)
    out['trace_3_4']=frames
    path=pathlib.Path(__file__).with_name('data.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(out['exhaustive'],out['capacity'],h[25])
if __name__=='__main__':main()
