from rotating import *
import ctypes as C1,ctypes.util
lib=C1.CDLL(ctypes.util.find_library('lapack')).dgeev_
def eigen(M):
 n=len(M);d=C1.c_double; I=C1.c_int;ref=C1.byref; AA=d*(n*n);V=d*n
 u=V();v=V();Iflag=I()
 lib(b'N',b'N',ref(I(n)),AA(*(x for row in M for x in row)),ref(I(n)),u,v,V(),ref(I(1)),V(),ref(I(1)),(d*(16*n))(),ref(I(16*n)),ref(Iflag))
 assert not Iflag.value
 return [complex(x,y) for x,y in zip(u,v)]
def matrix(m,Q,A,p,beta,c0,d):
 B=[T(m),[A/sqrt(2)*t.real for t in Q],[A/sqrt(2)*t.imag for t in Q]]
 S=B[0]
 b=[s/hypot(1,s) for s in S];bp=[hypot(1,s)**(-3) for s in S]
 bpp=[-3*s*hypot(1,s)**(-5) for s in S]
 LB=[L(x,int(k>0)) for k,x in enumerate(B)]
 lb=L(b)
 E=[0]*5
 for x,l in zip(B,LB):
  ll=L([z*z for z in x])
  for j in range(5):E[j]+=x[j]*l[j]-.5*ll[j]
 def lap(x,r=0):return [a+d*v for a,v in zip(L(x,r),x)]
 def filt(x):return [a-v/C for a,v in zip(x,lap(x))]
 def jac(x):
  U=[filt(x[:5]),x[5:10],x[10:]]
  db=[a*v for a,v in zip(bp,U[0])];ldb=lap(db)
  DE=[0]*5;R=[]
  for k,(y,v,l) in enumerate(zip(B,U,LB)):
   r=int(k>0);l1=lap(v,r);lt=lap([a*t for a,t in zip(y,v)])
   z=lap([b[j]*v[j]+y[j]*db[j] for j in range(5)],r)
   for j in range(5):DE[j]+=v[j]*l[j]+y[j]*l1[j]-lt[j]
   R.append([gam*(db[j]*l[j]+b[j]*l1[j]+z[j]-v[j]*lb[j]-y[j]*ldb[j]) for j in range(5)])
  R[0]=filt([R[0][j]+gam*(bpp[j]*U[0][j]*E[j]+bp[j]*DE[j])-beta*p*S[j]**(p-1)*U[0][j] for j in range(5)])
  return [c0*x[5*k+j]+.04*(R[k][j]-v) for k in range(3) for j,v in enumerate(lap(x[5*k:5*k+5],int(k>0)))]
 M=[jac([float(i==j) for i in range(15)]) for j in range(15)]
 assert max(abs(M[i][j]-M[j][i]) for i in range(15) for j in range(15))<1e-13
 return M
def scan(X,A,p,beta,d):
 m,q,z=parts(X)
 v=[[float(i==j) for j in range(30)] for i in range(30)]
 for n in range(4):
  J=matrix(m[n],q[n],A,p,beta,coef[n],d)
  vv=list(zip(*v[:15]))
  v=[[sum(a*b for a,b in zip(row,col))-r for col,r in zip(vv,prev)] for row,prev in zip(J,v[15:])]+v[:15]
 for i in (5,20):
  for j in range(i,i+5):
   u,vv=v[j],v[j+5]
   v[j]=[a*z.real+b*z.imag for a,b in zip(u,vv)]
   v[j+5]=[b*z.real-a*z.imag for a,b in zip(u,vv)]
 es=eigen(v)
 return log(max(map(abs,es))),max(min(abs(x*y-1) for y in es) for x in es),sorted(abs(cmath.phase(x)) for x in es)[2]
def axial(k):return 4*(K*sin(k/2)**2+sin(2.5*k)**2)
if __name__=='__main__':
 with open('tangent.txt','w') as out:
  print("p N theta_slope_est pole_ratio finite_max cover_peak lam_predicted lam_peak cover_multiplier cover_growth reciprocal_error",file=out)
  for p in [3,5]:
   for N in (10,20,40,80,160):
    row,X=make(p,N,15,1)
    def calc(d):return scan(X,row[4],p,1,d)
    mass=sqrt(row[-2]);pole=calc(0)[2]/(.8*mass)
    finite=max(calc(axial(tau*n/N))[0] for n in range(1,N//2+1))
    expected=-row[6]/(p*(.4/sqrt(lam)))
    samples=[(*calc(expected*2**(i/4)),expected*2**(i/4)) for i in range(-28,21)]
    _,_,_,peak=max(samples)
    mult=round(tau*sqrt(D/peak)/N)
    growth,err,_=calc(axial(tau/(mult*N)))
    print(p,N,-row[6]/p,pole,finite,max(samples)[0],expected,peak,mult,growth,max(err,max(x[1] for x in samples)),file=out,flush=True)
