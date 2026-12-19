from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
t=np.arange(721)
def read(p,tag,q,n=720):
 x=np.loadtxt(Path(p)/f'{tag}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)
 assert np.all(x[:,0,:,2]==[28,36,42])
 return x[:,0,:,6]
def age(tag,q):
 p,n=('../../round863/third',1080) if q=='p' else ('../../round862/reference',724)
 prev=read('../../round791/uniform','uniform',q)
 raw=read(p,'isolated',q,n)
 assert abs(raw[:721]-prev).max()<1e-7
 y=read('.',tag,q)
 v=np.array([CubicSpline(raw[:,j],np.arange(n+1),extrapolate=False)(y[:,j]) for j in range(3)])
 assert np.isfinite(v).all()
 return (v-t)*1e6
def slope(z,i):return np.polyfit(t[i:],z[...,i:].T,1)[0]
def main():
 a,b=[age(s,'l') for s in ['echo','opposite']]
 for q,k in [('m',4),('p',5)]:
  x=age('echo',q)-a;y=age('opposite',q)-b
  g=np.loadtxt('null.txt')[:,k]
  for i in [540,600]:
   odd=(x-y)/2;err=slope(odd,i)-slope(g,i)
   print(q,i,'signs',slope(x,i),slope(y,i),'odd even',slope(odd,i),slope((x+y)/2,i),'forecast',slope(g,i),'pass',abs(err)<(2 if i==540 else 3),'age RMS',np.mean((odd[:,i:]-g[i:])**2,1)**.5)
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('pending',e)
