import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def read(k,src=False):
 f=Path('../../round791/uniform/uniform_' if src else 'replay_')
 return np.loadtxt(str(f)+k+'200_.04_720_2.txt').reshape(721,2,3,10)[:,0]
def gap(src,j):
 def age(q):
  ref=read(q,True)[:,j,6]
  a=read(({'m':'mw','l':'ww'}[q] if src else q),src)[:,j]
  if not src:assert abs(a[:,3]).max()<.0001
  b=CubicSpline(ref,t,extrapolate=False)(a[:,6])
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
