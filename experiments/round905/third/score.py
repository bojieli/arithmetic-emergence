import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def age(R,q,j):
 k={'m':'mw','p':'pw','l':'ww'}[q]
 d='.' if q=='p' else '../../round904/control' if R==24 else '../../round903/feedback'
 p=Path(d)/str(R) if R else Path('../../round791/uniform/uniform')
 a=np.loadtxt(str(p)+f'_{k}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,j,6]
 d='../../round863/third' if q=='p' else '../../round860/memory'
 b=np.loadtxt(Path(d)/f'isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,j,6]
 y=CubicSpline(b,np.arange(1081),extrapolate=False)(a)
 assert np.isfinite(y).all()
 return (y-t)*1e6
def rate(y,l):return np.polyfit(t[l:],y[l:],1)[0]
for j in [1,0,2]:
 base=age(0,'p',j)-age(0,'l',j)
 for R in [24,48,80]:
  try:w,m,p=[age(R,q,j) for q in 'lmp']
  except FileNotFoundError:print(R,'pending');continue
  v=CubicSpline(t,p-w-base)(200/.712768189823743+np.arange(201))
  a=rate(p-w,480)
  print([28,36,42][j],R,'early RMS',np.mean((v-v[0])**2)**.5,'late PW original split PM',rate(base,480),a,rate(p-m,480),'pass',abs(a-39.040)<7.426/2)
