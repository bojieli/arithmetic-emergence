from scan import *
import json,cmath
S=range(3);T=512
def run(k,e,method,case):
 d,F,f,lam,_=symbol(20,k,e)
 if method=='direct5':d=f
 # C at time n+1/2 for nu=0 and time n otherwise.
 def pulse(n):
  if n<4 or n>68:return 0.
  return sin(pi*(n-4)/64)**4
 A=[[complex(cos(i+j+.3),sin(i+j+1.2)) for j in S]for i in S]
 v=[sum(d[i]*A[i][j] for i in S)for j in S];b=sum(d[i]*v[i] for i in S)
 def source(n):
  g=pulse(n);D=(pulse(n+1)-g)/h;DD=(pulse(n+1)-2*g+pulse(n-1))/h**2
  return mat(lambda i,j:DD*A[i-1][j-1] if i*j else -1j*D*v[i+j-1] if i+j else (1 if case=='dc' else -g*b*(1.001 if case=='violated' else 1)))
 def divergence(a,b,c):
  return [(c[0][0]-b[0][0])/h+1j*sum(d[i]*b[i+1][0]for i in S)]+[(b[0][j+1]-a[0][j+1])/h+1j*sum(d[i]*b[i+1][j+1]for i in S) for j in S]
 old=mat(lambda i,j:0j);current=mat(lambda i,j:(.001*h if i==j==0 and case=='bad_initial' else 0j))
 C=[];D=[];field=0
 for n in range(T+1):
  U=source(n)
  nxt=mat(lambda i,j:(2-h*h*lam)*current[i][j]-old[i][j]+h*h*U[i][j])
  C.append(divergence(old,current,nxt));D.append(divergence(source(n-1),U,source(n+1)))
  field=max(field,bound(pack(nxt)))
  old,current=current,nxt
 balance=max(abs((C[n+1][i]-2*C[n][i]+C[n-1][i])/h**2+lam*C[n][i]-D[n][i])for i in I for n in range(1,T))
 energy=lambda n:sum(abs((C[n][i]-C[n-1][i])/h)**2+lam*(C[n][i]*C[n-1][i].conjugate()).real for i in I)
 e0=energy(75);drift=max(abs(energy(n)-e0)for n in range(76,T+1))
 return (e,method,*k,case,lam,field,max(map(bound,D)),max(map(bound,C)),balance,e0,drift)
with open('propagation.txt','w')as out:
 print('epsilon symbol nx ny nz case lambda max_field max_div_source max_constraint recurrence_error post_energy energy_drift',file=out)
 for e in [1,1/32,0]:
  method='metric' if e else 'direct5'
  for k in [(0,0,0),(1,2,3),(10,10,10),(4,0,0),(4,8,12),(1,4,8)]:
   for case in ['conserved','violated','bad_initial']+(['dc'] if k==(0,0,0) else []):
    row=run(k,e,method,case)
    print(*row,file=out)
    assert row[-3]<1e-8 and (case!='conserved' or row[-4]<1e-8)
def check(data):
 k=data['k'];T=data['T'];h=data['h'];freq=data['omega'];theta=data['theta']
 p=[-2*sin(freq*h/2)/h]+[2*sin(x/2) for x in theta]
 assert bound([a-b for a,b in zip(k,p)])<1e-12
 F=[-1]+[data['K']+data['H']*(1+2*cos(x)+2*cos(2*x))**2 for x in theta]
 s=sum(a*b*b for a,b in zip(F,p));d=bound(div(T,p))
 trace=sum(T[i][i]/F[i]for i in I)
 exchange=sum(T[i][j]**2/F[i]/F[j]for i in I for j in I)-trace**2/2
 if abs(s)<1e-12:return data['e'],data['label'],s,d,bound(T[0]),exchange,'undefined','undefined'
 H=mat(lambda i,j:(T[i][j]/(F[i]*F[j])-(trace/2/F[i] if i==j else 0))/s)
 E,C=action(H,p,F)
 return data['e'],data['label'],s,d,bound(T[0]),exchange,bound(C),max(abs(E[i][j]-T[i][j])for i in I for j in I)
with open('stress.txt','w')as out:
 print('epsilon label p2 divergence max_time_row contraction max_constraint max_operator_error',file=out)
 for data in json.loads(Path('../stress/sources.json').read_text()):print(*check(data),file=out)
