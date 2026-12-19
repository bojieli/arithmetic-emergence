from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run,check_output
from collections import deque
from math import tau,cos
from cmath import exp,phase
import json
here=Path(__file__).resolve().parent

def graph(p,long):
    root=(0,0,0)
    queue=deque([root]);dist={root:0};parent={}
    while queue:
        v=queue.popleft(); x,y,z=v
        for d in (-1,1):
            near=[((x+d)%p,y,z),(x,(y+d)%(p*p),(z+x*d)%p)]
            if long:near.append((x,(y+d*p)%(p*p),z))
            for w in near:
                if w in dist:continue
                dist[w]=dist[v]+1;parent[w]=v;queue.append(w)
    assert len(dist)==p**4
    return dist,parent

def assess(p,exe):
    vertices=[(x,l*p,z) for z in range(p) for x in range(p) for l in range(p)]
    n=len(vertices);freq=[exp(-1j*tau*l/p)/p for l in range(p)]
    weights=[freq[y//p]*cos(tau*z/p) for x,y,z in vertices]
    distances={}
    for long in (False,True):
        dist,parent=graph(p,long)
        levels=[max(dist[v] for v in vertices if v[2]==z) for z in range(p)]
        wdist=max(min(abs(k)+abs(j-p*k) for k in range(-30,31)) if long else j for j in range(26))
        distances['long' if long else 'short']=dict(z_at_origin=[dist[0,0,z] for z in range(p)],
               z_depths=levels,full=max(levels),pair=max(levels[0:2]),w25=wdist,
               slab_full=max(levels)+wdist,slab_pair=max(levels[:2])+wdist)
    R=max(levels)
    chain=set()
    for v in vertices:
        while v in parent and v not in chain:
            chain.add(v);v=parent[v]
    order=sorted(chain,key=lambda v:(-dist[v],v))
    # Each child transmits once at a slot determined only by its depth.
    def relay(snapshot):
        payload={v:w*u for v,w,u in zip(vertices,weights,snapshot)}
        for v in order:
            q=parent[v];payload[q]=payload.get(q,0)+payload.get(v,0)
        return payload[0,0,0]
    def decode(z):
        return None if abs(z)<=1e-12 else round(phase(z*z)*p/tau)*((p+1)//2)%p
    def sample_plan(kind):
        samples=[]
        for i,v in enumerate(vertices):
            x,y,z=v; w=weights[i]
            delay=R
            if kind=='latest':delay=dist[v]
            if kind=='layer':delay=levels[z]
            if kind=='plane':delay=max(dist[h,y,j] for h in range(p) for j in range(p))
            if kind=='pair':
                if z>1:continue
                w=freq[y//p]*(1-2*z)
                delay=max(levels[:2])
            if kind=='one':
                if z:continue
                w=freq[y//p]
                delay=levels[0]
            if kind=='partial':
                if dist[v]>R-1:continue
                delay=R-1
            samples.append((i-delay*n,w))
        return samples
    plans={k:sample_plan(k) for k in ('full','latest','plane','layer','pair','one','partial')}
    field=memoryview(check_output([exe,str(p)])).cast('d')
    assert len(field)==(p*p+2*p)*n*41
    times=[20+R,40,60]
    assert len(set(times))==3 and min(times)>=20+R
    stats=[];err=0;collision=0
    for T in times:
        aggregates={k:dict(hits=0,nonzero=0,abstain=0,A_false=0,B_false=0,smallest=1e100,error=0.) for k in plans}
        refs={}
        for case in range(p*p+2*p):
            a,b=divmod(case,p)
            start=(case*41+T-20)*n
            if a<p:
                other=((a*p+(-b)%p)*41+T-20)*n
                collision=max(collision,max(abs(field[start+z*p*p]-field[other+z*p*p]) for z in range(p)))
            for kind,plan in plans.items():
                z=sum(field[start+i]*w for i,w in plan)
                label=decode(z)
                r=aggregates[kind]
                if a>=p:
                    r['A_false' if a==p else 'B_false']+=label is not None
                    continue
                if b==0:refs[kind]=z.real
                r['error']=max(r['error'],abs(z-refs[kind]*exp(1j*tau*a*b/p)))
                r['smallest']=min(r['smallest'],abs(z))
                r['hits']+=label==a*b%p
                r['nonzero']+=label==a*b%p!=0
                r['abstain']+=label is None
                if kind=='full':
                    pos=start-R*n
                    err=max(err,abs(z-relay(field[pos:pos+n])))
        stats.append(dict(arrival=T,plans=aggregates))
        print(p,T,[(k,row['hits'],row['A_false'],row['B_false']) for k,row in aggregates.items()])
    assert err<1e-11 and collision<1e-11
    for t in stats:
        for key in ('full','pair','layer','one'):
            assert t['plans'][key]['error']<1e-10
    print(distances,err,collision)
    # Negative control. Access to write increments exposes both labels before mixing.
    A=[.01*cos(tau*(a/p+1/(p*p))) for a in range(p)]
    B=[(.01*cos(tau*b/p),.01*cos(tau*(1-b)/p)) for b in range(p)]
    leak_count=0
    for a in range(p):
        for b in range(p):
            guessA=min(range(p),key=lambda i:abs(A[i]-A[a]))
            guessB=min(range(p),key=lambda j:sum((u-v)**2 for u,v in zip(B[j],B[b])))
            leak_count+=guessA*guessB%p==a*b%p
    assert leak_count==p*p
    leak=dict(hits=leak_count, A_gap=min(abs(i-j) for i in A for j in A if i!=j),
              B_gap=min(max(abs(u-v) for u,v in zip(i,j)) for i in B for j in B if i!=j))
    return dict(p=p,write_leak=leak,depths=distances,edges=len(chain),tree_error=err,collision_error=collision,tests=stats)

if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'emit')
        run(['c++','-O3','-std=c++17',str(here/'emit.cpp'),'-o',exe],check=True)
        data=[assess(p,exe) for p in (3,5,7,9,11)]
    (here/'results.json').write_text(json.dumps(data,indent=2)+'\n')
