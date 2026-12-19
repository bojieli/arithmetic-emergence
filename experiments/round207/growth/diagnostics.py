from math import sin,cos,pi,tau,exp,log2,fsum
import json,sys
from array import array
sys.path.insert(0,'../../round117/species')
from eig import solve,put
def read(name):return json.load(open(name+'.json'))
keys,pred,weighted=map(read,('key','predictions','weighted'))
def assess(k,p,delta,shift):
    votes=[round(b) if round(b)>0 and max(abs(b-round(b)),abs(h-round(b)))<=delta else None for b,h in zip(p['ball'],p['heat'][shift:])]
    yes={a for a,b in zip(votes,votes[1:]) if a is not None and a==b}
    return next(iter(yes)) if len(yes)==1 else None
print('tolerance shift correct wrong abstain')
for shift in (0,1):
    for delta in (.15,.25,.35):
        vals=[(k,assess(k,p,delta,shift)) for k,p in zip(keys,pred)]
        bad=[(k['L'],k['m'],k['d'],k['wrap'],d) for k,d in vals if d and d!=k['d']]
        print(delta,shift,sum(d==k['d'] for k,d in vals),len(bad),sum(d is None for k,d in vals),bad)
k0=.20890894205034952;k=k0/64;w=1+k0-k
# Fast cell X,Y and counter each periodic with period 5.
lams=[]
for r in range(5):
    for j in range(5):
        a=array('d',[0.])*50
        for x in range(5):
            put(a,5,x,x,4-2*cos(tau*(j+r*x)/5))
            for s in (-1,1):put(a,5,x,(x+s)%5,-1.)
        lams.extend(solve(a,5)[0])
def line(n,t,q=0):
    return fsum(exp(-4*t*sin(pi*(j+q)/n)**2) for j in range(n))/n
def factors(L,d,wrap,t):
    N=L//5
    fast=fsum(exp(-k*t*l) for l in lams)/125*line(5,k*t)**(d-2)
    line0,line1=line(N,w*t),line(N,w*t,.5)
    xy=fsum(exp(-4*w*t*sin(pi*j/(2*N))**2)*(line1 if wrap and j%2 else line0 if d>2 else 1) for j in range(2*N))/(2*N)
    coarse=xy*line0**(1+(d==4))
    return fast,coarse
def slopes(row):return [log2(a/b) for a,b in zip(row,row[1:])]
result=[]
for key,s in zip(keys,weighted):
    if not s:continue
    L,d,g=key['L'],key['d'],key['wrap']
    fast,coarse=zip(*(factors(L,d,g,t) for t in [1,4,16,64,256]))
    estimate=[a*b for a,b in zip(fast,coarse)]
    result.append(dict(L=L,d=d,wrap=g,fast=slopes(fast),coarse=slopes(coarse),observed=slopes(s),relative=[p/q-1 for p,q in zip(estimate,s)],error=[p-q for p,q in zip(slopes(estimate),slopes(s))]))
with open('factors.json','w') as f:json.dump(result,f,indent=1)
for attr,n in [('relative',5),('error',4)]:
    print(attr,'max absolute by scale',*(max(abs(r[attr][j]) for r in result) for j in range(n)))
for r in result:
    if r['L']==320 and r['d']==3 and r['wrap']==0:print(r)
