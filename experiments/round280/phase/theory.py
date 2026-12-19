from matrix import *
def setup(n,L):
 k=K0/n**2
 out=[]
 for i in (1,2,3):
  z=axial(i*(2*pi/L)*.2/n,k,W-k);theta,lag,_=matrix(z);out.append([z,D(z),theta,lag])
 return out
def amp(T,L):return 4/(.032*beta*W*(2*pi/L)**2*T*T)
def scale(T,t,L,g):
 p=2*pi/L
 B=g*beta*W*amp(T,L)**2*p*p*t*t/4;H=1.5*B/(c*p*t)
 return H,beta/alpha*g*c*p*B*t/3
def mode(a,b,theta,z,j):
 return (b-z.conjugate()*a)*cmath.exp(1j*theta*(j//4))/(z-z.conjugate())
def pair(z):return [z.real,z.imag]
def predict(n,L,T,g):
 (l,d,u,z),(m,h,v,w),(r,f,_,_)=setup(n,L)
 X=g*l*d*d;X2=g*m*h*h;Y=g*(2*l+m)*d*d*h;G=g*(l+m+r)*d*h*f;S=-g*h*d**4*(13*l+m-r)/16
 A=amp(T,L);P=A*z;b=o=0.;H=J=B=C1=K=I=R=Q=0j
 c1=[0j]*4;c2=c1[:]
 y1=[2+.04*(x-l) for x in fp];y2=[2+.04*(x-m) for x in fp];y0=[2+.04*x for x in fp];y3=[2+.04*(x-r) for x in fp]
 goals=(5*n*T//2,5*n*T);out=[]
 for j in range(1,5*n*T+1):
  a=(j-1)%4
  F=[2*X2*b*H+.5*Y*A*B,.5*Y*A*K,.5*G*A.conjugate()*R,S*abs(A)**2*A*A]
  c1,c2=[y2[a]*x-y+.04*t for x,y,t in zip(c1,c2,F)],c1
  R,Q=y3[a]*R-Q+.02*G*A*H,R
  B,C1=y1[a]*B-C1+.08*X*b*A,B
  K,I=y1[a]*K-I+.02*Y*H*A.conjugate(),K
  b,o=y0[a]*b-o+.02*X*abs(A)**2,b
  H,J=y2[a]*H-J+.01*Y*A*A,H
  A,P=y1[a]*A-P,A
  if j in goals:
   t=j//(5*n)
   norm,phi=scale(T,t,L,g)
   Z=mode(H,J,v,w,j)/norm
   terms=[mode(x,y,v,w,j)/norm for x,y in zip(c1,c2)]
   preds={str(k):pair(Z*cmath.exp(1j*k*phi)) for k in (-2,0,1,2)}
   preds['fourth']=pair(Z+sum(terms))
   out.append(dict(n=n,L=L,T=T,t=t,g=g,norm=norm,phi=phi,pred=preds,terms=list(map(pair,terms)),difference=abs(terms[0]-2j*phi*Z)))
 return out
def calculate():
 out=[]
 for n in (8,16,32):
  for L in (4,10):
   for T in (80,160):
    for g in (.016,.048):out+=predict(n,L,T,g)
 for T in (64,128,256):out+=predict(32,5,T,.032)
 return out
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
