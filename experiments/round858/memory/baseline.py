from analyze import *
for z,q in zip(load('fold_*_2.0_0.125_8640_10000_145'),tags):
 t=np.arange(len(z['R']))
 a=z['A'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 u=z['Y'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 def smooth(x,d=0): return savgol_filter(x,201,3,deriv=d)
 v=z['power']
 D=smooth(np.sum((a.conj()*u).real,1)/v)
 r=smooth(z['R'],1)
 m=smooth(z['phase'],1)
 H=smooth(v)
 for k in [1800,4320,8640]:
  tr=slice(720,k-180);te=slice(max(720,min(k,4320)),8460)
  slope=np.polyfit(H[tr],m[tr],1)[0]/m[tr].mean()*1e6
  proj=slope*D[te]
  print(q,k,'isolated corr, coefficient, true tangent coefficient, error rms ratio',np.corrcoef(H[tr],m[tr])[0,1],slope,np.polyfit(D[te],r[te],1)[0],rms(proj-r[te])/rms(r[te]))
