from derive import *
def regular(n,mode,X):
 p,k,q,u=W.balanced(n,None)
 Z=(0.,)*4
 def source(x,y):
  d=plus(x,y,-1);s=skew(n,d)
  v=scale(V(n,x,y),sqrt(W.weight(n,x,mode)*W.weight(n,y,mode)))
  return d,field(v,lor(s,s))
 S,H=source(p,q);K,B=source(k,u)
 def contact(p,q,r,h):return scalarcontact(near(n,p),near(n,q),0,avg(n,r,h))
 J=contact(p,q,K,B);M=contact(k,u,S,H)
 G=E.gravity(near(n,S),avg(n,S,H),near(n,K),avg(n,K,B),Z)
 return scale(add(add(J,M),G),geo(n)[0])
def solve(A):
 for i in I:
  p=max(range(i,4),key=lambda k:abs(A[k][i]))
  A[i],A[p]=A[p],A[i]
  A[i]=list(mul(A[i],1/A[i][i]))
  for j in I:
   if i!=j:A[j]=list(plus(A[j],A[i],-A[j][i]))
 return [r[4:]for r in A]
if __name__=='__main__':
 rows=[list(map(float,x.split()))for x in open('../../round337/angular/angle.txt')]
 r={tuple(a[:5]):a[7:11]for a in rows}
 print('mode n t predicted_skew measured_skew max_skew_error full_matrix_error max_ray_error')
 for m in (0,1):
  for n in (4,8,16,32,64):
   c,X=geo(n);A=parts(n,X,elastic(n,m,X))[0]
   M=add(A,regular(n,m,X))
   for t in (.001,.0005):
    def ray(i,z):return (-1.,*mul(axes[i],z))
    def fit(i,z):
     Y=lambda x:r[m,n,i,z,x]
     return [(8*a-6*b+c)/3 for a,b,c in zip(Y(t/4),Y(t/2),Y(t))]
    R=solve([list(ray(i,z))+fit(i,z)for i,z in [(0,1),(0,-1),(1,1),(2,1)]])
    e=max(dist(fit(i,z),lin(M,ray(i,z)))for i in range(6)for z in (-1,1))
    print(m,n,t,*['%.10g'%a for a in [skewsize(A),skewsize(R),skewsize(add(M,R,-1)),maxabs(add(M,R,-1)),e]])
    assert e<1e-7
