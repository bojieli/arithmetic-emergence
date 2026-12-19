"""Exact geometry of archived binary64 stationary calibrations."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import gzip,json
from verify import load_channel,select,reference,location,raw_pair
def curve(samples,h):
    wave=load_channel(samples[0],h)
    ref,quality=reference(wave,h,samples[0]['weights'])
    assert quality['valid']
    return {k:list(map(F,v))for k,v in ref.items()}
def segments(ref):
    h,w=ref['H'],ref['W']
    for j,(x,y)in enumerate(zip(h,h[1:])):
        assert x!=y
        m=(w[j+1]-w[j])/(y-x)
        yield min(x,y),max(x,y),m,w[j]-m*x,j
def index(ref,j,x):
    return j+(x-ref['H'][j])/(ref['H'][j+1]-ref['H'][j])
def phase(ref,t):
    i=min(int(t),149)
    return ref['F'][i]+(t-i)*(ref['F'][i+1]-ref['F'][i])
def crossings(a,b):
    found=set();s2=list(segments(b))
    for l,r,m,c,i in segments(a):
        for lo,hi,n,d,j in s2:
            x,y=max(l,lo),min(r,hi)
            if x>y:continue
            if m==n:
                assert c!=d or x==y,'nonisolated intersection'
                if c!=d:continue
                z=x
            else:z=(d-c)/(m-n)
            if x<=z<=y:found.add((index(a,i,z),index(b,j,z),z,m*z+c))
    out=[]
    for t,u,H,W in sorted(found):
        row=dict(t=float(t/10),u=float(u/10),H=float(H),W=float(W))
        if max(t,u)<=51:
            delta=phase(a,t+99)-phase(a,t)-phase(b,u+99)+phase(b,u)
            row['later']=float(delta)
        out.append(row)
    return out
def gap(refs,waves,h):
    idx,p=select(waves,h);u=waves[idx]
    e=location(h,u)
    if not e:return dict(error='location')
    raw=raw_pair(u[294],e['x'],h)
    if not raw:return dict(error='pilot')
    x,y=map(F,raw[:2])
    candidates=sorted(set((m*x+c,k,index(r,j,x))for k,r in refs.items()for l,b,m,c,j in segments(r)if l<=x<=b))
    if not candidates:return dict(error='no candidates')
    ranked=sorted((abs(f-y),k,t,i)for i,(f,k,t)in enumerate(candidates))
    if len(ranked)>1 and ranked[0][0]==ranked[1][0]:return dict(error='tie')
    _,key,_,i=ranked[0]
    output=dict(best=key,count=len(candidates),H=float(x),W=float(y),epsilon_tie=(len(ranked)>1 and ranked[1][0]-ranked[0][0]<=F(1,10**10)))
    for same,metric in ((False,'branch_boundary'),(True,'profile_boundary')):
        margins=[]
        for step in (-1,1):
            j=i+step
            while 0<=j<len(candidates):
                if same and candidates[j][1]==key:
                    j+=step;continue
                margins.append(abs((candidates[j][0]+candidates[j-step][0])/2-y))
                break
        output[metric]=float(min(margins))if margins else None
    return output
def process(raw):
    h=raw['h'];refs={k:curve(v,h)for k,v in raw['stationary'].items()}
    intersections={a+b:crossings(refs[a],refs[b]) for a,b in combinations(refs,2)}
    pilots={k:gap(refs,[load_channel(q,h)for q in v['origin']],h)for k,v in raw['records'].items()}
    for k,rows in intersections.items():print(k,len(rows),sum('later'in row for row in rows))
    return dict(intersections=intersections,pilots=pilots)
if __name__=='__main__':
    raw=json.loads(gzip.decompress(Path('samples.gz').read_bytes()))
    result=process(raw)
    Path('ambiguity.json').write_text(json.dumps(result,allow_nan=False,indent=1)+'\n')
