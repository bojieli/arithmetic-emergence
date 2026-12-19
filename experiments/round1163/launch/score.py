from math import log2,isfinite
data={}
for l in open('data.log'):
 n,w,k,d,t,p,e=map(float,l.split())
 assert isfinite(p) and p>0 and e<1e-11
 data[n,k,d,t]=p
def powers(n,k):
 K=n//2
 costs={0:0}
 for i in range(1,K+1):
  for j in list(costs):
   for x in [1,-1,k,-k]:costs.setdefault((j+x)%n,i)
 return min(costs[a%n]+costs[b%n]+costs[c%n]+costs[(n-a-b-c)%n] for a in range(-K,K+1) for b in range(-K,K+1) for c in range(-K,K+1) if abs(n-a-b-c)<=K)-2
err=[];sens=[]
for line in open('protocol.md'):
 if not line[0].isdigit():continue
 n,*ps=map(int,line.split())
 for k,p in enumerate(ps,1):
  assert p==powers(n,k)
  def f(d,t=.05):return data[n,k,d,t]
  m=[log2(f(d,t)/f(2*d,t)) for d,t in [(128,.05),(256,.05),(512,.05),(512,.025)]]
  err.extend(abs(x-p) for x in m[2:])
  sens.append(abs(f(1024,.025)/f(1024)-1))
  print(n,k,p,*['%.6f'%x for x in m], '%.5e'%f(1024),'%.5g'%sens[-1])
assert len(data)==210
print('max slope error',max(err),'max sensitivity',max(sens),'failed slopes',sum(x>=.1 for x in err))
