"""Recover the effective dimension of noisy two-way timing data. Python 3 standard library."""
from pathlib import Path
from math import sqrt,dist,hypot
from statistics import mean
import random,json,itertools
A,V,H=10,12,12
N=A+V+H
nrep=50
fit=[(i,j) for i,j in itertools.combinations(range(N),2) if i<A]
val=list(itertools.combinations(range(A,A+V),2))
test=list(itertools.combinations(range(A+V,N),2))
assert (len(fit),len(val),len(test))==(285,66,66)
# Scalar speed known for one calibrated mode. Use the continuum dispersion.
speed=sqrt(1-1/4**2)
def eig(B):
    n=len(B);M=[row[:] for row in B]
    U=[[float(i==j) for i in range(n)] for j in range(n)]
    for _ in range(35):
        peak=0
        for i in range(n):
            for j in range(i+1,n):
                z=M[i][j];peak=max(peak,abs(z))
                if abs(z)<1e-14:continue
                t=(M[j][j]-M[i][i])/(2*z)
                t=(1 if t>=0 else -1)/(abs(t)+hypot(1,t))
                c=1/hypot(1,t);s=t*c
                for k in range(n):
                    if k!=i and k!=j:
                        x,y=M[k][i],M[k][j]
                        M[i][k]=M[k][i]=c*x-s*y
                        M[j][k]=M[k][j]=s*x+c*y
                    x,y=U[i][k],U[j][k]
                    U[i][k],U[j][k]=c*x-s*y,s*x+c*y
                M[i][i]-=t*z;M[j][j]+=t*z
                M[i][j]=M[j][i]=0.
        if peak<1e-13:break
    assert peak<1e-13
    return sorted([(M[j][j],U[j]) for j in range(n)],reverse=True)
def embed(times):
    def sq(i,j):
        if i==j:return 0.
        return (.5*speed*times[min(i,j),max(i,j)])**2
    D=[[sq(i,j) for i in range(A)] for j in range(N)]
    avg=[sum(row)/A for row in D]
    grand=sum(avg[:A])/A
    B=[[-.5*(x-avg[i]-avg[j]+grand) for i,x in enumerate(row)] for j,row in enumerate(D)]
    vals=eig(B[:A])
    P=[[] for i in range(N)]
    for lam,u in vals[:6]:
        if lam<1e-12*vals[0][0]:break
        for j,row in enumerate(B):
            P[j].append(sum(x*y for x,y in zip(row,u))/sqrt(lam))
    return P,[lam for lam,u in vals[:len(P[0])]],sqrt(sum(x*x for row in D[:A] for x in row))
def scores(P,D):
    errors=[0]*len(P[0]);base=0
    for (i,j),d in D.items():
        x=0
        for k,(u,v) in enumerate(zip(P[i],P[j])):
            x+=(u-v)**2;errors[k]+=(sqrt(x)-d)**2
        base+=d*d
    return [sqrt(x/base) for x in errors]
def trial(seed,scales,sigma,visible):
    rng=random.Random(seed)
    X=[[rng.uniform(-1,1)*a for a in scales] for j in range(N)]
    def measure(link):
        i,j=link
        d=dist(X[i][:visible],X[j][:visible])
        return 2*d/speed*(1+sigma*rng.gauss(0,1))
    P,eigs,q=embed({e:measure(e) for e in fit})
    vs=scores(P,{e:measure(e)*speed*.5 for e in val})
    keep=max(1,sum(x>sigma*q for x in eigs))
    k=vs.index(min(vs[:keep]))
    ts=scores(P,{(i,j):dist(X[i][:visible],X[j][:visible]) for i,j in test})
    hidden=scores(P,{(i,j):dist(X[i],X[j]) for i,j in test})
    return dict(selected=k+1,raw=vs.index(min(vs))+1,eligible=keep,val=vs,test=ts,full=hidden[k])
sets={'plane':([1,1,0,0],4),'thin3':([1,1,.02,0],4),'medium3':([1,1,.1,0],4),
      'space':([1,1,1,0],4),'thin4':([1,1,1,.02],4),'medium4':([1,1,1,.1],4),
      'space4':([1,1,1,1],4),'invisible4':([1,1,1,1],3)}
rows=[]
for label,(scales,visible) in sets.items():
    for sigma in [0,1e-5,1e-3,.01]:
        runs=[trial(729314+j,scales,sigma,visible) for j in range(nrep)]
        selected=[a['selected'] for a in runs]
        counts=[selected.count(j) for j in range(1,7)]
        chosen=mean(a['test'][a['selected']-1] for a in runs)
        fixed=mean(a['test'][min(len(a['test']),3)-1] for a in runs)
        full=mean(a['full'] for a in runs)
        if not sigma:assert chosen<1e-9
        print(label,sigma,counts,*(round(x,7) for x in [chosen,fixed,full]),flush=True)
        rows.append(dict(label=label,scales=scales,visible=visible,sigma=sigma,counts=counts,
                    mean_test=chosen,mean_forced3=fixed,mean_full=full,runs=runs))
for a,b in zip(rows[12:16],rows[-4:]):
    assert a['counts']==b['counts'] and a['mean_test']==b['mean_test']
Path('results.json').write_text(json.dumps(dict(seed=729314,n=nrep,A=A,V=V,H=H,speed=speed,rows=rows),separators=(',',':'))+'\n')
