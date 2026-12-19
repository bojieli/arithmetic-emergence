from source import *
from poles import inv
sys.path.insert(0,'../../round482/ybranch')
import candidate
exec(Path('../../round666/window/weaklimit.py').read_text().split('for h in ')[0])
m=np.sqrt(np.linalg.eigvalsh(M(1))[0]);b=np.sqrt(np.linalg.eigvalsh(M(2))[15])
u=candidate.U@candidate.c
u=u/np.linalg.norm(u)*5
D=m*m+.5*b*b
v=abs(u)**2
C=-v+1-2*m*m*np.linalg.pinv(M(0))@v
H=np.diag(M(0)@(v+C))+np.diag(C)@M(2)+M(2)@np.diag(C)
for j,t in [(1,u.conj()),(3,u)]:
 A=np.diag(t)
 K=M(j)
 H+=A.conj().T@K@A
 J=m*m*A+K@A+A@M(2)
 H-=J.conj().T@np.linalg.solve(K-(b+(j-2)*m)**2*np.eye(25),J)
e,V=np.linalg.eigh(M(2));V=V[:,abs(e-b*b)<1e-8]
p,B=np.linalg.eigh(V.conj().T@V[inv])
V=V@B[:,p>0]
T=V.conj().T@H@V
assert np.max(abs(T-T.conj().T))<1e-9
eig,U=np.linalg.eigh(T);U=V@U
s=np.abs(U.conj().T@u**2)/5
chi=5*s/np.linalg.norm(u**2)
print('m,b',m,b,'T',eig,'s',s,'chi',chi)
h=.005
r=np.arange(h,40,h)
F,_,Y,_=sol.sol(r)
E,Q=eigh_tridiagonal(2/h**2-(b/m)**2*Y,-np.ones(len(Y)-1)/h**2,select='i',select_range=(0,0))
lam=-E[0]*m/b
q=Q[:,0]
coef=-eig*np.sum(F**2*q**2)/(2*b*m*m)
print('lam',lam,'splitting',coef-coef[0])
for w in [.407,.412,.413,.414,.415,.4154]:
 delta=m-w
 scale=np.sqrt(2*m*delta)
 k=2*w-b+lam*delta
 B=D*(delta/m)**2*s*np.sum(F**2*q*np.sin(k*r/scale))*h/(k*scale)
 gamma=k*B**2/(2*b*h/scale)
 print(w,'Ω',k,'predicted γ0',gamma)
