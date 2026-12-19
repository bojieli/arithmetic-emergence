from pathlib import Path
import numpy as np
print('launch,end,Eall0,E50initial,E50final,E100final,gain50,t2x,meanCenter,quad0,quadEnd,peakStd,tPeak,costSec,nsPerFieldStep')
for tag,n,dt in [('ell',32,.5),('round',32,.5),('half',32,.25),('wide',40,.5),('fine',40,.5),('finer',50,.5),('linear',32,.5),('nosponge',32,.5),('noro.bin',32,.5),('long',32,.5),('target',80,.25)]:
 if not Path(tag+'.txt').is_file():continue
 a=np.loadtxt(tag+'.txt',ndmin=2)
 if len(a)<2:continue
 assert np.isfinite(a).all()
 t,e,z,tot,mu,m100,q,s,cost=a.T
 assert np.all(np.diff(t)==50)
 print(tag,*[round(v,6) for v in (t[-1],tot[0],e[0],e[-1],z[-1],e[-1]/e[0],next(iter(t[e>=2*e[0]]),-1),mu[-1],q[0],q[-1],s.max(),t[s.argmax()],cost[-1],cost[-1]*1e9*dt/(125*(n+1)**3*t[-1]))],sep=',')
print('R654 reference 4pi E50 and E100')
for row in np.loadtxt('../../round654/formation/gaussian_1e-05_.05.txt')[:11]:print(int(row[0]),*np.round(4*np.pi*row[5:7],5))
print('scalar source, center(t=3000), max abs error t>=1000, RMS error t>=1000')
for file in sorted(Path('.').glob('scalar_*.txt')):
 a=np.loadtxt(file);m=a[a[:,0]>=1000,4]
 print(file,m[-1],max(abs(m+1)),np.sqrt(np.mean((m+1)**2)))
