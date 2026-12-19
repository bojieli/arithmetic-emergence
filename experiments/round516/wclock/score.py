import numpy as np,glob,os
base="../r501/" if os.path.isdir("../r501") else "../../round501/rolling/"
def intervals(x):
 return np.stack([x[j]-x[i] for i,j in [(50,250),(250,450),(500,1000),(1000,1500)]])
def phase(z):
 return np.unwrap(np.angle(z),axis=0)
for fam in ['mixed','pure','weak']:
 ref=np.load(base+fam+'_1_0.025_pde_0.npz')['Z'][:1501]
 files=sorted(glob.glob('*'+fam+'_*_0.npz'))
 if not files:continue
 for f in files:
  d=np.load(f)
  t=d['t'][:,None]
  z=d['z']
  Z=np.concatenate([z.mean(2,keepdims=True),z],axis=2)
  target=t*t/2*(Z[:,1]/Z[:,0]).imag
  angle=(Z[:,2]/Z[:,0]).imag
  ppm=1e6*intervals(angle-target)/intervals(target)
  shift=1e6*intervals(phase(Z[:,0])-phase(ref[:,0,None]))/intervals(phase(ref[:,0,None]))
  dev=d['dev']
  print(f,'clock ppm',ppm[:,0].round(5),'worst slice',round(abs(ppm[:,1:]).max(),4),'field ppm',round((1e6*d['err'][500:]/d['nr'][500:]).max(),4),'peak w',round(dev.max()/dev[0],5) if dev[0]>1e-13 else 'no seed','min carrier',round((abs(Z[:,0])/abs(Z[0,0])).min(),6))
  if '_1_0.025_' in f:
   print('mean shift ppm',shift[:,0],'max slice',abs(shift[:,1:]).max())
  if f.endswith('_1_0.025_0.001_1_0.npz') and glob.glob(f.replace('_1_0.npz','_1_1e-06.npz')):
   zs=[np.load(f.replace('_1_0.npz','_1_'+str(k*1e-6)+'.npz'))['z'][:,0] for k in (1,-1)]
   deriv=(phase(zs[0].mean(1))-phase(zs[1].mean(1)))/2e-6
   print('finite difference vs tangent ppm',1e6*intervals(deriv-angle[:,0])/intervals(target[:,0]))
