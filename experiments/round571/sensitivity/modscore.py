import glob,numpy as np
def predict(t,dt,c):
 d=np.loadtxt('modified_'+str(dt)+'.txt')
 w=d[1:,0]
 a,b=d[1:,1+c*2],d[1:,2+c*2]
 x=t[:,None]*w
 return t*d[0,1+c*2]+np.sum((np.sin(x)*a+(np.cos(x)-1)*b)/w,axis=1)
slope=lambda t,y:np.sum((t-t.mean())*y)/np.sum((t-t.mean())**2)
for path in sorted(glob.glob('weaklong/*.npz')):
 dt=float(path.split('_')[-1][:-4])
 d=np.load(path)
 print(path)
 for lo,hi in [(200,2050),(1000,6400),(1000,10000),(10000,20000),(20000,30000),(30000,40000),(40000,50000),(1000,50000)]:
  t=np.arange(lo,hi+1)
  pred=slope(t,predict(t,dt,int('charged' in path)))
  r=slope(t,d['dz'][t])/slope(t,d['z'][t])
  print(lo,hi,'pred %.7f measured %.7f diff %.7f'%(pred,r,r-pred))
