from pathlib import Path
import numpy as np
refs={160:[9.0588183e-5,6.7827044e-5],128:[.00013854316,.00010103216]}
plus={160:[9.0688846e-5,6.7370889e-5],128:[.00013761544,.00010138113]}
for D in refs:
 for sign in (1,-1):
  if not Path(f't{D}_1_{sign}.json').exists():continue
  a,b,c=[np.loadtxt(f't{D}_{r}_{l}.dat') for r,l in [(1,0),(0,sign),(1,sign)]]
  assert all(z.shape==(D+129,65) and np.isfinite(z).all() for z in [a,b,c])
  h=c[:,0]-D;m=h>=48;E=np.array([a[0,17],b[0,17]])
  print('D, left sign, energies, peak fractional drift',D,sign,*E,max(np.max(abs(z[:,17]/z[0,17]-1)) for z in (a,b,c)))
  assert np.max(abs(E/np.array([29.283989,21.679108])-1))<.001
  for k in [5,7,1,3]:
   acc=[]
   for j in [0,1]:
    i=k+8*j
    ref=(a[:,i+1]+b[:,i+1])/(a[:,i]+b[:,i])
    x=(1-2*j)*(ref-c[:,i+1]/c[:,i])
    g=2*np.polyfit(h[m],x[m],2)[0];acc.append(g)
    target=refs[D][1-j]
    print(k,j+1,'inward, ratio, ratio to positive, shift, early, retained',g,g/target,g/plus[D][1-j],x[-1],abs(x[h<=-64]).max(),c[-1,i]/c[0,i])
   F=E*acc
   print(k,'imbalance / mean',abs(F[0]-F[1])/F.mean())
  for j in [0,1]:
   idx=20+j
   v=(2*j-1)*(c[:,idx]-a[:,idx]-b[:,idx])/E[j]
   print('momentum',j+1,np.polyfit(h[m],v[m],1)[0])
