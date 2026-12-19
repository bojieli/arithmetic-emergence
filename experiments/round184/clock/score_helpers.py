from predict import *
from bisect import bisect_left
def raw(name,wave):
    if wave in [.05,.1,.15,.2]:
        rows=[]
        focal=name=='focal'
        for z in Path('R149.tsv' if focal else 'R148.tsv').read_text().splitlines():
            v=list(map(float,z.split()))
            if focal:
                if v.pop(0):continue
            i,n,x,q,j,p,h,c=v
            if int(i)==round(20*wave)-int(focal) and n<=300:rows.append((x,p,p))
    else:rows=[tuple(map(float,z.split()[1:4]))for z in Path(name+str(wave)+'.dat').read_text().splitlines()[:301]]
    x,a,b=zip(*rows)
    return list(x),unwrap(a),unwrap(b)
def age(p,ref):
    j=max(1,bisect_left(ref,p))
    if j==len(ref) or p<0:return None
    return .1*(j-1+(p-ref[j-1])/(ref[j]-ref[j-1]))
def tau(x):
    v=[10*(a-b)/math.sqrt(c2)for a,b in zip(x,x[1:])]
    return .1*sum(math.sqrt(1-b*b)for b in v)if max(map(abs,v))<1 else None
def diff(u,v):return max(abs(a-b)for a,b in zip(u,v))
