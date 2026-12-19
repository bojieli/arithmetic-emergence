import math,cmath,json,itertools
from pathlib import Path
def experiment(p,epsilon,mode):
 h=p//2;P=range(p);inputs=range(-h,h+1)
 phase=[cmath.exp(2j*math.pi*i/p) for i in P];c=[v.real for v in phase]
 sites=list(itertools.product(P,repeat=3))
 twist={'flat':0,'reverse':-1}.get(mode,1)
 lam=0 if mode=='long' else .01
 ticks=0 if mode=='immediate' else h
 def f(x):return .004*x*math.log(max(x*x,1e-100)) if mode!='linear' else 0.
 def state(b):
  prev=dict.fromkeys(sites,1.)
  u={(x,y,z):1+(epsilon*c[(z-b*y)%p] if b is not None else 0) for x,y,z in sites}
  for _ in range(ticks):
   nxt={}
   for i,q in u.items():
    x,y,z=i
    N=u[(x+1)%p,y,z]+u[(x-1)%p,y,z]+u[x,(y+1)%p,(z+twist*x)%p]+u[x,(y-1)%p,(z-twist*x)%p]
    nxt[i]=1.96*q-prev[i]+lam*(N-4*q)+f(q)
   prev,u=u,nxt
  return u
 base=state(None)
 rows=[]
 for b in inputs:
  v=state(b)
  for a in inputs:
   scan=[]
   for j in P:
    q=[]
    for i in sites:
     x,y,z=i
     if y and mode!='average':continue
     u=base[i];r=v[i];A=epsilon*c[(a*x+j)%p]
     q.append((f(r+A)-f(r)-f(u+A)+f(u))*c[z])
    scan.append(math.fsum(q)/(p if mode=='average' else 1))
   value=sum(phase[j].conjugate()*s for j,s in enumerate(scan))/p
   k=None if abs(value)<1e-14 else max(P,key=lambda i:(phase[i].conjugate()*value).real)
   rows.append(dict(a=a,b=b,k=k,mag=abs(value),error=abs(cmath.phase(value/phase[(a*b)%p])) if k!=None else None))
 out=dict(p=p,eps=epsilon,mode=mode,correct=sum(r['k']==r['a']*r['b']%p for r in rows),reverse=sum(r['k']==-r['a']*r['b']%p for r in rows),abstain=sum(r['k']==None for r in rows),minimum=min(r['mag'] for r in rows),maximum=max(r['mag'] for r in rows),rows=rows)
 print(p,epsilon,mode,out['correct'],out['reverse'],out['abstain'],'%.3g'%out['minimum'],'%.3g'%out['maximum'])
 return out
out=[experiment(p,e,m) for p in [5,7] for e,m in [(.01,'actual'),(.001,'actual'),(.05,'actual')]+[(.01,m) for m in ['flat','long','linear','reverse','immediate','average']]]
Path('results.json').write_text(json.dumps(out,indent=1))
