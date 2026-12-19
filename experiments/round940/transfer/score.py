import sys
sys.path.insert(0,'../../round939/scale')
from validate import *
def age(q,s,d,k,root):
 iso='863/third' if q=='p' else '860/memory'
 a=np.load(f'../../round{iso}/isolated_{q}200_.04_1080_2.npy')[:,k]
 tag=('w' if q=='l' else q)+s
 b=np.load(root/f'uniform_{tag}{d}_.04_1080_2.npy')[:,k]
 v=CubicSpline(phase(a),np.arange(len(a)),extrapolate=False)(phase(b))
 x=features(b)-CubicSpline(np.arange(len(a)),features(a))(v)
 return np.stack([v-np.arange(len(v)),x[:,sel]@coeff(q)])
def compare(q,s,d,k):
 root=Path('../../round'+dict(w='902/roundtrip',m='920/swap',p='928/matrix')[s])
 z=age(q,s,d,k,root)-age('l',s,d,k,root)
 tag=q+s if s=='p' else 'mixed'
 if s=='w':root=Path('../../round911/transfer')
 p=np.load(root/f'forecast_{tag}_{d}_1.0_0.125.npz')['x'][:,0]
 out=[]
 for lo,hi in [(720,900),(900,1072)]:
  t=np.arange(lo,hi+1)
  w=(t-t[0])*(t[-1]-t)
  u,r=np.polyfit(t,np.stack([z[0],p[1]-p[0]]).T[t],1)[0]*1e6
  b=w@z[1,t]/w.sum()*1e6
  out.append([u,u-r,u-r-b])
  print(k,d,q+s,lo,'raw shape return remaining',np.round([u,b,r,u-b-r],4))
 return out
for k in [1,0]:
 v=[]
 for s,q in [('m','m'),('p','m'),('p','p')]:
  for d in [240,300]:
   try:v.extend(compare(q,s,d,k))
   except FileNotFoundError as ex:print(ex)
 if len(v)==12:
  a,b,c=np.mean(np.array(v)**2,0)**.5
  print('RMS',a,b,c,'pass',c<min(b/2,10))
 if k==1:
  a=[compare('m','w',d,k) for d in [200,240,300]]
  print('known control RMS',np.mean(np.array(a)**2,(0,1))**.5)
