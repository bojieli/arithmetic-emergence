import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def read(k,src=False):
 f=Path('../../round791/uniform/uniform_' if src else 'replay_')
 return np.loadtxt(str(f)+k+'200_.04_720_2.txt').reshape(721,2,3,10)[:,0]
def gap(src,j):
 def age(q):
  ref=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,j,6]
  a=read(({'m':'mw','l':'ww'}[q] if src else q),src)[:,j]

  b=CubicSpline(ref,np.arange(1081),extrapolate=False)(a[:,6])
  assert np.isfinite(b).all()
  return b
 return (age('m')-age('l'))*1e6
def measure(src,j):
 g=gap(src,j)
 y=CubicSpline(t,g)(np.arange(281)+200/.712768189823743)
 y-=y[0]
 s=np.array([np.polyfit(t[a:b+1],y[a:b+1],1)[0] for a,b in [(0,100),(100,200),(200,280)]])
 print('source',src,'R',[28,36,42][j],s,'480–720',np.polyfit(t[480:],g[480:],1)[0])
 return y,s
if __name__=='__main__':
 for j in [1,0,2]:
  a,b=measure(True,j)
  try:
   d=abs(read('w')[:,j,7]-read('w',True)[:,j,7]).max()*1e6
   y,s=measure(False,j)
   rms=np.mean((a-y)**2)**.5
   print('empty error, RMS, pass',d,rms,d<1 and rms<300 and max(abs(s-b))<5)
  except FileNotFoundError:print('pending')
def acceleration(src,q,j):
 a=read(({'m':'mw','l':'ww'}[q] if src else q),src)[480:,j]
 u=a[:,0]-600
 b=np.stack([np.ones(len(u)),u,u*u/2],1)
 X=np.column_stack([b,b*np.cos(2*a[:,6,None]),b*np.sin(2*a[:,6,None])])
 return np.linalg.lstsq(X,a[:,3]-read(q,True)[480:,j,3],rcond=None)[0][2]*1e6
if __name__=='__main__' and Path('replay_w200_.04_720_2.txt').exists():
 grad=abs(read('w')[:,1,9]-read('w',True)[:,1,9]).max()*1e6
 print('gradient error',grad,grad<.1)
 for j in [1,0,2]:
  for q in 'lm':
   if not Path(f'replay_{q}200_.04_720_2.txt').exists():break
   a,b=[acceleration(src,q,j) for src in [True,False]]
   print(j,q,'source replay acceleration',a,b,abs(b/a-1)<.10)
  else:
   d=np.polyfit(t[480:],(gap(False,j)-gap(True,j))[480:],1)[0]
   print('late residual',d,abs(d)<7.579/2)
