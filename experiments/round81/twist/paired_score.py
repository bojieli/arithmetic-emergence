from metrics import *
from paired_launch import amp
import json,hashlib
def table(q,i):
    keys=list(itertools.product(((-1,0,1,2) if i==0 else (-1,1,2)),repeat=2))
    data=read(f'p{q}_{i}.bin',len(keys)*256*61*2)
    return {k:data[j*256*61*2+1:(j+1)*256*61*2:2] for j,k in enumerate(keys)}
def expand(T):
    def index(a):return a if a<0 else min(a,5-a)
    return {(a,b):T[index(a),index(b)] for a,b in allpairs}
def late(T,start=216,end=256):
    return {k:ratios(A,start,end) for k,A in T.items()}
def reduced(T):
    keys=list(itertools.product((1,2),repeat=2))
    return dict(B=sum((T[-1,b] for b in (1,2)),[]),J=sum((joint(T,*k) for k in keys),[]),
                active=sum((T[k] for k in keys),[]),even=contrast(T))
def compare_to_primary(T):
    D=json.loads(Path('results.json').read_text())
    ref={g['q']:{(t['a'],t['b']):t['ratios'] for t in g['trials']} for g in D['groups']}
    return {q:summarize(profiles(T[q],ref[q])) for q in T}
def pooled_paired(D,start,end):
    T={q:expand(late(D[q],start,end)) for q in D}
    return compare(T)
def scales(F):
    rows=[]
    for q in (0,2):
        base=None
        for i,(A,B) in enumerate(amp):
            t=reduced(profiles(F[i][q],F[i][1]))
            if i==0:base=t
            observed={}
            for name in t:
                v=t[name];x=base[name]
                scale=B*B*(A if name in ('J','even') else 1)
                observed[name]=dict(rms=rms(v),relative=rms(v)/rms(x),prediction=scale,
                                    residual=rms(vector((1,v),(-scale,x)))/rms(x),
                                    LS=math.fsum(a*b for a,b in zip(v,x))/math.fsum(a*a for a in x))
            rows.append(dict(q=q,i=i,A=A,B=B,stats=observed))
    return rows
def main():
    for row in Path('secondary.sha256').read_text().splitlines():
        sha,f=row.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    D={q:table(q,0) for q in (0,1,2,4)}
    F={0:{q:late(D[q]) for q in D}}
    for i in range(1,len(amp)):F[i]={q:late(table(q,i)) for q in (0,1,2)}
    T={q:expand(g) for q,g in F[0].items()}
    windows={name:pooled_paired(D,start,end) for name,start,end in (
        ('full',216,256),('start',216,232),('end',240,256),('read',21,22))}
    out=dict(windows=windows,primary_delta=compare_to_primary(T),scales=scales(F),
             profiles={q:{str(k):r for k,r in g.items()} for q,g in F[0].items()})
    Path('paired.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
    for name,row in windows.items():
        print(name,[[row[q]['metrics'][m]['rms'] for m in ('active','B','joint','even_contrast')] for q in ('0','2')])
    for r in out['scales']:
        print(r['q'],r['A'],r['B'],*[round(r['stats'][m]['LS'],5) for m in ('B','J','even')])
if __name__=='__main__':main()
