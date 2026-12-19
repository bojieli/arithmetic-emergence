import numpy as np
from scipy.interpolate import CubicSpline,make_interp_spline
t=np.arange(721)
c=.712768189823743
T=720
exec('def mode'+open('run.py').read().split('def mode')[1].split('R=np.array')[0])
def shift(y):
 g=CubicSpline(t,y)(np.arange(281)+200/c)*1e6
 return g-g[0]
rms=lambda x: np.sqrt(np.mean(x*x))
for h in (2.,1.,.5):
 q=np.load(f'curvesprobe{h}.npz')
 b=q['b']
 eta=CubicSpline(t,b).antiderivative()(t)
 A=np.load("half.npy") if h==.5 else np.load(f'pilot{h}_{h/8}.npz')['A']
 x=q['R'][1]-q['R'][0]
 print('step',h,'direct - curvature',rms(shift(x[0]-x[1])))
 for k in [7,13,17]:
  D=make_interp_spline(t,A,k=k)(t,1)
  r=[age(a,a*b[:,None]+u*eta[:,None]) for a,u in zip(A.transpose(1,0,2),D.transpose(1,0,2))]
  s=shift(r[1]-r[0]);err=shift(x[0]-x[1])-s
  print(k,'pure sampled clock difference',rms(s),'identity error',rms(err))
