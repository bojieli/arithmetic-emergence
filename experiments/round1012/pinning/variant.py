import sys,subprocess,numpy as np
sys.path.insert(0,'../../round1001/gauge')
from inspectwalk import *
from pathlib import Path
def profile(tag,theta):
 a=np.load(f'../../round494/moving/{tag}.npz')
 w=float(a['w']);A=a['A']
 x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
 lookup=np.searchsorted(i[i<=opp],np.minimum(i,opp))
 X=np.zeros((2,25,5,len(A)))
 for m,l in enumerate(lookup):X[0,m]+=A[:,0,l]
 for j in range(1,5):
  phase=np.exp(1j*j*(4*np.pi*np.arange(5)/5-theta))
  for m,l in enumerate(lookup):
   v=2*phase[:,None]*(A[:,2*j-1,l]+1j*A[:,2*j,l])
   X[0,m]+=v.real;X[1,m]+=j*w*v.imag
 X=X.reshape(2,125,-1);X-=X.mean(1,keepdims=True)
 X+=A[:,0,lookup].mean(1)[None,None,:]*np.array([1.,0.])[:,None,None]
 return X.transpose(0,2,1)
def scan(n,tag,offsets,theta=0,dr=2):
 ids,h,d,D=launch(n,support=100)
 q0=ids.astype('i').tobytes()+D.tobytes()+d.tobytes()+profile(tag,theta).tobytes()
 return np.array([np.frombuffer(subprocess.check_output(['./variant',str(len(d)),str(h),str(round(96/dr)),str(x)]+extra,input=q0),'d').reshape(2,18)[:,:4] for x in offsets])

if __name__=='__main__':
 n=int(sys.argv[1]);mode=sys.argv[2];extra=[] if mode=="restored" else ["coord"]
 for tag in ['pure','mixed','weak']:
  x=np.array([scan(n,tag,[-.4,.4],theta=2*np.pi*k/17) for k in range(17)])
  np.save(f'{mode}_{tag}_{n}.npy',x)
