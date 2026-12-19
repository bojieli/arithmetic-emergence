from screen import *
for h in [.25,.125]:
 for mode in ['mass','cw']:
  p=np.load(f'{mode}-1.0-200.0-{h}.npz')
  t=p
  G=b.Grid(3,200,h)
  configure(G,MU,mode)
  while abs(.33-t['w'])>1e-11:t=b.newton(G,t['Y'],t['u'],w=max(.33,t['w']-.002))
  print(mode,b.fmt(b.summary(G,t)))
  np.savetxt(mode+str(int(1/h))+'.dat',np.column_stack([t['Y'],t['u']]))
