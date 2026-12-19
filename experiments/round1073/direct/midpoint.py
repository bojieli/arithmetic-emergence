import sys
sys.path.insert(0,'../../round1072/tracker')
from jitter import *
for q in 'lmp':
 z=np.load(f'high_{q}200_.04_960_2.npy')
 a=np.load(f'../../round{"863/third" if q=="p" else "860/memory"}/isolated_{q}200_.04_1080_2.npy')[:,1]
 for i in [1,2,3]:
  _,H,E=record(a,z[:,i],np.zeros(len(z)),np.arange(len(z)))
  r=np.c_[E,H[:,2]]*1e6
  X=r-r[450]-[5473.272976,0]
  B=X[[864,903]]
  weight=B[0,1]/(B[0,1]-B[1,1])
  print(q,i,'second excess mean',X[880:].mean(0)@[1,.046],'weight',weight,'combined',(1-weight)*B[0,0]+weight*B[1,0],'opposite',0<=weight<=1)
