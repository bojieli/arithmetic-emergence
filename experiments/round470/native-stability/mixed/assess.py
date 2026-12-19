import numpy as np,glob
from pathlib import Path
Path('local').mkdir(exist_ok=True)
for name in sorted(glob.glob('*.txt')):
 d=np.loadtxt(name,skiprows=1)
 if d.ndim<2:continue
 np.savez_compressed('local/'+name+'.npz',series=d[::5])
 print(name,int(d[-1,0]),'E100',d[0,3],min(d[:,3]),'raw',max(d[:,5])/d[0,5],'projected',max(d[:,6])/d[0,6])
 if name.startswith('odd'):
  for lo,hi in [(0,5000),(5000,10000),(10000,30000),(30000,60000),(60000,100000),(100000,160000)]:
   if d[-1,0]<hi:continue
   z=d[(d[:,0]>=lo)&(d[:,0]<=hi)]
   g=np.polyfit(z[:,0],np.log(z[:,8]),1)[0]
   print(lo,hi,'growth %.9g vs predicted %.5g'%(g,g/.0000246835907))
   if 'finite' in name:
    print('seeded nonlinear %.9g max relative offset %.5g'%(np.polyfit(z[:,0],np.log(z[:,7]),1)[0],max(abs(z[:,7]/z[:,8]-1))))
