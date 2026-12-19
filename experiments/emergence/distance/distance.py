"""Support, thresholds, and inverse transit-time controls. Python 3.9+, stdlib."""
from collections import Counter, defaultdict
from heapq import heappop, heappush
from pathlib import Path
import json

O = 0, 0, 0
D = 256
T = 18
R = 12
if not __debug__:
    raise RuntimeError("Assertions required")

def time_cost(a=1, b=1, c=0, jump=1, cap=R):
    # Dijkstra, independent group law in matrix coordinates (x,y,z)
    moves = [(1,0,0,a),(-1,0,0,a),(0,1,0,b),(0,-1,0,b)]
    if c:
        moves.extend([(0,0,jump,c),(0,0,-jump,c)])
    heap=[(0,O)]
    dist={O:0}
    while heap:
        t,p=heappop(heap)
        if t!=dist[p]:continue
        for i,j,k,delay in moves:
            q=(p[0]+i,p[1]+j,p[2]+k+p[0]*j)
            s=t+delay
            if s<=cap and s<dist.get(q,cap+1):
                dist[q]=s
                heappush(heap,(s,q))
    return dist

def run(ax,ay,az,base,record):
    # t -> D^t u_t. Independent normal form X^x Y^y Z^w, w=z-xy.
    prev={}
    now={O:1}
    arrivals=[{} for _ in range(5)]
    th=[None,2**24,2**16,2**12,2**8]
    hist=[]
    for t in range(T+1):
        scale=D**t
        for (x,y,w),v in now.items():
            if not v:continue
            p=x,y,w+x*y
            if p not in base and t>R:continue
            arrivals[0].setdefault(p,t)
            for index in range(1,len(th)):
                if abs(v)*th[index]>=scale:
                    arrivals[index].setdefault(p,t)
        if record:
            hist.append([now.get((k,0,0),0) for k in range(1,R+1)])
        if t==T:break
        nxt=defaultdict(int)
        for (x,y,w),v in now.items():
            nxt[x,y,w]+=(2*D-2*(ax+ay+az))*v
            nxt[x+1,y,w-y]+=ax*v
            nxt[x-1,y,w+y]+=ax*v
            nxt[x,y+1,w]+=ay*v
            nxt[x,y-1,w]+=ay*v
            if az:
                nxt[x,y,w+1]+=az*v
                nxt[x,y,w-1]+=az*v
        for p,v in prev.items():
            nxt[p]-=D**2*v
        prev,now=now,nxt
    # Verify unrestricted first arrivals on all measured sites through radius R.
    measured={p:t for p,t in arrivals[0].items() if t<=R}
    assert measured==time_cost(c=int(bool(az)))
    metrics=[]
    for k,det in enumerate(arrivals):
        delta=Counter(det[p]-base[p] for p in base if p in det)
        metrics.append(dict(threshold=0 if not k else '2^-'+str(th[k].bit_length()-1),
                            detected=sum(delta.values()),missed=len(base)-sum(delta.values()),
                            earlier=sum(v for i,v in delta.items() if i<0),on_time=delta[0],
                            later=sum(v for i,v in delta.items() if i>0),by_error=dict(sorted(delta.items())),
                            axis=[det.get((i,0,0)) for i in range(1,R+1)],center=[det.get((0,0,j)) for j in range(1,10)]))
    if record:
        assert all(hist[i][i-1]*4**i==D**i for i in range(1,R+1))
    return dict(measured_full_ball=len(measured),times=metrics), measured

def inverse(base):
    # Use probes in identity frame. Forward model is deterministic integer delays.
    # No measured response -> no arrival by R, treated as an extra outcome.
    probes=[(x,y,0) for x in range(-2,3) for y in range(-2,3) if x*y==0 and (x or y)]
    test=set(base)-set(probes)-{O}
    candidates=[]
    for x in (1,2,3):
        for y in (1,2,3):
            for c,jump in [(0,1),(1,1),(2,1),(3,1),(4,1),(5,1),(6,7)]:
                dist=time_cost(x,y,c,jump)
                train=sum(dist.get(p)!=base[p] for p in probes)
                if not train:
                    candidates.append(dict(X=x,Y=y,Z=c,power=jump,wrong=sum(dist.get(p)!=base[p] for p in test),
                        center1=dist.get((0,0,1)),center7=dist.get((0,0,7)),
                        wrong_ball5=sum(dist.get(p)!=t for p,t in base.items() if t<=5)))
    assert len(candidates)==7
    return dict(candidates=63,training=len(probes),holdout=len(test),matching_training=candidates)

def main():
    base=time_cost()
    out=dict(radius=R,window=T,sites=len(base))
    for name,weights in [('standard',(64,64,0)),('slow_Y',(64,16,0)),('weak_Z',(64,64,1))]:
        out[name], measured=run(*weights,base,name=='standard')
        if name=='standard':out['inverse']=inverse(measured)
    assert out['standard']['times'][0]['on_time']==len(base)==8871
    assert out['standard']['times'][-1]['axis'][7]==17
    assert out['standard']['times'][-1]['axis'][3]==4
    assert [row['wrong'] for row in out['inverse']['matching_training']]==[0,1074,6,2,0,0,44]
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
