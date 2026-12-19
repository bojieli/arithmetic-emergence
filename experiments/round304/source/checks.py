from math import pi, cos, sqrt, log
rows={}
for path in ('data.txt','extra.txt'):
 for line in open(path):
  mark,*a=line.split()
  assert mark=='ok' and len(a)==21
  d,n,L,k,E,g,j,*r=map(float,a)
  key=(int(d),int(n),int(L),int(k),E,g,int(j/(4*n)))
  assert key not in rows
  rows[key]=r
assert len(rows)==96
print('records',len(rows),'physical peak',max(r[1] for r in rows.values()))
print('triangular and mean residuals',*[max(abs(r[i]) for r in rows.values()) for i in (11,12,13)])
assert all(max(map(abs,r[11:]))<1e-7 for r in rows.values())
rat=[]
for key,r in rows.items():
 d,n,L,k,E,g,t=key
 if not g:
  assert max(map(abs,r[6:]))==0
 elif t==2:
  rat.append(r[6]/rows[key[:-1]+(1,)][6])
print('second to first total source ratio',min(rat),max(rat))
def get(d,n,k,t,L=2,E=1e-7):return rows[d,n,L,k,E,.032,t]
for d,n in [(2,32),(3,16),(4,8)]:
 for k in range(3):
  a,b=[get(d,n,k,t) for t in (1,2)]
  print(d,n,k,'drive1,2 site1,2 outer2 fluct1 grad1',*('%.6g'%x for x in [a[6],b[6],a[4],b[4],b[5],a[9],a[10]]))
for d in (2,3):
 print('side 4 vs 2 normalized drive max absolute difference',d,max(abs(get(d,4,k,t,4)[6]-get(d,4,k,t)[6]) for k in range(3) for t in (1,2)))
print('budget reduction x100 relative difference drive, fluct, gradient',*[max(abs(get(3,4,k,t,E=1e-9)[i]/get(3,4,k,t)[i]-1) for k in range(3) for t in (1,2)) for i in (6,9,10)])
# Independent real counter simulation, full spatial torus, no reflection or Fourier reduction
N=20
n=2
h=.1
K=.20890894205034952
C=12*(1+K)*n*n
eta=1+.04*(.2*log(84.79318771573914)-.8)
cycle=[1,eta,eta,1]
E=1e-7
gamma=.032
sites=range(N*N)
slots=range(5)
def adj(i):
 x,y=i%N,i//N
 for s in (1,-1,5,-5):
  w=1.5*(K if abs(s)==1 else (1+K)*n*n-K)
  yield (x+s)%N+y*N,0,w
  yield x+N*((y+s)%N),(x*s)%5,w
links=[list(adj(i)) for i in sites]
def lap(a):
 return [sum(w*(a[i]-a[j]) for j,_,w in links[i]) for i in sites]
def T(a):return [x-y/C for x,y in zip(a,lap(a))]
def mean(u):return [sum(x)/5 for x in u]
for kind in range(3):
 u=[]
 for i in sites:
  x,y=i%N,i//N
  r2=h*h*(min(x,N-x)**2+min(y,N-y)**2)
  b=max(0,1-r2/(.16/(n if kind==2 else 1)))**4 if kind else int(i==0)
  if kind==2:b*=(-1)**(x+y)
  u.append([b*cos(2*pi*z/5) for z in slots])
 pot=h*h*sum(w*(u[i][z]-u[j][(z+l)%5])**2/20 for i in sites for z in slots for j,l,w in links[i])
 scale=sqrt(E/pot)
 assert abs(scale/get(2,2,kind,1)[0]-1)<1e-12
 u=[[x*scale for x in row] for row in u]
 p=[[0.]*5 for _ in sites]
 err=0
 for tick in range(16):
  g=cycle[tick%4]
  a=mean(u)
  S=[g*x for x in T(a)]
  f=[s/sqrt(1+s*s) for s in S]
  R=[]
  for i in sites:
   M=B=0.
   for j,l,w in links[i]:
    ds=S[i]-S[j]
    B+=w*(f[i]+f[j])*ds
    for z in slots:
     du=g*(u[i][z]-u[j][(z+l)%5])
     dc=du-g*(a[i]-a[j])
     M+=w*(ds**2+dc**2)/10
     p[i][z]+=h*g*w*(gamma*(f[i]+f[j])*dc-du)
   R.append(gamma*(B+M/(1+S[i]**2)**1.5)-S[i]**5/4)
  for i,b in enumerate(T(R)):
   for z in slots:
    p[i][z]+=h*g*b
    u[i][z]+=h*p[i][z]/g/cycle[(tick+1)%4]
  if not tick and not kind:
   P=lambda a:[x-2*y/C for x,y in zip(a,lap(a))]
   twice=lambda a:[x+y for x,y in zip(a,P(a))]
   q=twice(twice([1]+[0]*(N*N-1)))
   rel=max(abs(x/(gamma*E/h/2)-y) for x,y in zip(mean(p),q))
   print('first kick normalized residual',rel)
   assert rel<1e-8
  if tick in (7,15):
   a=mean(u)
   val=[sum(mean(p))*h*h/(gamma*E),h*h*sum((x-sum(a)/len(a))**2 for x in a)/(gamma*E)**2,h*h*sum(x*y for x,y in zip(a,lap(a)))/(gamma*E)**2]
   err=max(err,*[abs(x-y) for x,y in zip(val,get(2,2,kind,(tick+1)//8)[8:11])])
 print('real counter validation',kind,err)
 assert err<1e-7
