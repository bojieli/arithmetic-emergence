from calc import *
def diff(D,tag='mixed',**kw):
 t,y,x,v,h=run(D,tag=tag,**kw)
 _,u,z,w,g=run(D,tag='weak',**kw)
 return t,cs(t,(y-u)*1e6),max(h[-1],g[-1]),x,v
if __name__=='__main__':
 for D in [200,240,300]:
  print('D',D,'case, window, return sampling kinetic total, endpoint receiver/source inward shifts velocities, iteration change')
  for name,k in [('base',{}),('fine',dict(dt=.25)),('other_radius',dict(ref=225)),('noacc',dict(acc=0)),('sampling',dict(mode='sampling')),('linear',dict(mode='linear')),('fixed',dict(mode='fixed'))]:
   t,y,g,x,v=diff(D,**k)
   for label,u in [('late',np.arange(900,1073)),('middle',np.arange(720,901)),('post',np.arange(40,161)+2*D/c)]:
    a=np.polyfit(u,y(u).T,1)[0]
    print(name,label,*np.round([*a,a.sum(),*x[:,-1],*v[:,-1]],6),g)
