import glob,numpy as np
def projection(t,dt,c,eps):
 a=np.loadtxt(f'launch_{dt}_{c}_{eps}.txt')
 w,p,q=a[1:].T
 x=t[:,None]*w
 return t*a[0,1:].sum()+np.sum((np.sin(x)*p+(np.cos(x)-1)*q)/w,axis=1)
slope=lambda t,y:np.sum((t-t.mean())*y)/np.sum((t-t.mean())**2)
for path in sorted(glob.glob('weaklong/*.npz')):
 dt=float(path.split('_')[-1][:-4]);c=int('charged' in path)
 if not glob.glob(f'launch_{dt}_{c}_1e-06.txt'):continue
 d=np.load(path)
 print(path)
 for lo,hi in [(200,2050),(1000,6400),(1000,10000),(10000,20000),(20000,30000),(30000,40000),(40000,50000),(1000,50000)]:
  t=np.arange(lo,hi+1)
  p=projection(t,dt,c,1e-6);q=projection(t,dt,c,-1e-6)
  pred=slope(t,p-q)/slope(t,p+q)*1e6
  r=slope(t,d['dz'][t])/slope(t,d['z'][t])
  print(lo,hi,'pred %.7f measured %.7f diff %.7f'%(pred,r,r-pred))
