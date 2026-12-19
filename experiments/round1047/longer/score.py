import numpy as np
for q,prev in zip(['l','m','p','414'],[103.693,139.942,32.270,78.082]):
 values=[]
 for w in [1440,2880]:
  z=[np.load(f'{q}_{w}_{s}.npz') for s in [1,-1]]
  e=np.stack([x['e'] for x in z])*1e6
  assert abs(np.trapezoid(z[0]['b'])-.35611875)<1e-10
  t=np.arange(e.shape[1]); a=e[:,abs(t-1820)<=w/2]
  rms=np.mean(a*a,(0,1))**.5
  values.append(rms[1])
  print(q,w,rms,e[:,1820+w//2+209:1820+w//2+290].mean(1).ravel())
 r,s=values
 print(q,'earlier',prev,'delta',s-r,'delay',r-prev,'passes',s<r,r-s>abs(r-prev))
