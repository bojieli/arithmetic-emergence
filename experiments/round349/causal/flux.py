from order import *
def kernel(n):
 def add(a,b,f=1):
  r=a.copy()
  for k,c in b.items():r[k]=r.get(k,0)+f*c
  return r
 def mul(a,b):
  r={}
  for k,c in a.items():r=add(r,{k+j:c*x for j,x in b.items()})
  return r
 t={0:2,-5:-1,5:-1};t2=mul(t,t)
 y=add(add(t,t2,1/12),mul(t,t2),1/90)
 y={k:B*v for k,v in y.items()}
 a={0:2}
 for j,w in zip(nodes,A):a=add(a,{1-5*j:-w,5*j-1:-w})
 y=add(y,a,core.K/n**2)
 u={0:1};r={}
 for b in coefs:u=mul(y,u);r=add(r,u,-.04*b)
 assert max(abs(v-r[-j])for j,v in r.items())<1e-14
 return sorted((j,(v+r[-j])/2)for j,v in r.items()if v)
def test(seed,coupling):
 rng=random.Random(seed);N=521
 u=[complex(rng.uniform(-1,1),rng.uniform(-1,1))for _ in range(N)]
 v=[z*exp(.3j)for z in u]
 h=[0]*N
 a=kernel(4)
 edges=[[( (i+j)%N,w)for j,w in a] for i in range(N)]
 def read():
  q=sum((x.conjugate()*y).imag for x,y in zip(v,u))
  flow=sum(w*(v[i].conjugate()*u[j]).imag for i in range(N)for j,w in edges[i]if h[i]==h[j]+1)
  return q,flow
 init=read()[0];scale=sum(abs(x)**2 for x in u)
 gap=[0.,0.,0.];span=0
 for sweep in range(35):
  ids=rng.choices(range(N),k=3*N)
  for i in ids:
   if any(h[j]<h[i]for j,w in edges[i]):continue
   x=u[i]
   y=(core.G[h[i]%4]-coupling*abs(x)**2)*x-v[i]+sum(w*(u[j]if h[j]==h[i]else v[j])for j,w in edges[i])
   h[i]+=1;u[i]=y;v[i]=x
  q,f=read();gap=[max(z,abs(q-init-k*f)/scale)for k,z in enumerate(gap)]
  span=max(span,max(h)-min(h))
 print(seed,coupling,len(a),sum(h),span,*gap)
 assert gap[1]<1e-9 and gap[0]>1e-4 and gap[2]>1e-4
for seed in range(349,352):
 for g in (0,.01):test(seed,g)
