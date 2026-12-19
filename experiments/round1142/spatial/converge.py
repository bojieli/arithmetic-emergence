from packet import sample
import sys,numpy as np
k2='--k2' in sys.argv
m=np.sqrt((2-2*np.cos((4 if k2 else 2)*np.pi/5))/8)
width=140/(1+np.sqrt(5)) if k2 else 70
for h,dt in [(1.,.05),(.5,.05) if k2 else (1.,.025)]:
 for v in [0.,.5]:
  prior=np.load(f'packet-{h}-{dt}-{v}.npy')
  for n in [1500,2000]:
   x=sample(v,h,dt,n=int(1200/h),N=n,width=width,m=m)[1]
   print(h,dt,v,n,'max phase change, max relative change',abs(np.angle(prior/x)).max(),abs(prior/x-1).max(),flush=True)
   prior=x
  np.save(f'fine-{h}-{dt}-{v}.npy',x)
