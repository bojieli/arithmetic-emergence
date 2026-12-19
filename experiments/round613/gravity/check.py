from pathlib import Path
import numpy as np,sys
from scipy.integrate import simpson
sys.path.insert(0,'../../round600/abelian')
from bands import make,spectrum
M,C=make(1)
h1,h2=spectrum(np.sqrt)[1:]
k=np.array([0,min(h1),min(h2),min(h2),min(h1)])
D=np.fft.ifft(np.fft.fft(np.eye(5))*k).real
L=np.tile(np.eye(5),(25,1))
print(k,np.sqrt(k),D[0])
rng=np.random.default_rng(613)
x=rng.normal(size=5)
print('linear closure',abs(C@L-L@D).max(),'nonlinear closure',abs((L@x)*(C@((L@x)**2))-L@(x*(D@(x*x)))).max(),'native failure',abs(M@L-L@D).max())
np.savetxt('D.txt',D)
def check(tag):
 f=Path('../../round609/commuting')/(tag+'_uniform.bin')
 X,P=np.fromfile(f).reshape(4,125,-1)[:2]
 print('uniformity',tag,np.max(abs(X-X[:5].repeat(1,axis=0)[np.arange(125)%5])),np.max(abs(P-P[np.arange(125)%5])))
 x,p=X[:5].T.copy(),P[:5].T.copy(); r=np.arange(len(x))*.25
 g=(2+x)*x
 a=np.gradient(x,.25,axis=0,edge_order=2)
 e=(.5*(p*p+a*a)+.125*g*(g@D)).mean(1)
 tail=-r*x.mean(1)
 A=tail[480:721].mean()
 for i,j in [(80,120),(120,180),(180,200),(280,380),(390,400)]:
    sl=slice(i*4,j*4+1)
    print(i,j,'tail',tail[sl].mean(),np.ptp(tail[sl]),'counter spread',np.max(np.ptp(x[sl],axis=1)))
 E=simpson(e*r*r,x=r)*4*np.pi+2*np.pi*tail[-1]**2/r[-1]
 w=np.load(f.parent/(tag+'_uniform_4_500.npz'))['w']
 print('w charge mass E/4pi−A',w,A,E,E/(4*np.pi)-A)
 np.savez_compressed(tag+'.npz',r=r,X=x,P=p,A=A,w=w)
for tag in ['pure','weak','mixed']:check(tag)
