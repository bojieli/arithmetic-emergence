import sys,numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round943/center')
from demod import demod,c
from estimate import mode
from pathlib import Path
base=Path('../../round969/walk')
t=np.arange(480,681)
def read(folder,law):
 f=folder/f'{law}_p200_.04_720_2'
 a=np.loadtxt(str(f)+'.txt').reshape(721,2,3,10)[:,0,1]
 z=mode(np.load(str(f)+'.npy')[:,1])
 return demod(a[:,3]/c,a[:,6])[0][t],a[:,6],np.unwrap(np.angle(z@z[0].conj()))
rest=read(base,'rest')
def slope(x):return np.polyfit(t,x,1)[0]
def sign(folder,law):
 a=read(folder,law)
 s=slope(a[0]-rest[0])
 pred=-1e6*s*s/(1+np.sqrt(1-s*s))
 return np.r_[s,pred,[1e6*slope(CubicSpline(p,np.arange(721))(v[t])-t) for p,v in zip(rest[1:],a[1:])]]
def measure(folder):
 a,b=[sign(folder,tag) for tag in ['plus','minus']]
 print(folder,'v pred overlap projected',a,b)
 odd=(a-b)/2;even=(a+b)/2
 print('odd',odd,'even',even)
 return odd[0],odd[2:],even[2:]-even[1]
f=measure(base)
h=measure(Path('.'))
print('ratio speed, odd discrepancy, even discrepancy',f[0]/h[0],f[1]-2*h[1],f[2]-4*h[2])
print('passes',abs(f[0]/h[0]-2)<.02,abs(f[1]-2*h[1])<2,abs(f[2]-4*h[2])<2)
