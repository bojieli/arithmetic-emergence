from run import *
from pathlib import Path
def stats(path):
 a=np.genfromtxt(path,delimiter=',',names=True)
 E=a['inner']
 out=[min(E/a['non'][0]),min(E/a['non']),min(a['core']/a['total'][0]),max(abs(a['total']/a['total'][0]-1))]
 for m in 'ab':
  z=a[m+'r']-1j*a[m+'i']
  w=-2*np.diff(np.unwrap(np.angle(z)))
  avg=np.convolve(w,np.ones(64)/64,'valid')
  out.extend([min(abs(z/z[0])),min(w),max(w),w.mean(),avg.std(),min(avg),max(avg)])
 return out
print('case,minlaunch,mincurrent,mintotal,drift,amp0,lo0,hi0,w0,sd0,min32_0,max32_0,amp1,lo1,hi1,w1,sd1,min32_1,max32_1')
for path in sorted(Path('.').glob('*_*_*.csv')):
 print(path.stem,*['%.7g'%v for v in stats(path)],sep=',')
