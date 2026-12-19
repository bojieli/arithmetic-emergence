from metric import *
I=range(4);J=range(3);N=1024
def test(e,q,kind):
 p=[i*tau/20 for i in q]
 H=.8*e
 l,z,G,d,F=sym(e,p)
 # Work in dimensionless variables. X=H*d, W=H²*T, D=H*constraint.
 X=[t*H for t in d]
 A=[[cos(i+j+.5)+1j*sin(i+j+.7)for i in J]for j in J]
 v=[sum(X[i]*A[i][j] for i in J)for j in J];b=sum(t*u for t,u in zip(X,v))
 def g(n):return sin(pi*(n-3)/32)**4 if 3<=n<=35 else 0.
 def W(n):
  r=g(n);s=g(n+1)-r;t=s+g(n-1)-r
  return scan.mat(lambda i,j:t*A[i-1][j-1] if i*j else -1j*s*v[i+j-1] if i+j else (H*H if kind=='mean' else -r*b*(1+.001*(kind=='bad'))))
 def D(a,b,c):
  return [c[0][0]-b[0][0]+1j*sum(X[i]*b[i+1][0]for i in J)]+[b[0][j]-a[0][j]+1j*sum(X[i]*b[i+1][j] for i in J) for j in range(1,4)]
 a=scan.mat(lambda i,j:0j);c=scan.mat(lambda i,j:.001*int(kind=='init'and i==j==0))
 C=[];Ds=[]
 for n in range(N+1):
  S=W(n)
  y=scan.mat(lambda i,j:2*z*c[i][j]-a[i][j]+S[i][j])
  C.append(D(a,c,y));Ds.append(D(W(n-1),S,W(n+1)))
  a,c=c,y
 rec=max(abs(C[n+1][i]-2*z*C[n][i]+C[n-1][i]-Ds[n][i]) for i in I for n in range(1,N))
 if kind=='mean':
  assert abs(C[-1][0]/H-H*(N+1))<1e-7
 return max(map(scan.bound,C)),max(map(scan.bound,Ds)),rec
def energy(z):
 a,b=0.,1.;peak=1;drift=0
 for n in range(10000):
  a,b=b,2*z*b-a
  peak=max(peak,abs(b))
  E=(1+z)/2*(a-b)**2+(1-z)/2*(a+b)**2
  drift=max(drift,abs(E-1))
 return peak,drift
print('eps max_constraint_good max_D_good max_bad_constraint max_initial_constraint max_D_recurrence mean_final')
for e in eps:
 good=0;bad=0;ini=0;div=0;rec=0
 for q in [(1,2,3),(10,10,10),(4,0,0),(4,8,12),(1,4,8)]:
  for kind in ['good','bad','init']:
   c,s,x=test(e,q,kind)
   rec=max(rec,x)
   if kind=='good':good=max(good,c);div=max(div,s)
   elif kind=='bad':bad=max(bad,c)
   else:ini=max(ini,c)
 dc=test(e,[0]*3,'mean')
 print(e,*['%.9g'%t for t in [good,div,bad,ini,rec,dc[0]/(.8*e)]])
 assert good<1e-8 and rec<1e-9 and min(bad,ini)>.0001
print('eps mode z max_amplitude energy_drift')
for e in eps:
 for p in [(pi,pi,pi),(tau/5,0,0),(.12*e,0,0)]:
  z=sym(e,p)[1]
  peak,drift=energy(z)
  print(e,'%.9g'%p[0],'%.12g %.9g %.9g'%(z,peak,drift))
  assert peak<=1/sqrt(1-z*z)+1e-7 and drift<1e-7
