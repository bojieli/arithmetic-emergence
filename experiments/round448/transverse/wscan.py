from run import *
import run
def eig(w):
 b,c=blocks(w,j=0,k=1)
 K=mat(b); C=sp.kron(sp.eye(G.n),c);n=K.shape[0]
 es=eigsh(K,k=2,sigma=-.04,return_eigenvectors=False,tol=1e-11)
 A=sp.bmat([[None,sp.eye(n)],[-K,-C]],format='csc')
 L,V=eigs(A,sigma=0,k=6,tol=1e-11)
 i=L.real.argmax()
 print(w,summary(G,run.cur)['J'],np.sort(es),inertia(b),inertia(blocks(w,j=0,k=2)[0]),L[i],la.norm(A@V[:,i]-L[i]*V[:,i]),flush=True)
def root(w):
 return eigsh(mat(blocks(w,j=0,k=1)[0]),k=1,sigma=-.04,return_eigenvectors=False,tol=1e-11)[0]
for w in [.368,.355,.34,.32,.30,.28] if h==.5 and R==90 else [.34]:eig(w)
for lo,hi in [(.34,.368),(.3,.34)]:
 w=brentq(root,lo,hi,xtol=2e-10)
 at(w)
 print('root',R,h,w,summary(G,run.cur)['J'],flush=True)
 eig(w+.0002);eig(w-.0002)
