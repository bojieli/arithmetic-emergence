from check import *
from pathlib import Path
print('Columns: tag h dt, M0, M2, rms_radius, fraction M0 and M2 outside 160, fraction outside 0.1t at t=8640, last 1800 M2 tail/t², core M2, max_rms, conditional integrated work / M0(0) at L=1920')
for fname in sorted(Path('.').glob('*_8640.txt')):
 t,m0,m1,m2,tail,tail2,cone=np.loadtxt(fname).T
 assert len(t)==97 and min(m0)>0 and min(tail)>=-1e-9
 u=t>=6840
 size=(m2/m0)**.5
 work=np.trapezoid(m2[t<=6300],t[t<=6300])*K1/1920**3/m0[0]
 print(fname.stem,*[f'{k:.7g}' for k in [m0[-1],m2[-1],size[-1],tail[-1]/m0[-1],tail2[-1]/m2[-1],cone[-1]/m0[-1],(tail2[u]/t[u]**2).mean(),(m2[u]-tail2[u]).mean(),size.max(),work]])
print('h=2 tag, interval start (duration 2160), means of tail M2/t² x 1e6, core M2, fraction M0 outside 160 and 0.1t in ppm')
for tag in ['weak','mixed','pure']:
 t,m0,m1,m2,tail,tail2,cone=np.loadtxt(f'{tag}_2.0_0.125_8640.txt').T
 for l in [2160,4320,6480]:
  u=(t>l)&(t<=l+2160)
  print(tag,l,*np.round([np.mean(tail2[u]/t[u]**2)*1e6,np.mean(m2[u]-tail2[u]),np.mean(tail[u]/m0[u])*1e6,np.mean(cone[u]/m0[u])*1e6],4))
