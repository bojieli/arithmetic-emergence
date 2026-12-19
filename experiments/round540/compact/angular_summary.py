import numpy as np
from pathlib import Path
from run import name
def norm(x):return np.sqrt(np.mean(abs(x)**2))
for D in [260,300]:
 root=Path('.' if D==260 else 'far'); files=root/'data'
 print('D',D)
 for k,f in [('mirror','full'),('cut','taper')]:
  a=[];p=[]
  for j in (0,1,2,-2,-1):
   x=np.load(files/f'w_b_{D}_{j}_{k}_2_0.05_1100.npz')
   q=np.load(('../tide/' if D==260 else '../far/')+f'{f}_102_{j%5}.npz')['s'][x['t']]
   a.append(x['boost_64_2']/x['boost_64_0']);p.append(q[:,:,1]/q[:,:,0])
  a=np.array(a);p=np.array(p)
  for r in (slice(2),2):
   e=a-p;F=np.fft.fft(e,axis=0)[2]/5;P=np.fft.fft(p,axis=0)[2]/5
   print(k,r,'shape relative RMS, mean, harmonic2',*[round(z,8) for z in [norm(e[:,:,r])/norm(p[:,:,r]),norm(e.mean(axis=0)[:,r])/norm(p[:,:,r]),norm(F[:,r])/norm(P[:,r])]])
