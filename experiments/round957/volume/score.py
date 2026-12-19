from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round943/center')
from demod import demod,c
def center(vol,R,width,axis=.25):
 rho=2*np.arange(25)[None,:,None]
 z=.4*np.arange(-120,121)[None,None,:]
 w=vol*np.where(rho==0,axis,rho)
 x=np.zeros((len(vol),1,1))
 for _ in range(6):
  m=w*np.clip(.5+(R-np.sqrt((z-x)**2+rho**2))/width,0,1)
  x=(z*m).sum((1,2),keepdims=True)/m.sum((1,2),keepdims=True)
 return x.ravel()
def measure(law,q):
 f=f'{law}_{q}200_.04_720_2'
 orig=Path('../../round945/impulse')/(f+'.txt')
 rec=np.loadtxt(f+'.txt')
 assert orig.is_file()
 err=np.max(abs(rec-np.loadtxt(orig)))
 print(law,q,'repeat maximum error',err)
 assert err<1e-8
 rec=rec.reshape(721,2,3,10)[:,0,1]
 v=np.load(f+'.vol.npy')
 assert v.shape==(721,25,241)
 t=np.arange(480,681)
 def speed(x):
  return np.polyfit(t,demod(x/c,rec[:,6])[0][t],1)[0]
 return np.array([speed(rec[:,3])]+[speed(center(v,*args)) for args in [(36,2),(28,2),(42,2),(36,4),(36,2,0)]])
if __name__=='__main__':
 z=np.arange(-120,121)[None,None,:]*.4
 r=np.arange(25)[None,:,None]*2
 a=np.array([0.,-.6,.8,2.4])
 test=np.exp(-((z-a[:,None,None])**2+r**2)/100)
 np.testing.assert_allclose(center(test,36,2),a,atol=1e-5)
 print('translation control passed')
 for law,e in [('low',.004),('high',.008)]:
  try:x=np.stack([measure(law,q) for q in 'lmp'])/e
  except FileNotFoundError:continue
  s=np.ptp(x,0)
  print('axial volume R28 R42 width4 noaxis',x,'spread',s,'pass',s[1]<min(.01,s[0]))
