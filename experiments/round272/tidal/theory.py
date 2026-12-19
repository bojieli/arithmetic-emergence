from matrix import *
cell=[eig(r,0.)[0] for r in (0,1,2)]
def response(n,r,L,m):
 Q=2*pi/L;p=Q*m;k=K0/n**2;h=.2/n;mu=K0*cell[r]
 def eigs(a,q):
  t=q*h;z=k*cell[a]
  lam=z+axial(t,k,W-k)
  E=z+4*k*(.8*sin(t/2)**2+.2*sin(2*t)**2)
  return [lam,E]
 P=eigs(r,p);B=eigs(0,Q);U=eigs(r,p+Q)
 F=D(B[0])*(1. if r else D(P[0])*D(U[0]))
 factor=[.5*F*(x+y+(z if not r else -z)) for x,y,z in zip(P,U,B)]
 ta,za,_=matrix(P[0]);tb,zb,_=matrix(B[0]);tu,zu,_=matrix(U[0])
 v=math.sqrt(alpha*mu+c*c*p*p);w=math.sqrt(alpha*mu+c*c*(p+Q)**2)
 delta=w-v-c*Q if r else 0.
 change=delta*(w+v+c*Q)/(2*alpha*W*Q*Q)
 a=b=1.+0j;pa=za;pb=zb;u=pu=0j
 values=[[2+.04*(f-x[0]) for f in fp] for x in (P,B,U)]
 A,H,Y=values;rows=[]
 for j in range(80*n):
  t=j%4
  u,pu=Y[t]*u-pu+.04*a*b,u
  a,pa=A[t]*a-pa,a;b,pb=H[t]*b-pb,b
  if j+1 not in (40*n,80*n):continue
  T=(j+1)*h
  z=cmath.exp(1j*tu*((j+1)//4))*(pu-zu.conjugate()*u)/(zu-zu.conjugate())
  mult=2*w/(1j*beta*W*Q*Q*T)
  K=cmath.exp(.5j*delta*T)*sinc(.5*delta*T)
  pair=lambda z:[z.real,z.imag]
  for law,d in enumerate(factor):
   base=mu/(W*Q*Q)+(m*(m+1) if not law else 0.)
   pred=K*(base+(not law and not r));got=z*mult*d
   rows.append(dict(n=n,r=r,L=L,m=m,T=T,law=law,measured=pair(got),minimal=pair(base*K),xi1=pair((base+(not law))*K),prediction=pair(pred),error=abs(got-pred),K=abs(K),shift=change,za=pair(za),zb=pair(zb),response=[pair(pu*d),pair(u*d)]))
 return rows
def calculate():
 rows=[];limit=[]
 for n in (4,16,64,256,1024):
  for L in (20,40,80):
   for m in (1,2,4,8):
    for r in (0,1,2):rows+=response(n,r,L,m)
  for j in range(7):limit+=response(n,0,20*2**j,4*2**j)
 check=[]
 for r in (0,1,2):
  for m in (1,2,4):check+=response(1,r,20,m)
 return dict(rows=rows,limit=limit,check=check)
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
