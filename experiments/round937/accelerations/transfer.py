from score import *
for d in [240,300]:
 for source in ['weak','mixed','pure']:
  for receiver in ['mixed','pure']:
   t,y,g,x,v=diff(d,src=source,tag=receiver)
   for label,u in [('late',np.arange(900,1073)),('post',np.arange(40,161)+2*d/c)]:
    a=np.polyfit(u,y(u).T,1)[0]
    print(d,source,receiver,label,*np.round([*a,a.sum()],7))
