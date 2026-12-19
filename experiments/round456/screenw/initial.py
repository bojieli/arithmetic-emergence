from screen import *
for mode in ['mass','cw']:
 p=np.load(f'{mode}-1.0-200.0-0.25.npz')
 t=p
 G=b.Grid(3,200,.25)
 configure(G,MU,mode)
 for w in [.37,.33]:
  while abs(w-t['w'])>1e-11:
   t=b.newton(G,t['Y'],t['u'],w=max(w,t['w']-.002))
  print(mode,b.fmt(b.summary(G,t)))
  np.savetxt(mode+str(round(100*w))+'.dat',np.column_stack([G.w[:400],t['Y'][:400],t['u'][:400]]))
