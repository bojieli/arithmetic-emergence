from pathlib import Path
from itertools import permutations
import cmath,math,json
from run import make_nodes,conservative
import cert
def theta_sin(l):
 s=cert.s0-l/25
 p=s*s-cert.d*cert.d
 z=1+(p*p-4*s*s)/2
 return cert.acos(z)*(1-z*z).sqrt()
def err(start,nodes):
 vals=[theta_sin(start+(cert.hi-start)*x/cert.DEN) for x in nodes]
 weights=[math.prod(x-y for y in nodes if x!=y) for x in nodes]
 terms=[v*cert.I(min(map(abs,weights)))/k for v,k in zip(vals,weights)]
 return abs(sum(terms))/sum(map(abs,terms))
def mm(A,B):
 return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def check(x,s,r):
 coeff=lambda i:cert.s0.mid()+cert.d.mid()*([1,-1,-1,1][i%4])-x/25
 def terms(i):
  for j in range(-r,r+1):
   yield j,(1+((3*i+j)%7-3)*x/cert.C.mid())**s*((3*i+5*j)%11-4)/((1+r)*23)
 def step(i):return [[coeff(i),-1],[1,0]]
 def row(i,j):
  u,v=[1,0],[0,1]
  if j>=0:
   for k in range(j):u,v=[coeff(i+k)*a-b for a,b in zip(u,v)],u
  else:
   for k in range(-j):u,v=v,[coeff(i-k-1)*b-a for a,b in zip(u,v)]
  return u
 M=[[1,0],[0,1]];d=[[0,0],[0,0]]
 for i in range(4):
  z=[sum(b*row(i,j)[k] for j,b in terms(i)) for k in [0,1]]
  d=[[a+b for a,b in zip(p,q)] for p,q in zip(mm(step(i),d),mm([z,[0,0]],M))]
  M=mm(step(i),M)
 T=M[0][0]+M[1][1]
 Tp=d[0][0]+d[1][1]
 Dp=d[0][0]*M[1][1]+d[1][1]*M[0][0]-d[0][1]*M[1][0]-d[1][0]*M[0][1]
 theta=math.acos(T/2)
 result=(Tp-T/2*Dp)/(2*math.sin(theta))
 # Differentiate independent four-row characteristic determinant.
 rho=cmath.exp(-1j*theta)
 def blank():return [[0j]*4 for _ in range(4)]
 J,U,V=blank(),blank(),blank()
 for i in range(4):
  for j,a in [(-1,1),(0,-coeff(i)),(1,1)]:
   power,k=divmod(i+j,4)
   J[i][k]+=a*rho**power
   V[i][k]+=power*a*rho**power
  for j,a in terms(i):
   power,k=divmod(i+j,4)
   U[i][k]-=a*rho**power
 def derivative(B):
  count=0
  for p in permutations(range(4)):
   sign=(-1)**sum(v>w for j,v in enumerate(p) for w in p[j+1:])
   count+=sign*sum(B[i][p[i]]*math.prod(J[k][p[k]] for k in range(4) if k!=i) for i in range(4))
  return count
 ratio=-derivative(U)/derivative(V)
 return dict(x=x,s=s,r=r,on_shell=result,direct=ratio.imag,error=abs(result-ratio.imag)/(1+abs(result)),
     growth=Dp/2,growth_error=abs(Dp/2-ratio.real)/(1+abs(Dp/2)))
def main():
 out=[]
 for name,left in [('full',cert.lo),('upper',cert.sub)]:
  for k in (1,2,4,8,16,32):
   # Include both endpoint clusterings since P approximates angle times sine.
   best=0
   for j in range(-10,39):
    t=j/40
    nodes=make_nodes(k+3,t)
    e=err(left,nodes)
    if e.l>best:best=e.l;rec=dict(interval=name,cost=k,degree=k+3,t=t,nodes=nodes,certified=conservative(e))
   out.append(rec)
   print(name,k,rec['certified'])
 tests=[check(l,s,r) for l in [.216,.31,2.3,7.4,11.1,14.29] for s,r in [(0,0),(2,1),(0,8),(2,15),(1,31)]]
 worst=max(max(t['error'],t['growth_error']) for t in tests)
 print('direct error',worst)
 assert worst<1e-7
 Path('temporal.json').write_text(json.dumps(dict(bounds=out,tests=tests),indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
