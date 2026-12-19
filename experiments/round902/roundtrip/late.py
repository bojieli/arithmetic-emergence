from score import *
for d in z['D']:
 y=residual(d)
 a=np.load(f'../../round911/transfer/forecast_mixed_{d}_1.0_0.125.npz')['x']
 p=CubicSpline(t,(a[0,0]-a[1,0])*1e6)
 for lo,hi in [(720,900),(900,1072),(2*d/c+160,1072)]:
  v=np.arange(lo,hi+1e-6)
  e=y(v)[:,1];f=p(v)
  print(d,round(lo),hi,'original dipole remaining',np.polyfit(v,np.c_[e,f,e-f],1)[0],'RMS anchored',np.mean((np.array([e-e[0],e-f-e[0]+f[0]]))**2,1)**.5)
