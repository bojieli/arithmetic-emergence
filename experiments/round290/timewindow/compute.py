import numpy as np,math,json
from pathlib import Path
K0=.20890894205034952
def block(d,name,exact):
 x,y,w={
 'rest':(0,0,0),'smooth':(.37/d,-.16/d,.21/d),'alias':(0,2*np.pi/5,0),
 'high':(0,0,np.pi/5),'blind':(0,np.pi,0)
 }[name]
 M=np.zeros((25,25),complex)
 for i in range(25):
  j,z=divmod(i,5)
  for sign in (-1,1):
   M[i,(i+5*sign)%25]+=np.exp(1j*x*((j+sign)//5))
   M[i,5*j+(z+sign*j)%5]+=np.exp(1j*y*sign)
 assert np.max(abs(M-M.T.conj()))<1.e-14
 L,V=np.linalg.eigh(M)
 K=K0/d**2;H=1+K0-K
 energy=K*(6-2*math.cos(w)-L)+H*(6-2*(math.cos(x)+math.cos(5*y)+math.cos(5*w)))
 a,b=[.04*(-.8+.2*math.log(v)) for v in (84.79318771573914,35.209983648649875)]
 if exact:b=-a/(1+a)
 g=np.asarray([2+a,2+b,2+b,2+a])[:,None,None]-.04*energy[None,:,None]
 T=6*d*d
 U=np.zeros((T,25,2))
 U[0,:,0]=U[1,:,1]=1.
 for i in range(1,T-1):
  U[i+1]=g[i%4]*U[i]-U[i-1]
 return V,U
def score(V,U,T,mask):
 Q=np.linalg.qr(U[:T].transpose(1,0,2))[0].transpose(1,0,2).reshape(T,50)
 _,R=np.linalg.qr(Q)
 i=[5*j+z for j in range(5) for z in mask]
 P=V[i,:].repeat(2,axis=1)
 def svd(B):
  A=(B[:,None,:]*P[None,:,:]).reshape(-1,50)
  return np.linalg.svd(A,compute_uv=False)[-1]
 S=svd(R)
 test=abs(svd(Q)-S) if T<=96 else 0.
 assert test<2.e-12
 return dict(sigma=float(S),cross=float(test))
out={}
for d in (1,2,4,8,16,32,64):
 for name in ('rest','smooth','alias','high','blind'):
  for exact in (0,1):
   V,U=block(d,name,exact)
   for mask in [(0,1,2),(0,1,3)]:
    for p in (0,1,2):
     tag=f'{d}/{name}/{exact}/{mask[-1]}/{p}'
     out[tag]=score(V,U,6*d**p,mask)
 print(d,flush=True)
Path('raw.json').write_text(json.dumps(out,indent=1))
