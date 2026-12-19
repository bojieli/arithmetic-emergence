from pathlib import Path
import numpy as np
a=np.loadtxt('octupole.dat')
b=np.loadtxt('l3_h2_dt.2_free0.txt')
assert np.array_equal(a[:len(b)],b)
assert a.shape==(3001,9)
z=a[600:]; q=z[:,4:7]/z[0,4:7]
print('block_end median_relative_r50_r100_r300 max_r100 max_r300 mean_E100')
for i in range(12):
 u=slice(i*200,i*200+200)
 print(40000+i*10000,*np.median(q[u],axis=0),*q[u].max(0)[1:],np.mean(z[u,2]))
print('relative max',q.max(0),'late launch fractions',np.median(q[-101:-1],axis=0))
for t in [30000,40000,70000]:
 j=z[:,0]>=t
 print('fit start',t,'log slopes',np.polyfit(z[j,0],np.log(q[j]),1)[0])
print('median ratios 130–150k vs 40–60k',np.median(q[2000:2400],axis=0)/np.median(q[200:600],axis=0))
print('background 100k+ median E100',np.median(z[z[:,0]>=100000,2]))
