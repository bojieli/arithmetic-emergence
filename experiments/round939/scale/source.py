from validate import *
for d in [200,240,300]:
 for k in [0,1]:
  y=[]
  for q in 'lm':
   a=np.load(f'../../round860/memory/isolated_{q}200_.04_1080_2.npy')[:,k]
   b=np.load(f'../../round902/roundtrip/uniform_{"ww" if q=="l" else "mw"}{d}_.04_1080_2.npy')[:,k]
   v=CubicSpline(phase(a),np.arange(len(a)),extrapolate=False)(phase(b))
   x=features(b)-CubicSpline(np.arange(len(a)),features(a))(v)
   y.append(np.stack([v-np.arange(len(v)),x[:,sel]@coeff(q)]))
  z=y[1]-y[0]
  p=np.load(f'../../round911/transfer/forecast_mixed_{d}_1.0_0.125.npz')['x'][:,0]
  for lo,hi in [(480,720),(720,900),(900,1072)]:
   t=np.arange(lo,hi+1)
   w=(t-t[0])*(t[-1]-t)
   u,r=np.polyfit(t,np.stack([z[0],p[1]-p[0]]).T[t],1)[0]*1e6
   b=w@z[1,t]/w.sum()*1e6
   print(d,k,lo,'original memory corrected return remaining',np.round([u,b,u-b,r,u-b-r],4))
