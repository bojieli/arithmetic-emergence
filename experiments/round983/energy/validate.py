from sumrule import *
print('tag R w E loss direct shell mismatch/E launchratio adjustedratio')
for tag in ['weak','mixed','pure']:
 z=np.load(f'charge{tag}_0.5_0.04.npz')
 E=launchenergy(tag)
 imp=simpson(z['imp'],dx=1,axis=1)
 for r,q in zip([150,200,250,300],z['q'].T):
  u=np.arange(len(q))*.2-r
  qdot=CubicSpline(u,q)(u,1)
  L=simpson(qdot**2,x=u)
  for w,I in zip([150,300,450,600],imp):
   J=simpson(q*wgt(u,w),x=u)
   print(tag,r,w,*['%.9g'%x for x in [E,L,I,J,(J-I)/E,J/E,J/(E-L)]])
