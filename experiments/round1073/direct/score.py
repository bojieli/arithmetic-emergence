import sys
sys.path.insert(0,'../../round1072/tracker')
from jitter import *
def evaluate(n,q):
 t,y,h,x,v,A,rawx,use,ramp,f=get(n,q)
 file=Path(f).name
 z=np.load(file+'.npy')
 a=np.load(f'../../round{"863/third" if q=="p" else "860/memory"}/isolated_{q}200_.04_1080_2.npy')[:,1]
 err=np.max(abs(z[:,:2]-np.load(f+'.npy')))
 print(n,q,'raw max error',err)
 assert err<1e-6
 def read(i):
  age,H,_=record(a,z[:,i],np.zeros(len(t)),t)
  assert np.min(np.diff(age+.046*H[:,2]))>0
  return np.c_[age-t,age-t+.046*H[:,2]]
 rms=lambda D:np.mean(D[use]**2,axis=0)**.5*100/max(abs(A[use]))
 u=read(1)
 for i in [2,3]:
  l=read(i)
  p=rms(l-A[:,None])
  mismatch=rms(l-u-(v*(rawx-x))[:,None])
  print(i,'raw fixed RMS%',p,'jitter miss%',mismatch,'pass',p[1]<1,mismatch[0]<.3,'late',l[window(len(t)-1)].mean(0)*1e6)
 from run import phase
 grad=(phase(z[:,4])-phase(z[:,2]))*c/.04/np.mean(np.diff(phase(a)))
 print('gradient vs -v',np.corrcoef(-v[use],grad[use])[0,1],np.mean((v[use]+grad[use])**2)**.5)
for n in [945,947,970]:
 for q in 'lmp':
  try:evaluate(n,q)
  except FileNotFoundError:print(n,q,'pending')
