import sys,itertools as it,ctypes as C
sys.path.insert(0,'../../round148/geometry')
import algebra as alg, spectra as sp
from math import tau, sin,cos,sqrt
from cmath import exp
def matrix(d,v):
 B=[[0]*d for _ in range(d)]
 for (i,j),a in zip(it.combinations(range(3 if d==3 else 4),2),v):
  B[i][j]=a; B[j][i]=(-a)%5
 return B
def classify(d):
 m=3 if d==3 else 4
 edges=list(it.combinations(range(m),2))
 todo={v for v in it.product(range(5),repeat=len(edges)) if any(v) and
       (m==3 or (v[0]*v[5]-v[1]*v[4]+v[2]*v[3])%5)}
 n=len(todo);total=0
 while todo:
  v=min(todo);B=matrix(d,v)
  geom={tuple((sg[i]*sg[j]*B[p[i]][p[j]])%5 for i,j in edges)
        for p in it.permutations(range(m)) for sg in it.product([-1,1],repeat=m)}
  orbit={tuple(a*x%5 for x in u)for a in range(1,5)for u in geom}
  assert orbit<=todo
  todo-=orbit;total+=len(orbit)
  yield B,''.join(map(str,v)),len(orbit),tuple(2*x%5 for x in v) in geom
 assert n==total
def band(B,chi,W):
 A,X,f=alg.split(B);pts=list(it.product(range(5),repeat=len(A[0])))
 n=len(pts);index={x:i for i,x in enumerate(pts)}
 steps=[]
 for a,b,w in zip(A,X,W):
  row=[]
  for i,x in enumerate(pts):
   j=index[tuple((u+v)%5 for u,v in zip(a,x))]
   z=(chi*sum(t*(u+3*v) for t,u,v in zip(b,x,a)))%5
   row.append((2*(n*i+j),2*(n*j+i),w*exp(1j*tau*z/5)))
  steps.append(row)
 def eig(q):
  H=(C.c_double*(2*n*n))()
  for i in range(n):H[2*i*(n+1)]=2*sum(W)
  for op,k in zip(steps,q):
   phase=exp(1j*k)
   for i,j,z in op:
    a=z*phase
    H[i]-=a.real;H[i+1]-=a.imag;H[j]-=a.real;H[j+1]+=a.imag
  return sp.eig(H)
 assert len(f)==1
 return eig,f[0]
def tile(B,chi,W):
 E,j=band(B,chi,W);d=len(B)
 rows=[E([tau*t/5*(i==j) for i in range(d)]) for t in range(5)]
 return sorted(it.chain(*rows)),rows[0][0]
def survey():
 with open('classes.txt','w') as out:
  print('d B orbit zero_axis symmetry balance full_equal bottom_equal gap1 gap2 trivial1 trivial2',file=out)
  for d in (3,5):
   for B,v,n,sym in classify(d):
    bal=sum((0,1,-1,-1,1)[int(x)] for x in v)==0
    (X,x),(Y,y)=[tile(B,k,[1]*d)for k in [1,2]]
    for k,Z in enumerate((X,Y),1):
     a=sum((2*d-t)**4 for t in Z)/len(Z)
     b=6*d+sum(16+8*cos(tau*k*int(t)/5)for t in v+"0"*(4 if d==5 else 0))
     assert abs(a-b)<1e-8
    full=max(abs(a-b) for a,b in zip(X,Y))<1e-10;bottom=abs(X[0]-Y[0])<1e-10
    assert not sym or full
    assert not full or bal
    print(d,v,n,*map(int,(any(not any(r) for r in B),sym,bal,full,bottom)),*('%.10g'%t for t in (X[0],Y[0],x,y)),file=out)
if __name__=='__main__':survey()
