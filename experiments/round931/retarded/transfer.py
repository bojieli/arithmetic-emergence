from blind import *
for D in [240,300]:
 for s in ['weak','mixed','pure']:
  for r in ['mixed','pure']:
   g=CubicSpline(t,calc(D,s,r).T)
   for u in [2*D/c+np.arange(40,161),np.arange(900,1073)]:
    y=np.polyfit(u,g(u),1)[0]
    print(D,s,r,round(u[0]),'linear and retarded',y[0],y[-1])
