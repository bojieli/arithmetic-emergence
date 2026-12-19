from eig import lib,D as Double,I,ct
from estimate import pulse,r
from array import array
from math import pi,cos,sin,acos,sqrt,fsum,dist
import json,random
from itertools import combinations
N=2048;T=121
def generate(x):
 p=1-.02*x
 y=[p,1.]
 for j in range(T-1):y.append(([1+r,1+1/r,1+1/r,1+r][j%4]-.04*x)*y[-1]-y[-2])
 a,b,c,d=1.,0.,0.,1.
 for z in (1+r,1+1/r,1+1/r,1+r):
  t=z-.04*x;a,b,c,d=t*a-c,t*b-d,a,b
 th=acos(min(1.,(a+d)/2))
 e=(c+(d-a)*p-b*p*p)*(th/sin(th) if th else 1)/.005
 return [v/[1,r,r,1][j%4]for j,v in enumerate(y[1:])]+[e]
def samples(n,pair,offset):
 L=12*1.20890894205034952
 for i in range(n):
  x=L*(1-cos(pi*(i+offset)/n))*(.25 if pair else .5)
  a=generate(x)
  if pair:a=[(v+w)/2 for v,w in zip(a,generate(L-x))]
  yield a
def solve(rows,tol):
 A=array('d',(x for l in zip(*rows) for x in l));B=array('d',A[N*T:])
 size=50*(N+T)
 info=I();rank=I()
 ptr=lambda v:ct.byref(v)
 lib.dgelss_.restype=None
 lib.dgelss_(ptr(I(N)),ptr(I(T)),ptr(I(1)),(Double*len(A)).from_buffer(A),ptr(I(N)),(Double*N).from_buffer(B),ptr(I(N)),(Double*T)(),ptr(Double(tol)),ptr(rank),(Double*size)(),ptr(I(size)),ptr(info))
 assert info.value==0
 return list(B[:T]),rank.value
def evalset(ref,us,weights):
 truth=[x[0]for x in ref];pred=[fsum(a*b for a,b in zip(u,weights))for u in us]
 pairs=[(i,j)for i,j in combinations(range(len(ref)),2) if abs(truth[i]-truth[j])>.01]
 good=sum((pred[i]-pred[j])*(truth[i]-truth[j])>0 for i,j in pairs)
 a=sum(truth)/len(truth)
 return [max(abs(v-w)for v,w in zip(truth,pred)), dist(truth,pred)/sqrt(len(ref)),dist(truth,[a]*len(ref))/dist(truth,pred),good,len(pairs)]
if __name__=='__main__':
 ref=[list(map(float,l.split()))for l in open('reference.txt')]
 obs=[json.loads(l)for l in open('../../round227/joint/fresh.jsonl')]
 rng=random.Random(5828)
 tests={s:[pulse([v+rng.gauss(0,s)for v in row]) for row in obs]for s in (0,1e-11,1e-9)}
 for pair in [False,True]:
  train=list(samples(N,pair,.5))
  test=list(samples(N+1,pair,0))
  for tol in [1e-6,1e-9,1e-12]:
   weights,rank=solve(train,tol)
   worst=max(abs(fsum(v*w for v,w in zip(y,weights))-y[-1])for y in test)
   print(pair,tol,rank,'norm',sum(map(abs,weights)),'worst grid',worst)
   for s,u in tests.items():print(s,*evalset(ref,u,weights))
   if pair and tol==1e-9:json.dump(weights,open('weights.json','w'))
