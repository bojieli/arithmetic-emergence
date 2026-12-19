import math,json
from pathlib import Path
obs=json.loads(Path('../../round11/observer/results.json').read_text())
def bfs(p):
    shell={(0,0,0,0)};seen=set(shell)
    out=[1]
    for d in range(16):
        q=set()
        for x,y,w,z in shell:
            q.update(((x+1,y,w,z),(x-1,y,w,z),(x,y+1,w,(z+x)%p),(x,y-1,w,(z-x)%p),(x,y,w+1,z),(x,y,w-1,z)))
        shell=q-seen;seen.update(shell);out.append(len(seen))
    return out
def predict(p):
    a={(0,0):(0,0)}
    v=[]
    for r in range(17):
        v.append(0)
        v[-1]=sum(min(p,hi-lo+1) for lo,hi in a.values())
        b=dict(a)
        for (x,y),(l,h) in a.items():
            for i,j,z in [(x+1,y,0),(x-1,y,0),(x,y+1,x),(x,y-1,-x)]:
                l0,h0=b.get((i,j),(l+z,h+z));b[i,j]=(min(l0,l+z),max(h0,h+z))
        a=b
    return [v[i]+2*sum(v[:i]) for i in range(len(v))]
def dim(row):return math.log2(row[16]/row[8])
truth=[bfs(p) for p in range(10,17)]
pred=[predict(p) for p in range(10,17)]
assert truth==pred
D=list(map(dim,truth))
print(D)
def scores(cm):
 n=sum(map(sum,cm))
 return dict(mae=sum(abs(D[i]-D[j])*f for i,row in enumerate(cm) for j,f in enumerate(row))/n,exact=sum(row[i] for i,row in enumerate(cm))/n)
rows=[dict(T=x['time'],sigma=x['sigma'],**scores(x['confusion'])) for x in obs['classification']]
baseline=sum(abs(x-sorted(D)[3]) for x in D)/7
print(baseline,[x for x in rows if x['sigma']==.01])
Path('results.json').write_text(json.dumps(dict(volume=truth,dimensions=D,constant_mae=baseline,performance=rows),indent=2)+'\n')
