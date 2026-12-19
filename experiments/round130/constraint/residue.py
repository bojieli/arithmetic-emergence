from scan import *
eta=[-1,1,1,1]
def residue(A,B,c):
 tr=lambda T:sum(T[i][i]*eta[i] for i in I)
 return sum(A[i][j]*B[i][j]*eta[i]*eta[j] for i in I for j in I)-c*tr(A)*tr(B)
def jacobi(M):
 n=len(M)
 for _ in range(500):
  i,j=max(((i,j) for i in range(n) for j in range(i)),key=lambda x:abs(M[x[0]][x[1]]))
  if abs(M[i][j])<1e-13:break
  a,b,c=M[i][i],M[i][j],M[j][j]
  theta=.5*atan2(2*b,a-c);t=cos(theta);s=sin(theta)
  for k in range(n):
   if k!=i and k!=j:
    left,right=M[k][i],M[k][j]
    M[i][k]=M[k][i]=t*left+s*right;M[j][k]=M[k][j]=t*right-s*left
  M[i][i]=t*t*a+2*t*s*b+s*s*c;M[j][j]=s*s*a-2*t*s*b+t*t*c
  M[i][j]=M[j][i]=0
 return sorted(M[i][i] for i in range(n))
def conserved(src,n):
 v=[sum(src[i+1][j+1]*n[j] for j in range(3))for i in range(3)]
 return mat(lambda i,j:src[i][j] if i*j else v[i+j-1] if i+j else sum(a*b for a,b in zip(v,n)))
def inertia(U,c):
 eig=jacobi([[residue(x,y,c)for y in U]for x in U])
 return tuple(sum((1 if e>1e-9 else -1 if e< -1e-9 else 0)==i for e in eig)for i in (1,-1,0))
def test():
 with open('residue.txt','w')as out:
  print('trace_coefficient general_(+,-,0) conserved_(+,-,0) tested_shells max_TT_error max_constraint_error',file=out)
  for c in [1/3,.5,2/3]:
   counts=Counter();err=0;constraint=0
   for e in [1,.125,.03125]:
    for _ in range(120):
     k=[rng.randrange(20) for i in range(3)]
     d,F,_,l,_=symbol(20,k,e)
     if l==0:continue
     n=[a*sqrt(b/l) for a,b in zip(d,F)]
     U=[conserved(H,n) for H in basis[4:]]
     counts[inertia(U,c)]+=1
     a=[rng.uniform(-1,1) for _ in U]
     S=mat(lambda i,j:sum(f*H[i][j]for f,H in zip(a,U)))
     # T^{mu nu}=sqrt(F_mu F_nu) S^{mu nu}, F_0=1.
     scale=[1]+[sqrt(z)for z in F]
     raw=mat(lambda i,j:scale[i]*scale[j]*S[i][j])
     constraint=max(constraint,bound(div(raw,[-sqrt(l)]+d)))
     proj=[[float(i==j)-n[i]*n[j]for j in range(3)] for i in range(3)]
     T=[[sum(proj[i][a]*S[a+1][b+1]*proj[j][b]for a in range(3) for b in range(3))for j in range(3)] for i in range(3)]
     tt=sum(x*x for row in T for x in row)-c*sum(T[i][i]for i in range(3))**2
     err=max(err,abs(residue(S,S,c)-tt))
   assert len(counts)==1 and err<1e-12 and constraint<1e-12
   print(c,inertia(basis,c),*counts.items(),err,constraint,file=out)
if __name__=='__main__':test()
