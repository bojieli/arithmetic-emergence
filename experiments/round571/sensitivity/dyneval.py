from freeze import *
import glob
for path in sorted(glob.glob('*_0.0*.npz')):
 f,m=path.split('_')[:2]
 data=np.load(path)
 row=next(line.split() for line in open('estimates.txt') if line.startswith(f+' 4 1000'))
 w,Q,dQ=map(float,row[-9:-6])
 theory=3*alpha[f] if m=='neutral' else -3*Q/(w*dQ)-3*alpha[f]
 print(path,'theory %.8f'%theory,end=' ')
 for start,end in [(200,2050),(400,2050),(200,4000),(200,6400),(1000,6400)]:
  t=np.arange(start,end+1)
  r=lambda key:np.polyfit(t,data[key][t],1)[0]
  s=r('dz')/r('z')
  print('%.8f'%s,end=' ')
 print('err %.3f%%'%(100*(s/theory-1)))
