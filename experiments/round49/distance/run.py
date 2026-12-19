"""Preregistered, CPU-only. C++17 and Python standard library."""
from pathlib import Path
import random,json,hashlib,subprocess,tempfile
from collections import deque,defaultdict
from math import sqrt,cos,tau
from itertools import product
root=Path(__file__).resolve().parent

def split():
    sites=[(x,y,w) for x in range(10) for y in range(x+1) for w in range(10) if 1<=x+y+w<=18]
    groups=[tuple(sorted(p)) for p in sites]
    rng=random.Random(4901)
    held={key for key in sorted(set(groups)) for a,b,c in [key]
          if (a==0 and b in (0,c) and c%2==1) or rng.random()<1/3}
    return sites,groups,held

def reference():
    start=(0,0,0,0)
    d={start:0};c={start:1}
    q=deque([start])
    while q:
        s=q.popleft()
        x,y,w,z=s
        for h in (-1,1):
            for u in [((x+h)%20,y,w,z),(x,(y+h)%20,w,(z+h*x)%5),(x,y,(w+h)%20,z)]:
                if u not in d:
                    d[u]=d[s]+1
                    c[u]=0
                    q.append(u)
                if d[u]==d[s]+1:c[u]+=c[s]
    return d,c

def direction(x,y,w):
    if y==0 and w==0:return 'X'
    if x==0:return 'W'
    if x==y and w==0:return 'XY'
    if x==w and y==0:return 'XW'
    return 'other'

def fronts(sites,lines,d,c):
    errors=[0.]*6
    dark=[]
    profiles=[[1]*5,[1,0,0,0,0],[2,1,1,1,1],[cos(tau*j/5) for j in range(5)],
              [1]*5,[0,0,1,0,0]]
    for _ in range(6*len(sites)):
        j,k,measured=map(float,next(lines).split())
        p=sites[int(j)]
        k=int(k)
        h=sum(p)
        a=[c[p+(i,)] if d[p+(i,)]==h else 0 for i in range(5)]
        assert any(a)
        if k==3 and len(set(a))==1:
            dark.append(p)
            assert measured<sum(a)*.04**h*1e-12
            continue
        f=profiles[k]
        expected=sqrt(sum(sum(f[(i-j)%5]*a[j] for j in range(5))**2 for i in range(5))/sum(v*v for v in f))
        expected*=.04**h*(.7 if k==5 else 1.)
        errors[k]=max(errors[k],abs(measured/expected-1))
    assert max(errors)<1e-10
    return dict(max_error=errors,harmonic_dark=dark,other_dark=0)

def stats(blocks):
    count=sum(len(b) for b in blocks.values())
    hits=[sum(e<=1 for e in b) for b in blocks.values()]
    vals=[e for b in blocks.values() for e in b]
    return dict(n=count,exact=vals.count(0),within=sum(hits)/count,
                missed=vals.count(18),mae=sum(vals)/count)
def interval(blocks):
    rng=random.Random(4902)
    pairs=[(len(b),sum(e<=1 for e in b)) for key,b in sorted(blocks.items())]
    v=[]
    for _ in range(1000):
        den=num=0
        for n,h in rng.choices(pairs,k=len(pairs)):
            den+=n;num+=h
        v.append(num/den)
    return [sorted(v)[24],sorted(v)[974]]

def main():
    checksum=hashlib.sha256((root/'preregister.md').read_bytes()).hexdigest()
    assert checksum==(root/'preregister.sha256').read_text().split()[0]
    sites,groups,held=split()
    d,c=reference()
    text=''.join(f'{x} {y} {w} {int(g in held)}\n' for (x,y,w),g in zip(sites,groups))
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'probe'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'probe.cpp'),'-o',str(exe)],check=True)
        lines=iter(subprocess.check_output([exe],input=text,text=True).splitlines())
    front=fronts(sites,lines,d,c)
    test=[p for p,g in zip(sites,groups) if g in held]
    blocks=defaultdict(lambda:defaultdict(list))
    expanded_blocks=defaultdict(lambda:defaultdict(list))
    for raw in lines:
        sd,j,k,near,timing,expanded=map(float,raw.split())
        j=int(j);k=int(k)
        p=sites[j];g=groups[j]
        assert g in held
        if sd==.001:
            for key in (str(k),('new' if k>=2 else 'matched')):
                expanded_blocks[key][g].append(abs(expanded-sum(p)) if expanded>=0 else 18)
        for method,value in [('wave',near),('timing',timing)]:
            for target,truth in [('visible',sum(p)),('hidden0',d[p+(0,)]),('euclidean',sqrt(sum(x*x for x in p)))]:
                err=abs(value-truth) if value>=0 else 18
                # Avoid equating true 18-unit errors with misses.
                assert value<0 or err<18
                blocks[(sd,method,target,str(k))][g].append(err)
                if k>=2:
                    blocks[(sd,method,target,'all')][g].append(err)
                    if target=='visible':
                        blocks[(sd,method,target,direction(*p))][g].append(err)
    rows=[]
    for (sd,method,target,group),rec in sorted(blocks.items()):
        row=dict(sd=sd,method=method,target=target,group=group,**stats(rec))
        if sd==.001 and target=='visible':row['interval']=interval(rec)
        rows.append(row)
    primary={r['group']:r['within'] for r in rows if r['method']=='wave' and r['target']=='visible' and r['sd']==.001}
    passed=all(primary[k]>=.9 for k in ['2','3','4','5']) and all(primary[k]>=.8 for k in ['X','W','XY','XW','other'])
    output=dict(checksum=checksum,train=len(sites)-len(test),test=len(test),test_groups=len(held),
                heldout=sorted(held),fronts=front,sign_control=True,
                dark_in_test=sum(p in test for p in front['harmonic_dark']),
                unequal_hidden=sum(sum(p)!=d[p+(0,)] for p in test),
                unequal_euclidean=sum(sum(p)**2!=sum(x*x for x in p) for p in test),
                one_x_hidden=[d[(1,0,0,z)] for z in range(5)],passed=passed,rows=rows)
    output['posthoc']={k:stats(b) for k,b in expanded_blocks.items()}
    (root/'results.json').write_text(json.dumps(output,indent=2)+'\n')
if __name__=='__main__':main()
