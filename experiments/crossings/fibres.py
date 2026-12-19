"""Numerical check using unit quaternions. No imported geometry package."""
import itertools as it, math, json
from pathlib import Path
def mul(q,p):
    a,b,c,d=q; e,f,g,h=p
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def conj(q):return (q[0],-q[1],-q[2],-q[3])
def key(q):return tuple(round(x,9) for x in q)
def unit(x):
    n=math.hypot(*x)
    return tuple(t/n for t in x)
def orbit(x):
    u=(0,)+unit(x)
    return {key(mul(mul(q,u),conj(q))) for q in G}
phi=(1+math.sqrt(5))/2
G=[tuple(s*(i==j) for j in range(4)) for i in range(4) for s in (-1,1)]
G.extend(it.product([-.5,.5],repeat=4))
for p in it.permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
    for a,b,c in it.product([-.5,.5],repeat=3):
        w=(0,a,b*phi,c/phi)
        G.append(tuple(w[i] for i in p))
keys=set(map(key,G))
assert len(keys)==len(G)==120
assert all(key(mul(x,y)) in keys for x in G for y in G)
singular={}
for q in G:
    if math.hypot(*q[1:])<1e-9:continue
    o=orbit(q[1:])
    assert len(o) in [12,20,30]
    assert singular.setdefault(len(o),o)==o
assert len(singular)==3
generic=[orbit((1,i,i**2+3)) for i in range(2,14)]
assert all(len(o)==60 for o in generic)
assert len(set.union(*generic,*singular.values()))==60*12+62
# Full lifts consist of Hopf fibers of linking +1. Compute their signs
# independently by the oriented real 4-frame of the two complex lines.
def hopf_frame(pt):
    # q i q^-1 = pt, so q is proportional to 1 - pt i
    i=(0,1,0,0)
    q=unit(tuple(a-b for a,b in zip((1,0,0,0),mul(pt,i)))) if pt[1]>-1+1e-12 else (0,0,1,0)
    assert math.dist(mul(mul(q,i),conj(q)),pt)<1e-6
    return q,mul(q,i)
def det(rows):
    a=[list(x) for x in rows];result=1
    for j in range(4):
        k=max(range(j,4),key=lambda k:abs(a[k][j]))
        if k!=j:a[j],a[k]=a[k],a[j];result=-result
        result*=a[j][j]
        for k in range(j+1,4):
            r=a[k][j]/a[j][j]
            for h in range(j,4):a[k][h]-=r*a[j][h]
    return result
def lk(first,second):
    signs=[]
    for f,g in it.product(map(hopf_frame,first),map(hopf_frame,second)):
        v=det(f+g)
        assert abs(v)>1e-11
        signs.append(1 if v>0 else -1)
    assert len(set(signs))==1 and sum(signs)%len(G)==0
    return abs(sum(signs))//len(G)
pairs={'regular':generic[0],'regular2':generic[1],'order2':singular[30],
       'order3':singular[20],'order5':singular[12]}
values={a+' '+b:lk(pairs[a],pairs[b]) for a,b in it.combinations(pairs,2)}
assert list(values.values())==[30,15,10,6,15,10,6,5,3,2]
# Bundle sums via pairwise linking
matrix=[[lk(x,y) for y in generic[6:]] for x in generic[:6]]
assert all(sum(sum(row[:b]) for row in matrix[:a])==30*a*b for a,b in it.product(range(7),repeat=2))
out=dict(lifts={k:len(v) for k,v in pairs.items()},linking_magnitudes=values,regular_pairs=matrix,bundle_tests=49)
Path(__file__).with_name('fibres.json').write_text(json.dumps(out,indent=2)+'\n')
print(values)
