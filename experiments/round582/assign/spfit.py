import numpy as np,glob
for f in sorted(glob.glob('sp_*_0.npz')):
 for e in [.01,.02]:
  if not glob.glob(f[:-5]+str(-e)+'.npz'):continue
  d,a,b=[np.load(f[:-5]+str(x)+'.npz') for x in (0,e,-e)]
  phase=lambda z:np.unwrap(np.angle(z['y'][:,0]+1j*z['y'][:,1]))
  p=-(.5*(phase(a)+phase(b))-phase(d))
  dE=.5*(a['E0']+b['E0'])-d['E0']
  T=d['T0'];k=dE/(e*e*T)
  t=d['t']
  for l,h in [(0,500),(500,1500),(1500,2500),(2500,3500),(500,3500)]:
   q=slice(l,h+1)
   slope=np.polyfit(t[q],p[q],1)[0]
   loss=(d['y'][h,2]-.5*(a['y'][h,2]+b['y'][h,2]))/e**2
   print(f,e,l,h,'E/T %.6f C/T %.5f C/E %.5f loss %.6g'%(k,slope/(e**2*T),slope/dE,loss))
