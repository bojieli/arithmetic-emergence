from pairs import *
def feats(n,r,p,v):
 k=s.kap/n**2;J=s.B-k
 a,b=s.ab(1/n);l,d,e=s.higher(1/n)
 D=[];E=[]
 def push(L,c,u):L.extend(sqrt(c)*x*u for x in v)
 for i,x in enumerate(p):
  U=([exp(1j*x)*v[(j+1)%5]for j in range(5)]if i==0 else [exp(1j*(x+(tau*r*j/5 if i==1 else 0)))*z for j,z in enumerate(v)])
  D.extend(sqrt(k)*(y-z)for y,z in zip(U,v))
  E.extend(sqrt(k)*(y+z)for y,z in zip(U,v))
  u=exp(5j*x)-1;h=exp(5j*x)+1
  sx=sin(5*x);y=5*p[i-1];z=5*p[i-2]
  push(D,J*(1-2*b-2*d),u)
  push(D,J*a,u*sx);push(D,J*l,u*u*sx)
  push(D,J*e,u*sin(y)*sin(z))
  push(E,J*(1-4*a-16*l),h)
  for j in range(2):push(E,J*a/4*4**(1-j),h*h*u**j)
  for j in range(3):push(E,J*l/4*4**(2-j),h*h*u**j)
  for Y,Z in ((y,z),(z,y)):
   push(D,J*(b+d),u*cos(Y));push(D,J*d,u*cos(Y)*sin(Y))
   push(E,J*(b-e/2),u*sin(Y));push(E,J*e/2,u*sin(Y)*cos(Z))
   push(E,J*d,u*sin(Y)**2)
 return D,E
def gram(n,r,p,i):
 t,v,l,z,theta=mode(n,r,p,i)
 D,E=feats(n,r,p,v)
 assert max(abs(inner(D,D)-l),abs(inner(E,E)-(C-l)))<1e-11
 return t,v,l,z,D,E
def coeff(r,a,b):
 t,v,l,z,D,E=a;u,w,h,Z,I,J=b
 O=inner(v,w);R=deriv(r,t)*deriv(r,u)
 V=(C-l)*(C-h)
 even=sum(x*V**(j//2)for j,x in enumerate(W)if j%2==0)
 odd=sum(x*V**(j//2)for j,x in enumerate(W)if j%2==1)
 H=R*abs(O)**2
 Hz=R*(inner(D,I)*(even*O+odd*inner(E,J)).conjugate()).real
 B=dd(r,t,u)
 return (H-B*B)*O,(Hz-(1-z*Z)*B*B)*O
if __name__=='__main__':
 print('n r delta max_diagonal max_interband')
 for n,r in product([1,4,16,64],[1,2]):
  p=(.171,.214,-.106)
  A=[gram(n,r,p,i)for i in range(5)]
  for h in (0.,1e-3,1e-4,1e-5,1e-6):
   q=tuple(x+h*y for x,y in zip(p,[.3,-.2,.5]))
   B=[gram(n,r,q,i)for i in range(5)]
   errs=[[],[]]
   for i,j in product(range(5),repeat=2):
    errs[int(i!=j)].extend(abs(t/(deriv(r,A[i][0])*deriv(r,B[j][0])))for t in coeff(r,A[i],B[j]))
   print(n,r,h,*['%.8g'%max(x)for x in errs])
   if h==0:assert max(map(max,errs))<1e-12
   else:assert max(map(max,errs))<500*h*h
