from matrix import *
p=2*pi/5;g=.032
def setup(n,law):
 k=K0/n**2
 out=[]
 for i in (1,2):
  t=i*p*.2/n
  z=axial(t,k,W-k);E=z if not law else 4*k*(.8*sin(t/2)**2+.2*sin(2*t)**2)
  theta,lag,_=matrix(z);out.append([z,E,theta,lag])
 return out
def amp(T):return 4/(g*beta*W*p*p*T*T)
def scale(T,t):
 B=g*beta*W*amp(T)**2*p*p*t*t/4;H=1.5*B/(c*p*t)
 return B,H,beta/alpha*g*c*p*B*t/3
def mode(a,b,theta,z,j):
 return (b-z.conjugate()*a)*cmath.exp(1j*theta*(j//4))/(z-z.conjugate())
def predict(n,law,T):
 (l,f,u,z),(m,h,v,w)=setup(n,law)
 X=g*f*D(l)**2;Y=g*(2*f+h)*D(l)**2*D(m)
 A=amp(T);P=A*z;b=r=0.;H=J=B=C1=K=I=0j
 y1=[2+.04*(x-l) for x in fp];y2=[2+.04*(x-m) for x in fp];y0=[2+.04*x for x in fp]
 goals=(5*n*T//2,5*n*T);out=[]
 for j in range(1,5*n*T+1):
  a=(j-1)%4
  B,C1=y1[a]*B-C1+.08*X*b*A,B
  K,I=y1[a]*K-I+.02*Y*H*A.conjugate(),K
  b,r=y0[a]*b-r+.02*X*abs(A)**2,b
  H,J=y2[a]*H-J+.01*Y*A*A,H
  A,P=y1[a]*A-P,A
  if j in goals:
   t=j//(5*n)
   Z=mode(H,J,v,w,j)
   d=mode(B,C1,u,z,j).imag/amp(T);e=mode(K,I,u,z,j).imag/amp(T)
   out.append(dict(n=n,law=law,T=T,t=t,scale=scale(T,t),B=b,H=[Z.real,Z.imag],phase=d+e,meanpart=d,harmonic=e))
 return out
def calculate():
 out=[]
 for n in (1,4,16,32,256):
  for law in (0,1):
   for T in (64,128,256):out+=predict(n,law,T)
 return out
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
