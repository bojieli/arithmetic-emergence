import numpy as np
from scipy.interpolate import CubicSpline
t=np.arange(721)
def age(tag,q):
 def phase(k):
  f=k+'_'+q+'200_.04_724_2'
  d=np.loadtxt(f+'.txt').reshape(725,2,3,10)[:,0]
  assert abs(d[:,:,3]).max()<.0001
  x=np.load(f+'.npy')[:,0].reshape(725,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
  p=np.r_[0,np.angle((x[1:]*x[:-1].conj()).sum(1))].cumsum()
  return np.vstack([d[:,:,6].T,p])
 y=np.array([CubicSpline(r,np.arange(725),extrapolate=False)(v[:721]) for r,v in zip(phase('isolated'),phase(tag))])
 assert np.isfinite(y).all()
 print(q,tag,'fixed age difference',abs(y[1]-y[-1]).max())
 return (y-t)*1e6
def main():
 odd=[]
 for q,e in [('l',29.50277),('m',106.27881)]:
  a,b=[age(k,q) for k in ['pair','inverse']]
  m=((a+b)/2)[:,540:].mean(1)
  print(q,'even',m,(m>0)&(abs(m-e)<20))
  odd.append((a-b)/2)
 for i,k in [(540,16.695493),(600,8.649424)]:
  v=np.polyfit(t[i:],(odd[1]-odd[0])[:,i:].T,1)[0]
  print(i,v,v-k,abs(v-k)<1)
if __name__=='__main__':main()
