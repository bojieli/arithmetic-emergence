from pathlib import Path
import numpy as np,csv
import itertools
ref=8.307717377497502e-05
D={}
for k in range(4):
 for row in Path(f'lane{k}.txt').read_text().splitlines():
  s,d,b,*v=row.split()
  D.setdefault((s,int(d),int(b)),[]).append(list(map(float,v)))
assert len(D)==90
for key in D:
 a=np.array(D[key]);D[key]=a
 if len(a)!=401 or not np.isfinite(a).all():print('invalid',key);continue
 assert np.array_equal(a[:,0],np.arange(401)*100)
with open('scores.csv','w') as f:
 wr=csv.writer(f);wr.writerow('mode d b window floor write correct opposite erase median_j p05_j median_intensity median_neutral E0 Etot E100'.split())
 for (s,d,b),a in sorted(D.items()):
  if len(a)!=401 or not np.isfinite(a).all():continue
  for lo in (0,30000):
   z=a[(a[:,0]>=lo)&(a[:,0]<=lo+10000)]
   J=b*z[:,1]/ref
   for label,cut in [('fixed',.1),('low',.01),('high',.5),('sign',0),('relative',.1*abs(a[0,1])/ref)]:
    wr.writerow([s,d,b,lo,label,int(b*a[0,1]/ref>cut),sum(J>cut),sum(J< -cut),sum(abs(J)<=cut),*['%.7g'%x for x in [np.median(J),np.quantile(J,.05),np.median(z[:,2])/ref,np.median(z[:,3]),a[0,4],np.median(z[::10,4])/a[0,4],np.median(z[::10,5])/a[0,4]]]])
for mode in ('peak','linear','rms','random','norm','narrow','space','time','wide'):
 print(mode,'d writeMin  early% late% wrong% medJ minJ5 medE100 mdE maxPositiveEnergyStep')
 for d in range(1,6):
  z=[D[mode,d,b] for b in [1,-1]]
  if any(len(a)!=401 or not np.isfinite(a).all() for a in z):continue
  J=np.array([a[:,1]*b/ref for a,b in zip(z,[1,-1])]);L=J[:,-101:]
  E=np.array([a[::10,4]/a[0,4] for a in z])
  print(d,*['%.5g'%u for u in [J[:,0].min(),100*(J[:,:101]>.1).mean(1).min(),100*(L>.1).mean(1).min(),100*(L<-.1).mean(1).max(),np.median(L),np.quantile(L,.05,axis=1).min(),np.median([a[-101::10,5]/a[0,4] for a in z]),np.median(E[:,-11:]),np.diff(E).max()]])
