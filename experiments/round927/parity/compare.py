import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
c=.712768189823743
def phase(p,j):
 return np.loadtxt(p).reshape(-1,2,3,10)[:,0,j,6]
def age(D,q,j,folder,prefix,T):
 ref=phase(f'../../round{"863/third" if q=="p" else "860/memory"}/isolated_{q}200_.04_1080_2.txt',j)
 x=phase(f'../../round{folder}/{prefix}_{"w" if q=="l" else q}w{D}_.04_{T}_2.txt',j)
 return CubicSpline(ref,np.arange(len(ref)),extrapolate=False)(x)
def change(D,q,j,r):
 def diff(k):
  folder='910/parity' if D==200 else '912/return'
  if r>0:folder='905/third' if k=='p' else '904/control' if r==24 else '903/feedback'
  a=age(D,k,j,folder,r,720 if D==200 else 1020)
  b=age(D,k,j,'840/source' if D==200 and q=='m' else '791/uniform' if D==200 else '902/roundtrip','full' if D==200 and q=='m' else 'uniform',720 if D==200 else 1080)
  return a-b[:len(a)]
 return (diff(q)-diff('l'))*1e6
def model(D,q,r):
 tag,head=('mixed','mask') if q=='m' else ('pure','pure')
 def one(f):
  x=np.load(f)['x']
  return (x[1,0]-x[0,0])*1e6
 b=one(f'{head}{abs(r)}_0_0_{D}_1.0_0.125.npz')
 a=one(f'../../round906/scatter/forecast_{D}_1.0_0.125.npz') if q=='m' else one('pure-10_0_0_200_1.0_0.125.npz')
 m=b-a
 if r<0:return m,np.zeros_like(m)
 def dip(k):return one(f'../../round923/mask/{k}forecast_{tag}_200_1.0_0.125.npz')
 return m,dip(r)-dip(-10)
for q,d,rs in [('m',200,[24,48,80,-48]),('p',200,[24,48,80]),('m',240,[-48]),('m',300,[-48])]:
 print('tag D R start measured36 even odd sum residual measured28 measured42 RMS36')
 for r in rs:
  m,o=model(d,q,r)
  try:y=[change(d,q,j,r) for j in [1,0,2]]
  except FileNotFoundError:y=[np.full(721 if d==200 else 1021,np.nan)]*3
  a=np.array([*y,m[:len(y[0])],o[:len(y[0])]]).T
  for u in ([np.arange(480,721),np.arange(600,721)] if d==200 else [np.arange(-160,-39)+2*d/c,np.arange(40,161)+2*d/c]):
   if not np.isfinite(a).all():
    a[:,:3]=0
    missing=True
   else: missing=False
   v=CubicSpline(np.arange(len(a)),a)(u)
   b,c1,c2,e,p=np.polyfit(u,v,1)[0]
   if missing or not np.isfinite(y[0][0]):print(q,d,r,round(u[0]),'pending',e,p,e+p);continue
   print(q,d,r,round(u[0]),*np.round([b,e,p,e+p,b-e-p,c1,c2,np.mean((v[:,0]-v[:,3]-v[:,4])**2)**.5],6))
