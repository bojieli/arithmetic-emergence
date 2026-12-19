from reduced import *
for h,dt in [(2.5,.25),(2.,.2),(1.5,.2)]:
 for start in [200,400]:
  for track in [0,3]:
   t=np.arange(start,2051)
   def measure(e):
    c=1+e
    file=lambda v:Path('data/'+'_'.join(map(str,(h,dt,v,e,'common',2100,1210,.394591845)))+'.txt')
    v,w,n=trace(file(.5),t,track)
    w0=trace(file(0.),t,track)[1]
    return np.log(w/w0/np.sqrt(1-v*v/c**2))
   try:
    y=[(measure(e)-measure(-e))*.01/e*1e6 for e in (.005,.01,.02)]
   except FileNotFoundError:continue
   linear=(4*y[0]-y[1])/3
   print(h,start,track,*['%.5f'%x for x in [*y,linear,y[2]-linear]])
