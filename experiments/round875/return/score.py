import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
t,f=np.loadtxt('forecast.txt').T
def raw(tag,q):
 n=724 if tag=='isolated' else 720
 root=Path('../../round862/reference' if n==724 else '.')
 return np.loadtxt(root/f'{tag}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0]
def clock(tag,q):
 a=raw(tag,q);ref=raw('isolated',q)
 x=a[:,:,3];peak=abs(x).max(0)
 print(tag,q,'peak final pass',peak,x[-1],(peak>.2)&(abs(x[-1])<.02))
 y=np.array([CubicSpline(ref[:,j,6],np.arange(725),extrapolate=False)(a[:,j,6]) for j in range(3)])
 assert np.isfinite(y).all()
 return 1e6*(y-t)
def main():
 b=raw('return','w')[:,1,7]
 area=np.trapezoid(b,t)
 print('incident area',area,'pass',abs(area)<1e-5,'point age',np.trapezoid(b+b*b/2,t)*1e6)
 a,c=[np.array([clock(k,q) for q in ['l','m']]) for k in ['return','inverse']]
 o=(a-c)/2;e=(a+c)/2
 print('odd final',o[:,:,-1],'even final',e[:,:,-1])
 d=o[1]-o[0]
 print('gap actual forecast',d[:,-1],f[-1])
 for i in [540,600]:
  y=np.polyfit(t[i:],d[:,i:].T,1)[0];g=np.polyfit(t[i:],f[i:],1)[0]
  print(i,'rate forecast pass',y,g,abs(y-g)<4,'rms forecast vs zero',np.mean((d[:,i:]-f[i:])**2,1)**.5,np.mean(d[:,i:]**2,1)**.5)
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('pending',e)
