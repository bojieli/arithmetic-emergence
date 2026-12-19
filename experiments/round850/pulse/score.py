from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
def read(q,tag='pulse'):
 p=Path(dict(pulse='.',fast='../../round848/front',uniform='../../round791/uniform')[tag])
 a=np.loadtxt(p/f'{tag}_{q}200_.04_720_2.txt').reshape(721,2,3,10)
 assert np.all(a[:,0,:,2]==[28,36,42])
 return a[:,0]
t=np.arange(721)
def main():
 b=read('w')[:,1,7]
 p=[read(q) for q in ['l','m']]
 peak=np.max(abs(b[540:]))*1e6
 print('peak ppm',peak,'minimum',b.min())
 for q,a in zip(['l','m'],p):
  print(q,'prefix max center and phase',np.max(abs((a-read(q,'fast'))[:241,:, [3,6]]),axis=(0,1)))
 def age(q,a):
  x=read(q,'uniform')
  return np.array([CubicSpline(x[:,i,6],t,extrapolate=False)(a[:,i,6]) for i in range(3)])
 z=(age('m',p[1])-age('l',p[0]))*1e6
 assert np.isfinite(z).all()
 for l in [540,600]:
  r=np.polyfit(t[l:],z[:,l:].T,1)[0]
  print(l,'rates',r,'pass',peak<1 and abs(r[1])>5 and np.ptp(r)<1,'final age',z[:,-1])
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('pending',e)
