import json,math,itertools
from pathlib import Path
P=5
sites=list(itertools.product(range(10),range(10),range(9),range(P)))
def index(x,y,w,z):return ((x%10*10+y%10)*9+w%9)*P+z%P
def bonds(k):
    return [[index(x+d,y,w,z) for d in [-1,1]]+[index(x,y+d,w,z+d*k*x) for d in [-1,1]]+[index(x,y,w+d,z) for d in [-1,1]] for x,y,w,z in sites]
def trial(G,mode,e,background,steps=3):
    v=[background]*len(G);u=v.copy()
    for j in range(P):u[j]+=e*math.cos(2*math.pi*j*mode/P)
    for _ in range(steps):
        u,v=[1.72*x-v[i]+.04*sum(u[j] for j in G[i])+(.004*x*math.log(x*x) if x else 0) for i,x in enumerate(u)],u
    return math.fsum(u[index(1,1,0,r)] for r in range(P))/P
G=[bonds(k) for k in range(5)]
U=1.;v=U
for _ in range(2):U,v=1.96*U-v+.004*U*math.log(U*U),U
rows=[]
for base in [1.,0.]:
 for mode in (1,2):
    for e in (.8,.4,.2,.1,.05,.025):
        y=[trial(g,mode,e,base) for g in G]
        diff=[t-y[0] for t in y]
        pred=[.004*(.04**2*e)**2/U*(math.cos(2*math.pi*mode*k/P)-1) for k in range(5)] if base else None
        rows.append(dict(base=base,mode=mode,eps=e,diff=diff,leading=pred))
        if mode==1:print(base,e,diff[1],diff[2],diff[1]/pred[1] if base else diff[1]/e)
for k in range(5):
 assert trial(G[k],0,.7,1.,12)==trial(G[0],0,.7,1.,12)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
