import numpy as np
from scipy.interpolate import CubicSpline
t=np.arange(721)
def slopes(y):
 a=CubicSpline(t,y)(np.arange(281)+200/.712768189823743)
 return np.array([np.polyfit(t[l:h+1],a[l:h+1],1)[0] for l,h in [(0,100),(100,200),(200,280)]]+[np.polyfit(t[480:],y[480:],1)[0]])
def prediction():
 Y=[]
 for j in range(5):
  r=np.load(f'shift{j}.npz')['R']
  Y.append((r[1,0]-r[0,0])*1e6)
 return np.array(Y)
if __name__=='__main__':
 from init import data
 ids,d,_=data('uniform')
 perm=np.roll(np.arange(125).reshape(25,5),1,axis=1).ravel()
 assert np.array_equal(np.sort(perm[ids],1),np.sort(ids[perm],1)) and np.all(d==d[:,perm])
 a=prediction()
 assert abs(a[:,0]-a[0,0]).max()<1e-9
 print('scalar',slopes(a[0,0]))
 print('full',np.array([slopes(y) for y in a[:,1]]))
 print('mean vs scalar',abs(a[:,1].mean(0)-a[0,0]).max())
