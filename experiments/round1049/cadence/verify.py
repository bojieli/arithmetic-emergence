import sys
sys.path.insert(0,'../../round1045/phase')
from phase import *
def load():
 X=[]
 for law in ['rest','plus','minus']:
  name=law+'_m200_.04_960_2.npy'
  f=np.load(name)
  assert f.shape==(4801,2,125)
  diff=abs(f[::5]-np.load('../../round998/arithreturn/'+name)).max()
  print(law,'integer field max difference',diff)
  assert diff<1e-8
  X.append(f[:,1].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5)
 return np.array(X)
def score(X):
 for omit in [False,True]:
  print('omit last',omit)
  results={}
  for k in [5,1,2,3,4,10,15,20]:
   t=np.arange(0,4801,k)/5
   p=np.array([components(z[::k])[0] for z in X])
   d=np.array([age(x,p[0],t)[:,:3] for x in p[1:]])
   ix=np.arange(880,961-int(omit))
   a=pair(CubicSpline(t,d,axis=1)(ix).mean(1))*1e6
   results[k]=a
   base=results[5][0]
   pred=np.sinc(.78918369*k/(5*np.pi))/np.sinc(.78918369/np.pi)
   print(k/5,'odd and even',a,'residual vs ratio',a[0,2]/base[2]-pred)
  print('passes',abs(results[1][0,1]-base[1])<10,abs(results[1][0,2]/base[2])>1.05)
if __name__=='__main__':score(load())
