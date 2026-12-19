import numpy as np,glob
for p in sorted(glob.glob('u??.txt')+glob.glob('o??.txt')):
 a=np.loadtxt(p)
 t,y,power,mag=a[:,:4].T
 def first(mask):
  return int(t[mask][0]) if mask.any() else None
 print(p,'E1pct',first(a[:,4]<.99*a[0,4]) if a.shape[1]>4 else None,'pow1pct',first(power<.99*power[0]),'norm100k',first(mag>1e10),'nonfinite',first(~np.isfinite(mag)))
 for h in [150000,250000,350000]:
  i=(t>=30000)&(t<=h)
  if not p.endswith('p.txt'):
   coef=np.polyfit(t[i]/h,y[i],3)
   print(h,coef[-2]/h,'cubic/e',coef[0]/coef[-2],'sqrt6',np.sqrt(abs(6*coef[0]/coef[-2]))/h)
  else:
   print(h,'mean phase late',y[(t>=h-5000)&(t<=h)].mean())
