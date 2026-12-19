import sys,numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round943/center')
from demod import demod,c
from point import predict
def phase(a):
 z=a.reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)
 return np.r_[0,np.angle((z[1:]*z[:-1].conj()).sum(1))].cumsum()
def measure(law,q,j):
 iso='863/third' if q=='p' else '860/memory'
 ref=f'../../round{iso}/isolated_{q}200_.04_1080_2'
 f=f'{law}_{q}200_.04_960_2'
 if j==3:
  a,b=[phase(np.load(k+'.npy')[:,0]) for k in (f,ref)]
  r=[]
 else:
  rec,b=[np.loadtxt(k+'.txt').reshape(-1,2,3,10)[:,0,j] for k in (f,ref)]
  a,b=rec[:,6],b[:,6]
  x=demod(rec[:,3]/c,a,65,1,2)[0]
  r=[x[450],x[-1],np.polyfit(np.arange(800,961),x[800:],1)[0]]
 assert len(a)==961
 age=CubicSpline(b,np.arange(len(b)),extrapolate=False)(a)-np.arange(len(a))
 return r+[1e6*age[880:].mean()]
for law,e in [('low',.004),('high',.008)]:
 pred=predict(e,1)
 for j in [1,0,2,3]:
  try:m=np.array([measure(law,q,j) for q in 'lmp'])
  except FileNotFoundError:continue
  g=m[:,-1]/pred[-1]
  print(law,j,m,'age ratios',g,'timing',max(abs(g-1))<.15 and np.ptp(g)<.1)
  if j!=3:print('motion',max(abs(m[:,0]/pred[0]-1))<.05 and max(abs(m[:,1]))<.03 and max(abs(m[:,2]))<.00005)
